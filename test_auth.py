import requests
from logger import zapisz

BASE = 'http://127.0.0.1:8000'
for numer in range(1, 6):
    response = requests.post(f'{BASE}/login', json={'username': 'ala', 'password': f'niepoprawne{numer}'}, timeout=5)
    wynik = 'ODRZUCONO' if response.status_code == 401 else 'DO_SPRAWDZENIA'
    zapisz('AUTH', f'proba_{numer}', response.status_code, wynik)
    print(f'Próba {numer}: HTTP {response.status_code} — {wynik}')
print('Uwaga: symulator nie ma limitu prób; sam kod 401 nie potwierdza ochrony przed brute force.')
