# AI Chatbot - React + FastAPI + OpenAI

一个功能完整的 AI 聊天机器人应用，采用现代化技术栈构建。

## 技术栈

### 前端
- **React 18** - 现代化的 UI 框架
- **Vite** - 快速的构建工具
- **CSS3** - 精美的渐变色界面设计

### 后端
- **FastAPI** - 高性能 Python Web 框架
- **OpenAI API** - GPT 模型支持
- **Server-Sent Events (SSE)** - 实时流式响应

## 功能特点

- ✨ 实时流式响应 - 逐字显示 AI 回复
- 🎨 精美的渐变色 UI 设计
- 💬 完整的对话历史管理
- 🚀 快速响应，用户体验流畅
- 📱 响应式设计，支持多种屏幕尺寸
- 🔄 支持清空对话历史

## 项目结构

```
.
├── backend/                # 后端服务
│   ├── main.py            # FastAPI 主应用
│   └── requirements.txt   # Python 依赖
├── frontend/              # 前端应用
│   ├── src/
│   │   ├── components/
│   │   │   ├── ChatBot.jsx    # 聊天组件
│   │   │   └── ChatBot.css    # 样式文件
│   │   ├── App.jsx            # 主应用组件
│   │   ├── App.css            # 全局样式
│   │   └── main.jsx           # 入口文件
│   ├── index.html         # HTML 模板
│   ├── package.json       # 前端依赖
│   └── vite.config.js     # Vite 配置
└── README.md
```

## 安装和运行

### 前提条件

- Python 3.8+
- Node.js 16+
- OpenAI API Key

### 1. 克隆项目

```bash
git clone <repository-url>
cd chatbot-react-fastapi
```

### 2. 配置环境变量

在 `backend` 目录下创建 `.env` 文件：

```bash
OPENAI_API_KEY=your_openai_api_key_here
```

### 3. 启动后端服务

```bash
cd backend

# 创建虚拟环境（推荐）
python -m venv venv
source venv/bin/activate  # Linux/Mac
# 或
venv\Scripts\activate     # Windows

# 安装依赖
pip install -r requirements.txt

# 启动服务
python main.py
```

后端服务将在 `http://localhost:8000` 运行

### 4. 启动前端服务

打开新的终端窗口：

```bash
cd frontend

# 安装依赖
npm install

# 启动开发服务器
npm run dev
```

前端应用将在 `http://localhost:3000` 运行

## API 接口

### POST /chat

发送聊天消息并接收 AI 响应

**请求体：**
```json
{
  "messages": [
    {
      "role": "user",
      "content": "Hello, how are you?"
    }
  ],
  "model": "gpt-3.5-turbo",
  "temperature": 0.7,
  "stream": true
}
```

**响应：**
- 流式响应 (SSE)：`data: {"content": "..."}`
- 非流式响应：JSON 格式的完整消息

### GET /health

健康检查接口

**响应：**
```json
{
  "status": "healthy"
}
```

## 开发说明

### 自定义样式

修改 `frontend/src/components/ChatBot.css` 来自定义界面样式：
- 渐变色背景
- 消息气泡样式
- 动画效果

### 更换 AI 模型

在 `frontend/src/components/ChatBot.jsx` 中修改默认模型：

```javascript
body: JSON.stringify({
  messages: newMessages,
  model: 'gpt-4',  // 修改为其他模型
  stream: true,
}),
```

### 调整温度参数

在聊天请求中调整 `temperature` 参数（0.0 - 2.0）：
- 0.0: 最确定性的回答
- 1.0: 平衡创造性和确定性（默认）
- 2.0: 最有创造性的回答

## 生产环境部署

### 后端部署

```bash
# 使用 gunicorn
gunicorn -w 4 -k uvicorn.workers.UvicornWorker main:app

# 或使用 Docker
docker build -t chatbot-backend ./backend
docker run -p 8000:8000 -e OPENAI_API_KEY=your_key chatbot-backend
```

### 前端部署

```bash
cd frontend
npm run build

# 构建产物在 dist/ 目录
# 可以部署到 Vercel, Netlify, 或其他静态托管服务
```

## 故障排除

### CORS 错误
- 确保后端的 CORS 配置包含前端的 URL
- 检查前端是否正确连接到后端地址

### OpenAI API 错误
- 验证 API key 是否正确设置
- 检查 API 配额是否充足
- 确认使用的模型名称正确

### 流式响应不工作
- 检查浏览器是否支持 Server-Sent Events
- 确认网络连接稳定

## 许可证

MIT License

## 贡献

欢迎提交 Issue 和 Pull Request！

## 联系方式

如有问题，请创建 Issue 或联系项目维护者。
