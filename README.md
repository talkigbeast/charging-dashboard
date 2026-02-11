# 智能充电运营管理平台

一个基于 Vue3 + Flask 的充电数据可视化大屏系统。

## 🚀 功能特性

- 📊 实时充电数据监控
- 📈 多维度数据可视化（ECharts）
- 🗺️ 站点分布展示
- 📱 响应式布局设计
- ☁️ 支持 GitHub Codespace 一键部署

## 🛠️ 技术栈

### 前端
- Vue 3
- Tailwind CSS
- ECharts 5

### 后端
- Python Flask
- Flask-CORS

## 🚀 快速开始

### 本地开发

```bash
# 启动后端
cd backend
pip install -r requirements.txt
python app.py

# 启动前端
cd frontend
npm install
npm run dev
```

### Codespace 部署

项目已配置自动启动，创建 Codespace 后前后端自动运行。

## 📡 API 接口

- `GET /api/health` - 健康检查
- `GET /api/dashboard/stats` - 统计数据
- `GET /api/dashboard/hourly` - 当日小时数据
- `GET /api/dashboard/monthly` - 月度数据
- `GET /api/dashboard/stations` - 站点排名
- `GET /api/dashboard/equipment-status` - 设备状态

## 📝 License

MIT