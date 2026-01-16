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
# -w 4: 启动 4 个 worker 进程 (根据服务器CPU核数调整，通常建议 2 * CPU核数 + 1)
# -k uvicorn.workers.UvicornWorker: 使用 Uvicorn 作为 worker 类
# --bind 0.0.0.0:8000: 绑定地址和端口
CMD ["gunicorn", "app.main:app", "-w", "4", "-k", "uvicorn.workers.UvicornWorker", "--bind", "0.0.0.0:8000"]

