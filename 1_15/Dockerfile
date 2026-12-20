FROM python:3.12-alpine
WORKDIR /app
COPY app.py .
USER 10001:10001
EXPOSE 8080
HEALTHCHECK --interval=10s --timeout=3s --start-period=3s --retries=3 CMD ["python","-c","from urllib.request import urlopen; urlopen('http://127.0.0.1:8080/health',timeout=2).close()"]
CMD ["python", "-Bu", "app.py"]
