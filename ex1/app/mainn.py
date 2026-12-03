from fastapi import FastAPI
import logging
import os
import requests

app = FastAPI()

livello_scelto = os.getenv("LOG_LEVEL", "INFO")
logging.basicConfig(level=livello_scelto)

URL_APP2 = "http://app2:8000"

@app.get("/salute")
def salute_controllo():
    logging.debug("La probe /salute stata chiamata!")
    try:
        r = requests.get(f"{URL_APP2}/contatore/controllo", timeout = 2).json()
    except requests.exceptions.RequestException:
        r = "ERRORE: app2 non disponibile"
    return {"status" : "ok", "da_app2" : r}


@app.get("/saluta/{nome}")
def saluta_c(nome: str):
    
    logging.info(f"Sto salutando {nome}")
    try:
        r = requests.get(f"{URL_APP2}/contatore/saluto", timeout = 2).json()
    except requests.exceptions.RequestException:
        r = "Errore: app2 non raggiunta"
    return {"messaggio" : f"ciao {nome}","da_app2": r}

@app.get("/salva/{nome}")
def salva_c(nome: str):
    if nome.isdigit():
        logging.error(f"Errore: l'utente ha inserito dei numeri ({nome}) invece di un nome!")
        return {"errore": "Inserisci un nome valido fatto di lettere, non numeri"}

    logging.info(f"Avvio salvataggio per {nome}")
    
    with open("data/log.txt", "a") as file:
        file.write(f"{nome} registrato\n")
    try:
        r = requests.post(
            f"{URL_APP2}/formatta",
            json={"origine": "salva", "valore": nome},
            timeout=2
        ).json()
    except requests.exceptions.RequestException:
        r = "ERRORE: app2 non raggiungibile"

    return {"risultato": f"movimenti di {nome} salvati nel file", "da_app2": r}

@app.post("/agenda")
def agenda_c(dati_grezzi: dict):
    print(f"JSON in entrata: {dati_grezzi}")
    try:
        r = requests.post(
            f"{URL_APP2}/formatta",
            json = {"origine": "agenda", "valore": dati_grezzi},
            timeout = 2
        ).json()
    except requests.exceptions.RequestException:
        r = "ERRORE: app2 non comunica"

    return {"dati_ricevuti": dati_grezzi, "da_app3" : r}