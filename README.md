# 📝 个人 AI 综合博客 (Personal AI Blog)

[![Streamlit App](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://streamlit.io)
[![Python](https://img.shields.io/badge/Python-3.8%2B-blue)](https://www.python.org/)
[![License](https://img.shields.io/badge/License-MIT-green)](./LICENSE)

一个基于 **Streamlit** 和 **大语言模型 (LLM)** 构建的智能个人博客系统。

不同于传统博客，你不需要手动填写表单。你只需要像聊天一样告诉 AI 你今天做了什么（学习、运动、看电影等），AI 会自动提取关键信息、打上标签，并生成时光轴。更棒的是，你可以随时让 AI 基于你的历史记录进行总结和建议。

## ✨ 功能特性

- **🗣️ 自然语言交互**：直接在对话框输入“今天跑了5公里，感觉很累”，无需填写复杂的表格。
- **🏷️ AI 智能归档**：大模型自动提取日期、活动类型、内容摘要，并生成情绪/时长/评分等标签。
- **📅 时光轴展示**：右侧界面按时间倒序展示整理后的生活点滴。
- **🧠 智能复盘分析**：支持向 AI 提问，例如“分析我最近的运动状态”、“总结上个月的书单”，AI 会基于数据库历史进行个性化回答。
- **💾 本地数据存储**：使用 SQLite 轻量级数据库，数据保存在本地，安全简单。

## 🛠️ 技术栈

- **前端/框架**: [Streamlit](https://streamlit.io/)
- **编程语言**: Python
- **数据库**: SQLite
- **AI 接口**: OpenAI API 标准接口 (兼容 OpenAI / DeepSeek / Moonshot 等)

## 🚀 快速开始

### 1. 克隆项目

```bash
git clone https://github.com/你的用户名/你的仓库名.git
cd 你的仓库名
```

### 2. 安装依赖
pip install -r requirements.txt

### 3. 运行应用
streamlit run app.py

### 4. 配置说明
 配置说明
打开网页侧边栏（Sidebar）。
API Key: 输入你的大模型 API Key。
Base URL:
如果使用 OpenAI，填 https://api.openai.com/v1
如果使用 DeepSeek (深度求索)，填 https://api.deepseek.com
模型名称:
OpenAI: gpt-4o-mini 或 gpt-3.5-turbo
DeepSeek: deepseek-chat

### 网站截图

<img width="1280" height="764" alt="test-2" src="https://github.com/user-attachments/assets/37469c5c-e507-453c-a42c-3f3547551452" />
<img width="1280" height="764" alt="test-1" src="https://github.com/user-attachments/assets/ef7440b9-d7b1-4790-b8a1-9a52111b4557" />
<img width="1280" height="764" alt="test-0" src="https://github.com/user-attachments/assets/73f6fd6a-3d14-420f-8b7f-3d0a5c35dca8" />


