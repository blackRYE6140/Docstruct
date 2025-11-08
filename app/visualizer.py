import os
import json
import pandas as pd
import matplotlib.pyplot as plt

INPUT_DIR = "data/output/"
GRAPH_PATH = os.path.join(INPUT_DIR, "facture_totals.png")
CSV_PATH = os.path.join(INPUT_DIR, "totals.csv")

def load_data():
    clients = []
    totals = []
    for file in os.listdir(INPUT_DIR):
        if file.endswith(".json"):
            with open(os.path.join(INPUT_DIR, file), "r") as f:
                data = json.load(f)
                client = data.get("client", "").strip()
                total = data.get("total", 0)
                if client and total:
                    clients.append(client)
                    totals.append(total)
    return clients, totals

def plot_totals():
    clients, totals = load_data()
    if not clients:
        print(" Aucune donnée valide à visualiser.")
        return

    df = pd.DataFrame({"Client": clients, "Total": totals})
    df.to_csv(CSV_PATH, index=False)
    print(f" Données exportées : {CSV_PATH}")

    plt.style.use("ggplot") 
    plt.figure(figsize=(10, 6))
    plt.bar(df["Client"], df["Total"], color="#4c72b0")
    plt.title("Montant total par client")
    plt.xlabel("Client")
    plt.ylabel("Total (Ar)")
    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()
    plt.savefig(GRAPH_PATH)
    print(f"Graphique généré : {GRAPH_PATH}")

if __name__ == "__main__":
    plot_totals()
