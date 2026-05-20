import csv
import os

# --- Pliki wejściowe i wyjściowe ---
busman_file = "busman.csv"
tabela_file = "tabela.csv"
output_file = "tabela_uzupelniona.csv"

# --- Wczytanie busman.csv ---
busman_data = {}
with open(busman_file, newline='', encoding='utf-8', errors='replace') as f:
    reader = csv.DictReader(f, delimiter=',')
    # Usuń spacje i BOM z nagłówków
    reader.fieldnames = [name.strip().replace('\ufeff', '') for name in reader.fieldnames]

    # Znajdź kolumny po fragmencie nazwy
    id_col = next((c for c in reader.fieldnames if 'id' in c.lower()), None)
    nazwa_col = next((c for c in reader.fieldnames if 'nazwa' in c.lower()), None)
    rodzaj_col = next((c for c in reader.fieldnames if 'rodzaj' in c.lower()), None)

    if not id_col or not nazwa_col or not rodzaj_col:
        raise Exception(f"Nie znaleziono wymaganych kolumn w busman.csv: {reader.fieldnames}")

    for row in reader:
        row = {k.strip(): v for k, v in row.items()}
        ID = row[id_col].strip()
        busman_data[ID] = {
            'Nazwa Ulicy': row[nazwa_col].strip(),
            'Rodzaj Zatrzymania': row[rodzaj_col].strip()
        }

print(f"✔ Busman wczytany: {len(busman_data)} rekordów")

# --- Wczytanie tabela.csv ---
tabela_rows = []
with open(tabela_file, newline='', encoding='cp1250', errors='replace') as f:
    reader = csv.DictReader(f, delimiter=';')
    reader.fieldnames = [name.strip().replace('\ufeff', '') for name in reader.fieldnames]

    # Znajdź kolumny do nadpisania
    nazwa_col_tab = next((c for c in reader.fieldnames if 'nazwa' in c.lower()), None)
    rodzaj_col_tab = next((c for c in reader.fieldnames if 'rodzaj' in c.lower()), None)

    zmienione_count = 0

    for row in reader:
        row = {k.strip(): v for k, v in row.items()}
        ID = row.get('ID', '').strip()
        row['ID'] = ID

        if ID in busman_data:
            if nazwa_col_tab:
                row[nazwa_col_tab] = busman_data[ID]['Nazwa Ulicy']
            if rodzaj_col_tab:
                row[rodzaj_col_tab] = busman_data[ID]['Rodzaj Zatrzymania']
            zmienione_count += 1

        tabela_rows.append(row)

print(f"✔ Liczba rekordów zmienionych: {zmienione_count}")

# --- Zapis do CSV z separatorem ; ---
if tabela_rows:
    fieldnames = reader.fieldnames  # zachowujemy oryginalną kolejność kolumn
else:
    fieldnames = []

with open(output_file, 'w', newline='', encoding='utf-8-sig', errors='replace') as f:
    writer = csv.DictWriter(f, fieldnames=fieldnames, delimiter=';')
    writer.writeheader()
    writer.writerows(tabela_rows)

print(f"✔ Gotowe — plik zapisany jako '{output_file}'")