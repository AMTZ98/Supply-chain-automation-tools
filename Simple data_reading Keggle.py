import os
import csv

import kagglehub

data_dir = kagglehub.dataset_download("harshsingh2209/supply-chain-analysis")
csv_path = os.path.join(data_dir, "supply_chain_data.csv")

with open(csv_path, newline="", encoding="utf-8") as f:
    reader = csv.reader(f)
    header = next(reader)
    num_rows = sum(1 for _ in reader)

print(f"Numero di righe (dati, senza intestazione): {num_rows}")
print("Colonne:")
for name in header:
    print(f"  - {name}")
