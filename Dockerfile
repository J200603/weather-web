FROM python:3.13-slim

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 5000

CMD ["python", "app.py"]



# FROM → 用官方 Python 镜像
# WORKDIR → 容器里的工作目录
# COPY requirements.txt → 先复制依赖文件
# RUN pip install → 安装依赖
# COPY . . → 再复制项目代码
# EXPOSE → 暴露端口
# CMD → 启动命令