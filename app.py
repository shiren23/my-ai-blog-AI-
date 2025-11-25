import streamlit as st
import sqlite3
import json
from datetime import datetime
from openai import OpenAI

# ================= 配置部分 =================
# 在这里设置你的页面标题和图标
st.set_page_config(page_title="我的AI综合博客", page_icon="📝", layout="wide")

# ================= 数据库函数 =================
def init_db():
    """初始化数据库，如果没有则创建"""
    conn = sqlite3.connect('blog_data.db')
    c = conn.cursor()
    # 创建表：包含id, 日期, 类型, 内容, AI生成的标签, 原始输入
    c.execute('''CREATE TABLE IF NOT EXISTS entries
                 (id INTEGER PRIMARY KEY AUTOINCREMENT,
                  date TEXT,
                  activity_type TEXT,
                  content TEXT,
                  tags TEXT,
                  raw_input TEXT)''')
    conn.commit()
    conn.close()

def save_entry(date, activity_type, content, tags, raw_input):
    """保存一条记录"""
    conn = sqlite3.connect('blog_data.db')
    c = conn.cursor()
    c.execute("INSERT INTO entries (date, activity_type, content, tags, raw_input) VALUES (?, ?, ?, ?, ?)",
              (date, activity_type, content, tags, raw_input))
    conn.commit()
    conn.close()

def get_all_entries():
    """获取所有记录，按日期倒序排列"""
    conn = sqlite3.connect('blog_data.db')
    c = conn.cursor()
    c.execute("SELECT date, activity_type, content, tags FROM entries ORDER BY date DESC")
    rows = c.fetchall()
    conn.close()
    return rows

def get_history_text():
    """将历史记录转换为文本，供AI分析使用"""
    entries = get_all_entries()
    text_data = ""
    for e in entries:
        text_data += f"日期: {e[0]}, 类型: {e[1]}, 内容: {e[2]}, 标签: {e[3]}\n"
    return text_data

# ================= AI 处理逻辑 =================
def process_with_ai(user_input, api_key, base_url, model_name):
    """
    核心AI函数：
    1. 识别用户意图（是记录生活，还是询问分析？）
    2. 如果是记录，提取结构化数据。
    3. 如果是询问，基于历史数据回答。
    """
    client = OpenAI(api_key=api_key, base_url=base_url)
    
    # 获取历史数据作为上下文
    history_context = get_history_text()
    
    # 系统提示词：教会AI怎么做
    system_prompt = f"""
    你是一个个人AI博客助手。你的任务有两个：
    
    1. **记录模式**：如果用户输入的是具体的活动（如"今天跑了5公里"、"看了一本书"），请提取关键信息并返回 JSON 格式。
       JSON格式必须严格包含以下字段：
       - "action": "save"
       - "date": "YYYY-MM-DD" (如果用户没说，默认为今天 {datetime.now().strftime('%Y-%m-%d')})
       - "type": "活动类型" (如: 运动、阅读、观影、学习、感悟)
       - "content": "对内容的精炼总结"
       - "tags": "时长, 感受, 评分等关键标签"
       - "response": "给用户的简短暖心回复"

    2. **分析模式**：如果用户是在提问或要求评价（如"我最近运动够吗？"、"总结一下我的阅读"），请基于提供的【历史记录】进行回答。
       返回 JSON 格式：
       - "action": "chat"
       - "response": "你的分析回答"

    【历史记录】：
    {history_context}
    """

    try:
        response = client.chat.completions.create(
            model=model_name,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_input}
            ],
            response_format={"type": "json_object"} # 强制让AI返回JSON
        )
        return json.loads(response.choices[0].message.content)
    except Exception as e:
        return {"action": "error", "response": f"AI连接出错: {str(e)}"}

# ================= 页面界面构建 =================

# 1. 初始化
init_db()

# 2. 侧边栏：设置
with st.sidebar:
    st.title("⚙️ 设置")
    api_key = st.text_input("请输入 API Key", type="password")
    # 默认配置，这里以DeepSeek为例，你可以改成OpenAI的
    base_url = st.text_input("Base URL", value="https://api.deepseek.com") 
    model_name = st.text_input("模型名称", value="deepseek-chat")
    
    st.info("提示：如果你用OpenAI，URL填 https://api.openai.com/v1，模型填 gpt-4o-mini")

# 3. 主界面布局
st.title("🚀 个人 AI 综合博客")

col1, col2 = st.columns([1, 1])

# --- 左侧：对话窗口 ---
with col1:
    st.subheader("💬 AI 助手")
    
    # 初始化聊天记录
    if "messages" not in st.session_state:
        st.session_state.messages = [{"role": "assistant", "content": "你好！我是你的AI记录助手。告诉我你今天做了什么，或者问我关于你过去活动的评价。"}]

    # 显示聊天历史
    for msg in st.session_state.messages:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

    # 处理用户输入
    if prompt := st.chat_input("输入你的内容..."):
        if not api_key:
            st.error("请先在左侧侧边栏输入 API Key")
        else:
            # 显示用户输入
            st.session_state.messages.append({"role": "user", "content": prompt})
            with st.chat_message("user"):
                st.markdown(prompt)

            # 调用AI
            with st.spinner("AI 正在思考中..."):
                result = process_with_ai(prompt, api_key, base_url, model_name)

            # 根据AI返回的 action 决定做什么
            ai_reply = ""
            if result.get("action") == "save":
                # 保存到数据库
                save_entry(result["date"], result["type"], result["content"], result["tags"], prompt)
                ai_reply = f"✅ **已记录**\n\n{result['response']}\n\n*标签: {result['tags']}*"
                st.rerun() # 刷新页面以更新右侧列表
            elif result.get("action") == "chat":
                # 纯对话/分析
                ai_reply = result["response"]
            else:
                ai_reply = "抱歉，我没能理解你的意思，或者接口出错了。"

            # 显示AI回复并保存到历史
            with st.chat_message("assistant"):
                st.markdown(ai_reply)
            st.session_state.messages.append({"role": "assistant", "content": ai_reply})

# --- 右侧：时光轴展示 ---
with col2:
    st.subheader("📅 我的时光轴")
    entries = get_all_entries()
    
    if not entries:
        st.info("还没有记录哦，快在左边告诉我你今天做了什么吧！")
    
    for entry in entries:
        # entry格式: (date, type, content, tags)
        date, type_, content, tags = entry
        
        # 使用 Streamlit 的 expander 或 container 美化展示
        with st.container():
            st.markdown(f"### {date} | {type_}")
            st.markdown(f"**{content}**")
            st.caption(f"🏷️ {tags}")
            st.divider() # 分割线