# RISPOSTE — Flask e collegamento con Angular

Svolgimento delle dispense **04.03 — Flask: il backend in Python** e **04.04 — Il primo server Flask e il collegamento con Angular**.

---

# 1. Dispensa 04.03 — Flask: il backend in Python

## Domande di verifica

### 1. Perché Flask è un microframework? Tre funzioni incluse e tre da aggiungere

Flask è definito microframework perché il suo nucleo è piccolo: fornisce gli strumenti essenziali per creare un'applicazione web senza imporre una struttura complessa.

Tra le funzioni già incluse ci sono:
- il server di sviluppo con ricaricamento automatico e debugger;
- il routing, cioè il collegamento tra metodo HTTP, URL e funzione Python;
- la lettura delle richieste e la creazione delle risposte JSON con i codici di stato.

Altre funzioni si aggiungono con librerie esterne:
- accesso al database, per esempio PyMySQL;
- CORS, tramite `flask-cors`;
- lettura delle variabili da file `.env`, tramite `python-dotenv`.

### 2. A che cosa serve un ambiente virtuale? Comandi per crearlo e attivarlo

L'ambiente virtuale contiene le librerie usate da un singolo progetto Python. In questo modo le dipendenze di progetti diversi non entrano in conflitto.

Creazione, dalla cartella del progetto:

```bash
python -m venv .venv
```

Attivazione in Linux, macOS e Codespaces:

```bash
source .venv/bin/activate
```

Attivazione in Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

In Windows Prompt dei comandi:

```bat
.venv\Scripts\activate.bat
```

Per uscire dall'ambiente:

```bash
deactivate
```

Quando è attivo, il terminale mostra il prefisso `(.venv)`.

### 3. Che cosa contiene requirements.txt e perché si carica questo file invece di .venv?

`requirements.txt` contiene l'elenco dei pacchetti Python necessari al progetto. In questo repository contiene:

- `flask`: framework per realizzare il server web e le API;
- `flask-cors`: permette al browser di leggere le risposte provenienti da un'origine diversa;
- `pandas`: legge e gestisce i dati tabellari del file CSV;
- `python-dotenv`: permette di caricare configurazioni da un file `.env`.

Si carica `requirements.txt` perché è un semplice elenco di dipendenze che può essere usato per ricreare l'ambiente. La cartella `.venv` è pesante, dipende dal sistema operativo e non deve essere caricata su GitHub.

### 4. Che cosa fa @app.get("/api/studenti")? Forma equivalente con @app.route

Il decoratore registra la funzione che si trova subito sotto come gestore delle richieste HTTP GET all'indirizzo `/api/studenti`.

La forma equivalente è:

```python
@app.route("/api/studenti", methods=["GET"])
def elenco_studenti():
    return jsonify(studenti)
```

La forma moderna usata nel progetto è:

```python
@app.get("/api/studenti")
def elenco_studenti():
    return jsonify(studenti)
```

### 5. Come si leggono parametro del percorso, query string e body JSON?

**Parametro del percorso:** si inserisce tra parentesi angolari nella route e diventa un argomento della funzione.

```python
@app.get("/api/studenti/<int:id_studente>")
def dettaglio_studente(id_studente):
    ...
```

**Query string:** si legge con `request.args.get()`. Per esempio:

```python
classe = request.args.get("classe")
pagina = request.args.get("pagina", 1, type=int)
```

Una richiesta come `/api/studenti?classe=5A&pagina=2` produce classe `"5A"` e pagina `2`.

**Body JSON:** si legge con `request.get_json()` oppure, per gestire manualmente gli errori, con:

```python
dati = request.get_json(silent=True)
```

Il body deve essere inviato con l'header `Content-Type: application/json`.

### 6. Differenza tra request.get_json() e request.get_json(silent=True)

`request.get_json()` prova a decodificare il body JSON e genera una risposta di errore quando il contenuto non è JSON valido o il tipo di contenuto è errato. In particolare Flask può restituire 415 se manca il corretto Content-Type e 400 se il JSON è malformato.

Con `silent=True`, invece, Flask restituisce `None` in caso di body assente o JSON non valido. È utile nelle API perché il programmatore può rispondere con un messaggio JSON uniforme, per esempio:

```python
dati = request.get_json(silent=True)
if not isinstance(dati, dict):
    return jsonify({"errore": "il body deve essere un oggetto JSON"}), 400
```

