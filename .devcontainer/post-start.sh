#!/bin/bash

echo "🚀 配置服务..."

mkdir -p /tmp/supervisor

# 生成 supervisor 配置
cat > /tmp/supervisor/supervisord.conf << 'EOF'
[supervisord]
nodaemon=false
logfile=/tmp/supervisor/supervisord.log
pidfile=/tmp/supervisor/supervisord.pid

[program:backend]
command=python /workspaces/charging-dashboard/backend/app.py
directory=/workspaces/charging-dashboard/backend
autostart=true
autorestart=true
stdout_logfile=/tmp/supervisor/backend.log
stderr_logfile=/tmp/supervisor/backend.log

[program:frontend]
command=npm run dev -- --host
directory=/workspaces/charging-dashboard/frontend
autostart=true
autorestart=true
stdout_logfile=/tmp/supervisor/frontend.log
stderr_logfile=/tmp/supervisor/frontend.log
EOF

# 安装 supervisor
pip install --user supervisor

# 启动服务
echo "🚀 启动服务..."
~/.local/bin/supervisord -c /tmp/supervisor/supervisord.conf

sleep 3

echo "🔍 检查状态..."
if curl -s http://localhost:5000/api/health > /dev/null 2>&1; then
    echo "✅ 后端已启动 (http://localhost:5000)"
else
    echo "⚠️ 后端可能未启动"
fi

if curl -s http://localhost:5173 > /dev/null 2>&1; then
    echo "✅ 前端已启动 (http://localhost:5173)"
else
    echo "⚠️ 前端可能未启动"
fi

echo ""
echo "=========================================="
echo "📡 后端 API: http://localhost:5000"
echo "🎨 前端大屏: http://localhost:5173"
echo "=========================================="