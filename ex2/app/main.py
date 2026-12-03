from fastapi import FastAPI

app = FastAPI()

conteggio = {"controllo": 0, "saluto": 0}

@app.get("/contatore/{tipo}")
def contatore(tipo: str):
    if tipo == "controllo":
        conteggio["controllo"] += 1
        return {"chiamata" : "controllo salute", "totale": conteggio["controllo"]}
    elif tipo == "saluto":
        conteggio["saluto"] += 1
        return{"chiamata": "nuovo saluto", "benvenuto numero": conteggio["saluto"]}
    else:
        return{"errore": "tipo non valido"}


@app.post("/formatta")
def formatta(richiesta: dict):
    origine = richiesta.get("origine")

    if origine == "salva":
        nome = richiesta.get("valore", "")
        return {"nome_maiuscolo": nome.upper(), "lettere": len(nome)}
    elif origine == "agenda":
        dati = richiesta.get("valore", {})
        return {"campi_ricevuti": len(dati), "chiavi": list(dati.keys())}
    else:
        return {"errore": "origine non valida"}