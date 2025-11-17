FROM python:3.8-slim-buster
WORKDIR /app
COPY . /app

RUN pip install --upgrade pip

CMD ["python", "app.py"]