#RUN apt-get update
#RUN apt-get install -y python3

FROM python:3.12-slim
WORKDIR /app

COPY check_certs.py .
COPY sites.txt .

CMD ["python3", "check_certs.py"]
