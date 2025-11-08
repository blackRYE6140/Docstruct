import argparse
from app.parser import parse_pdf
from app.cleaner import normalize
import json

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("pdf", help="Chemin du fichier PDF")
    args = parser.parse_args()

    data = parse_pdf(args.pdf)
    clean = normalize(data)

    with open("data/output/result.json", "w") as f:
        json.dump(clean, f, indent=2)
    print("Extraction terminée.")

if __name__ == "__main__":
    main()
