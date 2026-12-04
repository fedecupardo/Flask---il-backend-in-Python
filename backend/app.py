from datetime import datetime
import math
from pathlib import Path

import pandas as pd
from flask import Flask, abort, jsonify, request
from flask_cors import CORS

app = Flask(__name__)

# Per il laboratorio locale. In produzione limitare le origini:
# CORS(app, origins=["https://indirizzo-del-frontend.example"])
CORS(app)

FILE_CSV = Path(__file__).parent / 'dati.csv'

# Archivio dimostrativo in memoria: viene azzerato al riavvio del server.
studenti = [
    {"id": 1, "nome": "Ada", "classe": "5A"},
    {"id": 2, "nome": "Alan", "classe": "5B"},
    {"id": 3, "nome": "Grace", "classe": "5A"},
]


@app.get("/")
def home():
    return jsonify({"messaggio": "Server Flask attivo", "api": "/api"})


@app.get("/api/profilo")
def profilo():
    return jsonify({
        "nome": "Federico",
        "ruolo": "studente",
        "linguaggi": ["Python", "TypeScript", "SQL"],
    })


@app.get("/api/saluto/<string:nome>")
def saluto(nome):
    return jsonify({"messaggio": f"Ciao, {nome}!"})


def trova_studente(id_studente):
    for studente in studenti:
        if studente["id"] == id_studente:
            return studente
    return None


def nuovo_id():
    return max((studente["id"] for studente in studenti), default=0) + 1


def valida_studente(dati):
    """Restituisce un messaggio di errore oppure None se i dati sono validi."""
    if not isinstance(dati, dict):
        return "il body deve essere un oggetto JSON"

    nome = dati.get("nome")
    classe = dati.get("classe")

    if not isinstance(nome, str) or not nome.strip():
        return "il campo 'nome' è obbligatorio"
    if len(nome.strip()) > 50:
        return "il nome non può superare i 50 caratteri"
    if not isinstance(classe, str) or not classe.strip():
        return "il campo 'classe' è obbligatorio"

    return None


@app.get("/api/studenti")
def elenco_studenti():
    classe = request.args.get("classe")
    if classe:
        return jsonify([
            studente for studente in studenti
            if studente["classe"] == classe.strip().upper()
        ])
    return jsonify(studenti)


@app.get("/api/studenti/<int:id_studente>")
def dettaglio_studente(id_studente):
    studente = trova_studente(id_studente)
    if studente is None:
        abort(404)
    return jsonify(studente)


@app.post("/api/studenti")
def crea_studente():
    dati = request.get_json(silent=True)
    errore = valida_studente(dati)
    if errore:
        return jsonify({"errore": errore}), 400

    studente = {
        "id": nuovo_id(),
        "nome": dati["nome"].strip(),
        "classe": dati["classe"].strip().upper(),
    }
    studenti.append(studente)
    return jsonify(studente), 201


@app.put("/api/studenti/<int:id_studente>")
def sostituisci_studente(id_studente):
    studente = trova_studente(id_studente)
    if studente is None:
        abort(404)

    dati = request.get_json(silent=True)
    errore = valida_studente(dati)
    if errore:
        return jsonify({"errore": errore}), 400

    studente["nome"] = dati["nome"].strip()
    studente["classe"] = dati["classe"].strip().upper()
    return jsonify(studente)


@app.delete("/api/studenti/<int:id_studente>")
def elimina_studente(id_studente):
    studente = trova_studente(id_studente)
    if studente is None:
        abort(404)

    studenti.remove(studente)
    return "", 204


@app.get("/api/ora")
def ora():
    return jsonify({"ora": datetime.now().isoformat(timespec="seconds")})


@app.get("/api/somma")
def somma():
    a = request.args.get("a", type=int)
    b = request.args.get("b", type=int)
    if a is None or b is None:
        return jsonify({"errore": "servono i parametri a e b, entrambi interi"}), 400
    return jsonify({"somma": a + b})


@app.patch("/api/studenti/<int:id_studente>")
def aggiorna_parziale_studente(id_studente):
    studente = trova_studente(id_studente)
    if studente is None:
        abort(404)

    dati = request.get_json(silent=True)
    if not isinstance(dati, dict):
        return jsonify({"errore": "il body deve essere un oggetto JSON"}), 400
    if not dati:
        return jsonify({"errore": "invia almeno uno tra nome e classe"}), 400
    if any(campo not in ("nome", "classe") for campo in dati):
        return jsonify({"errore": "sono ammessi soltanto i campi nome e classe"}), 400

    if "nome" in dati:
        nome = dati["nome"]
        if not isinstance(nome, str) or not nome.strip():
            return jsonify({"errore": "il campo 'nome' deve essere una stringa non vuota"}), 400
        if len(nome.strip()) > 50:
            return jsonify({"errore": "il nome non può superare i 50 caratteri"}), 400

    if "classe" in dati:
        classe = dati["classe"]
        if not isinstance(classe, str) or not classe.strip():
            return jsonify({"errore": "il campo 'classe' deve essere una stringa non vuota"}), 400

    if "nome" in dati:
        studente["nome"] = dati["nome"].strip()
    if "classe" in dati:
        studente["classe"] = dati["classe"].strip().upper()

    return jsonify(studente)


@app.post("/api/media")
def calcola_media():
    dati = request.get_json(silent=True)
    if not isinstance(dati, dict):
        return jsonify({"errore": "il body deve essere un oggetto JSON"}), 400

    voti = dati.get("voti")
    if not isinstance(voti, list) or len(voti) == 0:
        return jsonify({"errore": "invia una lista di voti non vuota"}), 400

    for voto in voti:
        if (
            isinstance(voto, bool)
            or not isinstance(voto, (int, float))
            or not math.isfinite(voto)
        ):
            return jsonify({"errore": "tutti i voti devono essere numeri validi"}), 400

    return jsonify({
        "media": round(sum(voti) / len(voti), 2),
        "quanti": len(voti),
    })


@app.get("/api/dati")
def dati():
    """Restituisce le città del CSV, con ordinamento opzionale."""
    df = pd.read_csv(FILE_CSV).fillna("")
    ordina = request.args.get("ordina")
    verso = request.args.get("verso", "asc").lower()

    if verso not in ("asc", "desc"):
        return jsonify({"errore": "il parametro 'verso' deve essere asc oppure desc"}), 400

    if ordina:
        if ordina not in df.columns:
            return jsonify({"errore": "colonna di ordinamento non valida"}), 400
        df = df.sort_values(ordina, ascending=(verso != "desc"))

    return jsonify(df.to_dict(orient="records"))


@app.get("/api/regioni")
def regioni():
    """Restituisce la popolazione totale per ciascuna regione."""
    df = pd.read_csv(FILE_CSV).fillna("")
    totali = df.groupby("regione", as_index=False)["popolazione"].sum()
    return jsonify(totali.to_dict(orient="records"))


@app.errorhandler(404)
def non_trovato(_errore):
    return jsonify({"errore": "risorsa non trovata"}), 404


@app.errorhandler(405)
def metodo_non_permesso(_errore):
    return jsonify({"errore": "metodo non permesso su questo endpoint"}), 405


if __name__ == "__main__":
    # debug=True è soltanto per lo sviluppo, mai per un server pubblico.
    app.run(debug=True, port=5000)
