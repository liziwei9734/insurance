# Insurance

这是一个智能保险商城项目，包含后端智能体服务和前端页面。

## 目录结构

```text
insurance/
├── agent-service/    # 后端：FastAPI + uv
├── frontend/         # 前端：React + Vite
├── .gitignore
└── README.md
```

## 本地启动

### 后端（agent-service）

需要 Python 3.14+ 和 [uv](https://docs.astral.sh/uv/)。

```bash
cd agent-service
cp .env.example .env    # 填写数据库配置和 DEEPSEEK_API_KEY
uv sync
uv run python app/main.py
```

默认监听 `http://127.0.0.1:8001`，健康检查接口为 `/health`。

### 前端（frontend）

需要 Node.js。

```bash
cd frontend
cp .env.example .env.local   # 按需修改后端地址
npm install
npm run dev
```

更多前端说明见 [frontend/README.md](frontend/README.md)。

## 环境变量

- `agent-service/.env.example`：后端配置模板，包含应用、日志、数据库和模型 API Key。
- `frontend/.env.example`：前端连接后端所用的地址配置。

两份真实的 `.env` / `.env.local` 文件都只保存在本地，已被 `.gitignore` 忽略，请勿提交 API Key、密码等敏感信息。
