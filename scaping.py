import requests
from bs4 import BeautifulSoup
import csv
import pandas as pd

import boto3
from botocore.exceptions import NoCredentialsError

# ... (votre code de scraping existant) ...

# Configuration S3
BUCKET_NAME = "m2dsia-djelia-ndiaye"
FILE_NAME = "scraping_output.csv" # Nom local
OBJECT_NAME = "scraping_output.csv" # Nom dans le bucket

url = "https://immobilier-au-senegal.com/"
headers = {"User-Agent": "Mozilla/5.0"}

try:
    r = requests.get(url, headers=headers, timeout=10)
    r.raise_for_status()
except requests.exceptions.RequestException as e:
    print("Erreur de connexion :", e)
    exit()

soup = BeautifulSoup(r.text, "html.parser")
titles = [h3.get_text(strip=True) for h3 in soup.find_all("h3")]

with open("scraping_output.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["Titre"])
    for t in titles:
        w.writerow([t])

print("✔️ Scraping terminé et CSV créé !")




df = pd.read_csv("scraping_output.csv")
df


def upload_to_s3(file_name, bucket):
    s3_client = boto3.client('s3')
    try:
        s3_client.upload_file(file_name, bucket, OBJECT_NAME)
        print(f"✅ Fichier envoyé avec succès sur s3://{bucket}/{OBJECT_NAME}")
    except NoCredentialsError:
        print("❌ Erreur : Identifiants AWS non trouvés.")
    except Exception as e:
        print(f"❌ Erreur lors de l'envoi : {e}")

# Appel de la fonction
upload_to_s3(FILE_NAME, BUCKET_NAME)
