import os
import json
from app.visualizer import plot_totals
from fpdf import FPDF
from app.parser import parse_pdf
from app.cleaner import normalize
from app.validator import validate

INPUT_DIR = "data/input/"
OUTPUT_DIR = "data/output/"

# Génère des factures PDF simulées
def generate_fake_pdf(filename, client, date, facture, total):
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Arial", size=12)
    pdf.cell(200, 10, txt=f"Client : {client}", ln=True)
    pdf.cell(200, 10, txt=f"Date : {date}", ln=True)
    pdf.cell(200, 10, txt=f"Facture #{facture}", ln=True)
    pdf.cell(200, 10, txt=f"Total : {total}", ln=True)
    pdf.output(os.path.join(INPUT_DIR, filename))

# Génère plusieurs fichiers PDF
def generate_batch():
    os.makedirs(INPUT_DIR, exist_ok=True)
    for i in range(1, 6):
        generate_fake_pdf(
            f"facture_{i}.pdf",
            client=f"Scoopy Client {i}",
            date="08/11/2025",
            facture=str(100 + i),
            total=f"{100.0 + i * 10:.2f}"
        )

# Analyse tous les PDF
def analyze_batch():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    for file in os.listdir(INPUT_DIR):
        if file.endswith(".pdf"):
            path = os.path.join(INPUT_DIR, file)
            data = parse_pdf(path)
            clean = normalize(data)
            validation = validate(clean)

            print(f"\n {file}")
            print("Données extraites :", clean)
            if not validation["valid"]:
                print(" Erreurs détectées :", validation["errors"])

            with open(os.path.join(OUTPUT_DIR, file.replace(".pdf", ".json")), "w") as f:
                json.dump(clean, f, indent=2)

# Point d’entrée
if __name__ == "__main__":
    generate_batch()
    analyze_batch()
    plot_totals()
