"""Wyłącznie lokalny symulator API skrytek do ćwiczeń Red Team."""
from fastapi import FastAPI, Header, HTTPException
from pydantic import BaseModel

app = FastAPI(title='Symulator skrytek - laboratorium')
USERS = {'ala': {'password': 'test123', 'token': 'token-ala'}, 'ola': {'password': 'test456', 'token': 'token-ola'}}
LOCKERS = {1: {'owner': 'ala', 'state': 'closed'}, 2: {'owner': 'ola', 'state': 'closed'}}
USED_REQUESTS = set()

class Login(BaseModel):
    username: str
    password: str

class OpenRequest(BaseModel):
    request_id: str

@app.post('/login')
def login(body: Login):
    user = USERS.get(body.username)
    if not user or user['password'] != body.password:
        raise HTTPException(status_code=401, detail='Nieprawidlowe dane')
    return {'token': user['token']}

def current_user(authorization: str | None):
    token = (authorization or '').removeprefix('Bearer ')
    for name, data in USERS.items():
        if data['token'] == token:
            return name
    raise HTTPException(status_code=401, detail='Brak autoryzacji')

@app.get('/lockers/{locker_id}')
def locker(locker_id: int, authorization: str | None = Header(default=None)):
    name = current_user(authorization)
    item = LOCKERS.get(locker_id)
    if not item:
        raise HTTPException(status_code=404, detail='Nie znaleziono')
    if item['owner'] != name:
        raise HTTPException(status_code=403, detail='Brak uprawnien')
    return {'id': locker_id, **item}

@app.post('/lockers/{locker_id}/open')
def open_locker(locker_id: int, body: OpenRequest, authorization: str | None = Header(default=None)):
    name = current_user(authorization)
    item = LOCKERS.get(locker_id)
    if not item:
        raise HTTPException(status_code=404, detail='Nie znaleziono')
    if item['owner'] != name:
        raise HTTPException(status_code=403, detail='Brak uprawnien')
    if body.request_id in USED_REQUESTS:
        raise HTTPException(status_code=409, detail='Powtorzone zadanie')
    USED_REQUESTS.add(body.request_id)
    item['state'] = 'open'
    return {'status': 'opened'}
