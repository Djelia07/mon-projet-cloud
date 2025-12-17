import requests
from bs4 import BeautifulSoup
import csv
import pandas as pd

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