FROM python:3.10-slim

WORKDIR /app

# Copier les dépendances
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copier le script
COPY scaping.py .

# Lancer le script
CMD ["python", "scaping.py"]