### 7. Return per creare e cancellare una risorsa

Dopo aver creato una risorsa, restituisco l'oggetto creato con il suo ID e il codice 201:

```python
return jsonify(nuovo_studente), 201
```

Dopo aver cancellato una risorsa, restituisco una risposta senza body con codice 204:

```python
return "", 204
```

### 8. Perché debug è utile nello sviluppo e pericoloso in produzione?

In sviluppo, `debug=True` riavvia automaticamente il server quando viene modificato il codice e mostra una pagina interattiva con i dettagli degli errori. In un server pubblico è pericoloso perché il debugger può esporre informazioni interne e permettere a chi lo raggiunge di eseguire codice sulla macchina. In produzione si usa un server WSGI, per esempio Gunicorn, e si disattiva il debug.

### 9. Perché bisogna controllare anche il tipo dei campi, oltre alla presenza?

Il client può inviare qualsiasi contenuto: una lista al posto di un oggetto, un numero al posto di una stringa, un campo mancante o una stringa vuota. Se il backend usa un dato senza controllarlo, può verificarsi un'eccezione e la richiesta può terminare con un errore 500. Il backend deve quindi verificare presenza, tipo, contenuto e limiti dei dati prima di usarli.

### 10. Che cos'è CORS? Perché curl funziona ma Angular no? Come si configura?

CORS (Cross-Origin Resource Sharing) è una regola di sicurezza applicata dal browser. Se il frontend Angular e il backend Flask hanno origini diverse, il browser rende disponibile la risposta JavaScript soltanto se Flask autorizza l'origine con gli header CORS.

`curl` non applica le regole CORS del browser, quindi può leggere la risposta anche quando Angular viene bloccato.

In sviluppo si abilita con:

```python
from flask_cors import CORS
CORS(app)
```

In produzione è meglio autorizzare soltanto l'origine del frontend:

```python
CORS(app, origins=["https://app.example.com"])
```

CORS non sostituisce autenticazione e autorizzazione: non impedisce a un client esterno di inviare richieste al server.

### 11. Descrivi il viaggio di una GET Angular verso Flask

1. Il componente chiama il metodo di un servizio Angular.
2. Il servizio restituisce un `Observable`; la richiesta parte quando il componente chiama `subscribe()`.
3. `HttpClient` prepara la richiesta e il browser la invia a Flask, indicando l'origine della pagina.
4. Flask trova la route tramite metodo e percorso, esegue la funzione e prepara il JSON con `jsonify()`.
5. `flask-cors` aggiunge gli header CORS alla risposta.
6. Il browser controlla gli header CORS. Se non autorizzano l'origine, nasconde la risposta ad Angular e il client riceve un errore di rete con stato 0.
7. Se la risposta è autorizzata, `HttpClient` converte il JSON in oggetti TypeScript e chiama la funzione `next` dell'Observable.
8. Il componente salva i dati in un `signal`. Angular rileva il cambiamento e aggiorna le parti del template che leggono quel signal.

### 12. Perché usare un formato uniforme per gli errori?

Se alcune route restituiscono `{"error": "..."}` e altre `{"message": "..."}`, il frontend deve conoscere e gestire più formati. Questo rende il codice più complesso e aumenta il rischio di non mostrare l'errore corretto. In tutto il progetto uso quindi un formato unico:

```json
{"errore": "messaggio leggibile"}
```

Il frontend cerca sempre il messaggio nel campo `err.error.errore`.

## Prove autonome della dispensa 04.03

### GET /api/ora

Restituisce l'orario del server in formato ISO con precisione al secondo:

```python
from datetime import datetime

@app.get("/api/ora")
def ora():
    return jsonify({"ora": datetime.now().isoformat(timespec="seconds")})
```

### GET /api/somma

Legge due interi dalla query string. Se uno dei parametri manca o non è un intero, restituisce 400:

```python
@app.get("/api/somma")
def somma():
    a = request.args.get("a", type=int)
    b = request.args.get("b", type=int)
    if a is None or b is None:
        return jsonify({"errore": "servono i parametri a e b"}), 400
    return jsonify({"somma": a + b})
```

Esempio: `GET /api/somma?a=3&b=4` restituisce `{"somma": 7}`; `GET /api/somma?a=3` restituisce 400.

### PATCH /api/studenti/<id>

La route modifica soltanto i campi presenti nel body. Accetta `nome`, `classe` o entrambi; controlla i tipi e rifiuta un body vuoto o campi diversi da quelli previsti. Per esempio:

