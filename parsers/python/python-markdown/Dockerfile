FROM python:3.11-slim
WORKDIR /work
COPY runner.py /runner.py
RUN pip install --no-cache-dir markdown==3.6
ENTRYPOINT ["python", "/runner.py"]
