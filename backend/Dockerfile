FROM python:3.11-slim

WORKDIR /app

#dependencies
COPY requirements.txt . 
RUN pip install --no-cache-dir -r requirements.txt

COPY app ./app

EXPOSE 8000

#start uvicorn sv
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]