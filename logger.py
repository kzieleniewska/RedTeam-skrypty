import csv
from datetime import datetime, timezone
from pathlib import Path

PLIK = Path(__file__).with_name('wyniki_testow.csv')

def zapisz(test, przypadek, status, wynik, szczegoly=''):
    nowy = not PLIK.exists()
    with PLIK.open('a', newline='', encoding='utf-8') as plik:
        writer = csv.writer(plik)
        if nowy:
            writer.writerow(['czas_utc', 'test', 'przypadek', 'status_http', 'wynik', 'szczegoly'])
        writer.writerow([datetime.now(timezone.utc).isoformat(), test, przypadek, status, wynik, szczegoly])
