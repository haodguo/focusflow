# FocusFlow - 个人超级工作流应用

针对拖延症和ADHD人群的效率工具，集成番茄钟、任务管理、AI分解、社交监督和激励系统。

## 技术栈

- **前端**: Vue 3 + Nuxt 3 + Pinia
- **后端**: Python + FastAPI
- **数据库**: PostgreSQL
- **AI**: DeepSeek-V4 Pro

## 快速开始

### 环境要求

- Node.js 18+
- Python 3.11+
- Docker & Docker Compose

### 安装

```bash
# 前端
cd frontend && npm install

# 后端
cd backend && pip install -r requirements.txt

# 数据库
docker-compose up -d
```

### 开发

```bash
# 前端开发服务器
cd frontend && npm run dev

# 后端开发服务器
cd backend && uvicorn app.main:app --reload
```

## 项目结构

```
FocusFlow/
├── frontend/          # Vue 3 前端
├── backend/           # FastAPI 后端
│   ├── app/
│   │   ├── api/       # API 路由
│   │   ├── core/      # 核心配置
│   │   ├── models/    # 数据库模型
│   │   ├── schemas/   # Pydantic 模型
│   │   ├── services/  # 业务逻辑
│   │   └── ai/        # AI 相关
│   └── alembic/       # 数据库迁移
├── docs/              # 文档
└── docker-compose.yml
```
