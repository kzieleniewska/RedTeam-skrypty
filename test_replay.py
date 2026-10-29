import uuid
import requests
from logger import zapisz

BASE = 'http://127.0.0.1:8000'
headers = {'Authorization': 'Bearer token-ala'}
body = {'request_id': str(uuid.uuid4())}
for numer, expected in [(1, 200), (2, 409)]:
    response = requests.post(f'{BASE}/lockers/1/open', json=body, headers=headers, timeout=5)
    wynik = 'OK' if response.status_code == expected else 'NIEZGODNE'
    zapisz('REPLAY', f'wyslanie_{numer}', response.status_code, wynik)
    print(f'Wysłanie {numer}: HTTP {response.status_code} — {wynik}')
