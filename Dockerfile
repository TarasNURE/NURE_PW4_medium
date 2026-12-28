FROM python:3.11-slim
WORKDIR /app
COPY train.py app.py test_app.py iris.csv ./
RUN python train.py
EXPOSE 8000
CMD ["python", "-u", "app.py"]