```bash
curl -X PATCH -H "Content-Type: application/json" \
  -d '{"classe":"5B"}' \
  http://localhost:5000/api/studenti/1
```

Il nome resta invariato e cambia soltanto la classe.

### Controlli con il test client

Nel file `backend/prova_api.py` vengono eseguiti tre controlli richiesti dalla dispensa:
- uno studente inesistente restituisce 404;
- un POST senza classe restituisce 400;
- dopo una cancellazione riuscita, il GET dello stesso ID restituisce 404.

Lo script contiene anche controlli aggiuntivi per profilo, saluto, media, CSV, ordinamento, regioni, somma e PATCH. Si esegue con `python prova_api.py` dalla cartella `backend`.

---

# 2. Laboratorio 04.04 — Il primo server Flask e il collegamento con Angular

## Domande a cui rispondere

### 1. Perché Flask si definisce microframework? Quali pacchetti sono stati aggiunti?

Flask è un microframework perché contiene il nucleo necessario a ricevere richieste web, selezionare la route e costruire la risposta, ma lascia al programmatore la scelta delle altre librerie.

In questo laboratorio:
- **Flask** crea il server e gli endpoint REST;
- **flask-cors** abilita la condivisione delle risposte con Angular, che gira su un'altra origine;
- **pandas** legge il CSV e lo trasforma in dati tabellari;
- **python-dotenv** è incluso tra le dipendenze del progetto per eventuali configurazioni future tramite file `.env`.

### 2. Che cosa succede quando Angular fa GET /api/profilo? Dove interviene CORS?

Il servizio `ProfiloService` crea una richiesta con `HttpClient` e restituisce un Observable. Quando il componente chiama `subscribe()`, il browser invia la richiesta a Flask. Flask trova la route `/api/profilo`, crea l'oggetto JSON e lo restituisce. `flask-cors` aggiunge gli header che autorizzano l'origine Angular. Il browser controlla tali header; se la verifica passa, `HttpClient` converte il JSON e il componente riceve i dati nella funzione `next`. Il componente salva i dati in un signal e Angular aggiorna la pagina.

CORS interviene nella risposta tra Flask e il browser: è il browser che verifica gli header prima di consegnare la risposta al codice Angular.

### 3. Perché la proprietà semplice lasciava la pagina in attesa? Perché Ricarica mostrava il profilo? Perché i signal risolvono?

Il componente usava una proprietà semplice, assegnando i dati con `this.profilo = dati`. La risposta HTTP arrivava, ma Angular non riceveva una notifica del cambiamento. Quando si premeva Ricarica, il clic era un evento del template e causava un nuovo aggiornamento della vista: a quel punto la pagina mostrava il dato già arrivato. Un signal, aggiornato con `this.profilo.set(dati)`, avvisa Angular del cambiamento e fa aggiornare subito il template che lo legge.

### 4. Perché il browser segnalava un errore, ma Flask registrava 200? Chi applica CORS?

Flask riceveva la richiesta ed eseguiva correttamente la route, perciò registrava una risposta 200. Tuttavia, non avendo inviato l'header CORS necessario, il browser bloccava la risposta e non la consegnava al codice Angular. CORS è quindi applicato dal browser, mentre Flask deve inviare gli header che autorizzano l'origine.

### 5. Perché la porta 5000 deve essere Public in Codespaces mentre la 4200 può restare privata?

Il frontend gira nel browser sulla porta 4200 e viene aperto dall'utente tramite la sessione autenticata di Codespaces. Le chiamate API partono invece dal browser verso la porta 5000. Se la porta 5000 resta Private, la richiesta del frontend può essere respinta dal proxy perché non è accessibile come endpoint pubblico. Per questo la dispensa chiede di impostare Public la porta 5000. La porta 4200 può rimanere privata perché viene usata direttamente dall'utente autenticato per visualizzare l'app.

Una porta pubblica è raggiungibile da chiunque conosca l'indirizzo: per questo nel laboratorio si devono usare dati dimostrativi, non informazioni personali.

### 6. Perché apiUrl si trova nei file environment e perché qui possono essere caricati su GitHub?

L'indirizzo del backend è una configurazione che può cambiare tra locale e Codespaces. Mettendolo nei file environment, il servizio Angular non deve essere modificato quando cambia l'indirizzo: importa sempre `environment.apiUrl`.

