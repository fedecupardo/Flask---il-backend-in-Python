# Flask — il backend in Python

Svolgimento delle dispense **04.03 Flask: il backend in Python** e **04.04 Il primo server Flask e il collegamento con Angular**.

Il repository contiene un backend Flask con API REST e un frontend Angular che consuma le API. Le risposte teoriche e le spiegazioni delle prove autonome sono nel file [RISPOSTE.md](./RISPOSTE.md).

## Funzionalità

### Backend Flask
- `GET /api/profilo` e `GET /api/saluto/<nome>`
- `GET /api/ora` e `GET /api/somma?a=3&b=4`
- CRUD studenti: `GET`, `POST`, `PUT`, `PATCH`, `DELETE /api/studenti`
- `GET /api/dati` con pandas, filtro di ordinamento lato server e `GET /api/regioni`
- `POST /api/media` con validazione dei voti
- CORS, errori JSON uniformi e test automatici tramite Flask test client

### Frontend Angular
- **Profilo**: dati dal server, saluto personalizzato e orario del backend
- **Città**: tabella del CSV, filtro reattivo e ordinamento lato server
- **Media**: inserimento voti separati da virgola e risultato restituito da Flask

## Avvio in locale

Servono Python 3.12 e Node.js 24. Dalla radice del repository apri due terminali.

### 1. Backend

Linux, macOS o Codespaces:

```bash
cd backend
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python app.py
```

Windows PowerShell:

```powershell
cd backend
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python app.py
```

Il server è disponibile su `http://localhost:5000`. Puoi provare:
- `http://localhost:5000/api/profilo`
- `http://localhost:5000/api/ora`
- `http://localhost:5000/api/dati`
- `http://localhost:5000/api/regioni`

Per eseguire i controlli:

```bash
python prova_api.py
```

### 2. Frontend

Apri un secondo terminale dalla radice:

```bash
cd frontend
npm install
ng serve
```

Apri `http://localhost:4200`.

### Codespaces

Quando utilizzi Codespaces, avvia entrambi i server e imposta la porta **5000** su **Public** dalla scheda Ports. Copia l'URL inoltrato della porta 5000 e inseriscilo in entrambi i file:
- `frontend/src/environments/environment.ts`
- `frontend/src/environments/environment.development.ts`

Il valore deve terminare con `/api`, senza slash finale, per esempio:

```ts
export const environment = {
  apiUrl: 'https://NOME-CODESPACE-5000.app.github.dev/api',
};
```

L'URL è una configurazione pubblica, non una password. La porta 4200 può restare privata se usi il browser autenticato in Codespaces.

## Sicurezza e note

- La cartella `.venv/`, `node_modules/`, `__pycache__/` e i file `.env` sono esclusi da Git.
- CORS è aperto per l'esercitazione e lo sviluppo locale. In produzione andrebbe limitato all'origine effettiva del frontend.
- Il server è avviato con `debug=True` solo per lo sviluppo, mai per un deploy pubblico.
- Gli studenti sono conservati in una lista Python in memoria: i dati si azzerano quando Flask viene riavviato.
- Le città vengono lette da `backend/dati.csv` usando pandas.

## Struttura

```text
.
├── .gitignore
├── README.md
├── RISPOSTE.md
├── backend/
│   ├── .gitignore
│   ├── app.py
│   ├── dati.csv
│   ├── prova_api.py
│   └── requirements.txt
└── frontend/
    ├── angular.json
    ├── package.json
    └── src/app/
        ├── profilo/
        ├── tabella-citta/
        ├── media/
        └── services/
```
