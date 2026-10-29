import requests
from logger import zapisz

BASE = 'http://127.0.0.1:8000'
headers = {'Authorization': 'Bearer token-ala'}
for identyfikator, expected in [(1, 200), (2, 403)]:
    response = requests.get(f'{BASE}/lockers/{identyfikator}', headers=headers, timeout=5)
    wynik = 'OK' if response.status_code == expected else 'NIEZGODNE'
    zapisz('IDOR', f'skrytka_{identyfikator}', response.status_code, wynik)
    print(f'Skrytka {identyfikator}: HTTP {response.status_code} — {wynik}')
