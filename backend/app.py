from flask import Flask, abort, jsonify, request
from flask_cors import CORS

app = Flask(__name__)

# Per il laboratorio locale. In produzione limitare le origini:
# CORS(app, origins=["https://indirizzo-del-frontend.example"])
CORS(app)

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


@app.errorhandler(404)
def non_trovato(_errore):
    return jsonify({"errore": "risorsa non trovata"}), 404


@app.errorhandler(405)
def metodo_non_permesso(_errore):
    return jsonify({"errore": "metodo non permesso su questo endpoint"}), 405


if __name__ == "__main__":
    # debug=True è soltanto per lo sviluppo, mai per un server pubblico.
    app.run(debug=True, port=5000)
