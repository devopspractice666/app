FROM python:3.12-alpine

WORKDIR /app
COPY server.py .

ENV SECRET=no-secret-configured

EXPOSE 8080
CMD ["python3", "server.py"]
