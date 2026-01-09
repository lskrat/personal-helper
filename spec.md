个人助手 V2.0 详细开发规范 (Cursor 专用版)
*Last Updated: 2026-01-08*

1. 项目概览
名称：心动生活 (Mindful Life Hub)
定位：轻量级健康、财务与待办管理工具，高颜值社交分享。

项目结构：
- `/frontend`: 前端项目 (Vue 3 + Vite)
- `/backend`: 后端项目 (FastAPI + SQLite)

技术栈：
- 前端：Vue 3, Tailwind CSS, Pinia, Lucide Icons, ECharts, html2canvas
- 后端：Python FastAPI, SQLAlchemy, OpenAI (DeepSeek API)

2. 数据模型设计 (Data Schema)

2.1 核心记录表：records (已完成)
- `id`: Integer (PK)
- `date`: Date (YYYY-MM-DD)
- `type`: String (WEIGHT / BP_AM / BP_PM / FINANCE)
- `value1`: Float (Weight / Systolic / Total Assets)
- `value2`: Float (Diastolic / Market Value)
- `diff`: Float (Backend Calculated)
- `percent`: Float (Backend Calculated)

2.2 备忘录与待办表：memos (V2 新增)
- `id`: Integer (PK, Auto-increment)
- `content`: String (Text content)
- `is_todo`: Boolean (True=待办任务, False=普通随记)
- `is_completed`: Boolean (Default False, only for Todos)
- `created_at`: BigInteger (Unix ms)
- `updated_at`: BigInteger (Unix ms)

3. API 接口定义

3.1 Records API (已完成)
- `GET /api/records/latest`
- `GET /api/records/history`
- `POST /api/records` (包含“股票式”涨跌计算逻辑)
- `POST /api/generate-summary` (AI 每日总结生成)

3.2 Memos API (V2 待开发)
- `GET /api/memos`
  - 参数：`type` (all/todo/note), `status` (pending/completed)
- `POST /api/memos`
  - 接收：`{ content, is_todo }`
- `PATCH /api/memos/{id}`
  - 接收：`{ is_completed, content }`
- `DELETE /api/memos/{id}`

4. 核心功能与逻辑

4.1 核心指标追踪 (已完成)
- 财务/体重/血压的录入与趋势分析。
- 血压每次录入 3 次取平均值。
- 对比逻辑：对比上一交易日（Date < Today）的最后一条记录。

4.2 社交分享战报 (已完成)
- 3:4 比例高颜值海报。
- 集成 ECharts 趋势图。
- 集成 DeepSeek AI 生成的三种风格（文艺/网感/专家）每日总结。

4.3 Memo 与 Todo 系统 (V2 待开发)
- **快速录入**：Dashboard 首页提供快速输入框，默认为 Memo，可一键切换为 Todo。
- **混合流展示**：在“记录”页或“首页”下方展示时间轴，混合显示 Memo 和 Todo。
- **Todo 管理**：
  - 独立的 Todo 列表视图。
  - 支持勾选完成，完成后划线并沉底。

5. UI/UX 规范 (Visual Identity)
- 主题色：Cream (#FDFBF7), Pink (#FFB7B2), Green (#B2E2D2), Blue (#AEC6CF)
- 字体单位：体重统一使用“斤”。
- 国际化：全中文界面。

6. 开发进度与路线图 (Roadmap)

✅ 第一阶段：核心框架与数据录入
- [x] 前后端分离架构搭建 (FastAPI + Vue3)
- [x] 数据库设计 (SQLite)
- [x] 核心指标 (财务/体重/血压) 录入功能
- [x] 血压 3 次测量平均值逻辑

✅ 第二阶段：数据展示与分享
- [x] Dashboard 核心指标卡片
- [x] 社交战报生成 (html2canvas)
- [x] ECharts 趋势图集成
- [x] AI 每日总结文案 (DeepSeek API)

✅ 第三阶段：Memo 与 Todo 功能 (V2 已完成)
- [x] **Backend**: 创建 `Memo` 模型与 Migration。
- [x] **Backend**: 实现 Memos CRUD 接口。
- [x] **Frontend**: 创建 `useMemoStore`。
- [x] **Frontend**: 实现 `MemoWidget` (首页快速录入)。
- [x] **Frontend**: 实现 `TodoView` (待办事项独立页面)。
- [x] **Frontend**: 首页集成混合信息流展示。

⏳ 第四阶段：未来规划
- [ ] 用户认证系统 (JWT)
- [ ] 数据云端同步 (PostgreSQL)
- [ ] 习惯打卡 (Habit Tracker)
