FROM python:3.10-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY config.yaml .
COPY src/ src/
COPY data/ data/
COPY figures/ figures/
COPY results/ results/
COPY logs/ logs/

CMD ["python", "src/main.py"]
