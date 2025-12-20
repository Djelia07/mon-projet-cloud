import requests
from bs4 import BeautifulSoup
import csv
import pandas as pd
import boto3
from botocore.exceptions import BotoCoreError, ClientError

# ======================
# CONFIG
# ======================
URL = "https://immobilier-au-senegal.com/"
OUTPUT_FILE = "scraping_output.csv"
BUCKET_NAME = "m2dsia-djelia-ndiaye"
S3_KEY = "scraping/scraping_output.csv"  # chemin dans S3

# ======================
# SCRAPING
# ======================
headers = {"User-Agent": "Mozilla/5.0"}

try:
    r = requests.get(URL, headers=headers, timeout=10)
    r.raise_for_status()
except requests.exceptions.RequestException as e:
    print("❌ Erreur de connexion :", e)
    exit(1)

soup = BeautifulSoup(r.text, "html.parser")
titles = [h3.get_text(strip=True) for h3 in soup.find_all("h3")]

with open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["Titre"])
    for t in titles:
        w.writerow([t])

print("✔️ Scraping terminé, CSV créé")

# ======================
# UPLOAD S3
# ======================
try:
    s3 = boto3.client("s3")
    s3.upload_file(OUTPUT_FILE, BUCKET_NAME, S3_KEY)
    print(f"☁️ Fichier uploadé sur S3 : s3://{BUCKET_NAME}/{S3_KEY}")
except (BotoCoreError, ClientError) as e:
    print("❌ Erreur upload S3 :", e)
    exit(1)

# ======================
# LECTURE (optionnel)
# ======================
df = pd.read_csv(OUTPUT_FILE)
print(df.head())
