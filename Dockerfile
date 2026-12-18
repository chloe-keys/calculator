FROM docker.io/library/python:3.11-slim
WORKDIR /app
COPY calculator.py .
COPY batch_calculator.py .
COPY data .
COPY hooks
COPY batch_runner.py
COPY check.sh
COPY ci.yml
COPY test_calculator.py
COPY test_batch_calculator.py
COPY .gitignore
CMD ["python", "batch_runner.py data/normal.csv results.csv"]
