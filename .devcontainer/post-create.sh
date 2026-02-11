#!/bin/bash
set -e

echo "📦 安装依赖..."

cd /workspaces/charging-dashboard/backend
pip install --user -r requirements.txt

cd /workspaces/charging-dashboard/frontend
npm install

echo "✅ 依赖安装完成！"