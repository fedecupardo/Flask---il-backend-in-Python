"""Controlli rapidi delle API usando il test client di Flask."""

from app import app


def esegui_test():
    client = app.test_client()

    # Profilo, saluto, orario e somma.
    risposta = client.get("/api/profilo")
    assert risposta.status_code == 200
    assert risposta.get_json()["nome"] == "Federico"

    risposta = client.get("/api/saluto/Federico")
    assert risposta.status_code == 200
    assert risposta.get_json()["messaggio"] == "Ciao, Federico!"

    risposta = client.get("/api/ora")
    assert risposta.status_code == 200
    assert risposta.get_json()["ora"]

    risposta = client.get("/api/somma?a=3&b=4")
    assert risposta.status_code == 200
    assert risposta.get_json()["somma"] == 7

    assert client.get("/api/somma?a=3").status_code == 400

    # CRUD: dettaglio inesistente, validazione, creazione, PATCH e cancellazione.
    assert client.get("/api/studenti/9999").status_code == 404

    risposta = client.post("/api/studenti", json={"nome": "Senza classe"})
    assert risposta.status_code == 400

    risposta = client.post("/api/studenti", json={"nome": "Linus", "classe": "5c"})
    assert risposta.status_code == 201
    nuovo = risposta.get_json()
    nuovo_id = nuovo["id"]
    assert nuovo["classe"] == "5C"

    risposta = client.patch(f"/api/studenti/{nuovo_id}", json={"classe": "5B"})
    assert risposta.status_code == 200
    assert risposta.get_json()["nome"] == "Linus"
    assert risposta.get_json()["classe"] == "5B"

    assert client.patch(f"/api/studenti/{nuovo_id}", json={}).status_code == 400

    risposta = client.put(
        f"/api/studenti/{nuovo_id}",
        json={"nome": "Linus Torvalds", "classe": "5A"},
    )
    assert risposta.status_code == 200
    assert risposta.get_json()["nome"] == "Linus Torvalds"

    assert client.delete(f"/api/studenti/{nuovo_id}").status_code == 204
    assert client.get(f"/api/studenti/{nuovo_id}").status_code == 404

    # CSV, ordinamento, regioni e calcolo della media.
    risposta = client.get("/api/dati")
    assert risposta.status_code == 200
    assert len(risposta.get_json()) == 10

    risposta = client.get("/api/dati?ordina=popolazione&verso=desc")
    assert risposta.status_code == 200
    righe = risposta.get_json()
    assert righe[0]["citta"] == "Roma"
    assert righe[0]["popolazione"] >= righe[-1]["popolazione"]

    assert client.get("/api/dati?ordina=colonna_inesistente").status_code == 400

    risposta = client.get("/api/regioni")
    assert risposta.status_code == 200
    assert any(regione["regione"] == "Lombardia" for regione in risposta.get_json())

    risposta = client.post("/api/media", json={"voti": [7, 8, 6.5]})
    assert risposta.status_code == 200
    assert risposta.get_json() == {"media": 7.17, "quanti": 3}

    assert client.post("/api/media", json={"voti": []}).status_code == 400
    assert client.post("/api/media", json={"voti": [7, "otto"]}).status_code == 400

    print("Tutti i test delle API sono stati superati.")


if __name__ == "__main__":
    esegui_test()
