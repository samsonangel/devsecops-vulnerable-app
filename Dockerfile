# INTENTIONAL BAD PRACTICE: Outdated, bloated base image running as root
FROM python:3.7

WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt

COPY app/ ./app/

EXPOSE 5000
CMD ["python", "app/main.py"]