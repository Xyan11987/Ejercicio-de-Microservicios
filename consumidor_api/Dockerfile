FROM python:3.9-slim
WORKDIR /app
RUN pip install pika flask
COPY . .
CMD ["python", "app.py"]