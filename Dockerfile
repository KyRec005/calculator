FROM docker.io/library/python:3.11-slim

WORKDIR /app

COPY calculator.py batch_calculator.py batch_runner.py ./

ENTRYPOINT ["python3", "batch_runner.py"]
