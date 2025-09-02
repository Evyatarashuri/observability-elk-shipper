FROM python:3.10-slim

WORKDIR /app

COPY . /app
COPY weather_data.csv /app/weather_data.csv

RUN pip install --no-cache-dir -r requirements.txt

CMD ["python", "app/main.py"]
