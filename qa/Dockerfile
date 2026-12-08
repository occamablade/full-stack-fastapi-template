FROM python:3.11-slim
WORKDIR /app

COPY qa/requirements.txt qa/requirements.txt
RUN python -m pip install --no-cache-dir -r qa/requirements.txt

COPY qa/ qa/
CMD ["python", "-m", "pytest", "qa", "-v", "--ignore=qa/tests/ui"]