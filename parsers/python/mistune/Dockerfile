FROM python:3.11-slim
WORKDIR /work
COPY runner.py /runner.py
RUN pip install --no-cache-dir mistune==3.0.2
ENTRYPOINT ["python", "/runner.py"]
