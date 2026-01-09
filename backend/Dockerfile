FROM python:3.10-slim

WORKDIR /app

# 安装依赖
COPY requirements.txt .
# 添加 uvicorn，因为通常开发环境不需要显式安装，但生产环境需要
RUN pip install --no-cache-dir -r requirements.txt && \
    pip install uvicorn

# 复制后端代码
COPY . .

# 暴露端口
EXPOSE 8000

# 启动命令
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]