In questo laboratorio l'URL del server è un indirizzo pubblico, non una password o una chiave segreta, quindi può essere caricato su GitHub. Nel laboratorio 04.02 la chiave NASA è una credenziale personale e deve essere esclusa dal repository. Anche se la si esclude da Git, una chiave inserita nel frontend può essere vista nella scheda Network del browser: per mantenere davvero segreta una credenziale, la chiamata deve essere eseguita da un backend.

### 7. Che cosa restituisce df.to_dict(orient="records") e perché è comodo?

Restituisce una lista di dizionari, uno per ogni riga del DataFrame. Ogni dizionario contiene i valori delle colonne, per esempio:

```json
[
  {"citta": "Roma", "regione": "Lazio", "popolazione": 2748000},
  {"citta": "Milano", "regione": "Lombardia", "popolazione": 1372000}
]
```

Questa forma è comoda perché Flask può convertirla direttamente in JSON con `jsonify` e Angular può attraversare l'array per costruire le righe della tabella.

### 8. Perché cittaFiltrate è un computed e non un metodo che modifica citta?

`citta` deve conservare tutti i dati ricevuti dal server e `filtro` contiene il testo inserito dall'utente. `cittaFiltrate` è il risultato derivato da questi due valori. Un `computed` si ricalcola automaticamente quando cambia uno dei signal da cui dipende e non modifica i dati originali. In questo modo la tabella mostra il sottoinsieme corretto senza perdere le righe caricate.

### 9. Che cosa contiene requirements.txt e come si ricrea l'ambiente?

In questo repository contiene:
- `flask`;
- `flask-cors`;
- `pandas`;
- `python-dotenv`.

Dopo aver clonato il repository, dalla cartella `backend` un compagno esegue:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Su Windows PowerShell, il comando di attivazione è:

```powershell
.\.venv\Scripts\Activate.ps1
```

## Prove autonome del laboratorio 04.04

### Livello 1 — Ora del server

L'endpoint Flask `GET /api/ora` restituisce un oggetto con la stringa dell'orario. In Angular il servizio `ProfiloService.getOra()` chiama l'endpoint e il componente salva il risultato in `signal<string>`. È un signal perché l'ora arriva in modo asincrono e cambia quando si effettua una nuova richiesta; il template deve aggiornarsi appena arriva il dato.

### Livello 2 — Calcolo della media dei voti

Flask espone `POST /api/media`. Riceve un body come:

```json
{"voti": [7, 8, 6.5]}
```

Controlla che il body sia un oggetto, che `voti` sia una lista non vuota e che ogni elemento sia un numero valido. Restituisce:

```json
{"media": 7.17, "quanti": 3}
```

Se la lista manca, è vuota o contiene valori non numerici, risponde 400 con `{"errore": "..."}`. In Angular la pagina Media divide il testo inserito con la virgola, invia i valori al servizio e mostra il risultato o il messaggio restituito dal backend (`err.error.errore`).

### Livello 3 — Ordinamento lato server e totali per regione

`GET /api/dati` accetta i parametri `ordina` e `verso`. Un esempio è:

```text
/api/dati?ordina=popolazione&verso=desc
```

Il backend verifica che il nome della colonna esista nel DataFrame e applica:

```python
df.sort_values(ordina, ascending=(verso != "desc"))
```

Se la colonna non esiste, restituisce 400 con un messaggio JSON. In Angular le intestazioni della tabella sono cliccabili: il primo clic ordina in modo crescente, un secondo clic sulla stessa colonna inverte il verso. Il servizio passa i parametri con `HttpParams`.

L'endpoint `GET /api/regioni` calcola la popolazione totale per regione con:

```python
df.groupby("regione", as_index=False)["popolazione"].sum()
```

La pagina Città mostra sia il totale per ogni città sia il riepilogo regionale.

---

## Avvio e verifica

Dalla radice del repository, in due terminali separati:

**Terminale 1 — backend**

```bash
cd backend
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python app.py
```

**Terminale 2 — frontend**

```bash
cd frontend
npm install
ng serve
```

Aprire `http://localhost:4200`. Per verificare rapidamente le API, dal terminale backend eseguire `python prova_api.py`.

In Codespaces, impostare la visibilità della porta 5000 su Public e sostituire `apiUrl` in entrambi i file environment Angular con l'indirizzo inoltrato della porta 5000 seguito da `/api`.
