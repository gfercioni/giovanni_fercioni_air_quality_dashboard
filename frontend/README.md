# Frontend - Air Quality Dashboard

Applicazione web Nuxt 3 per la visualizzazione dei dati di qualità dell'aria dalle stazioni di monitoraggio ZeroC.

## Requisiti

- **Node.js**: 18.x o superiore
- **npm**: 9.x o superiore

Verifica le versioni installate:
```bash
node --version
npm --version
```

## Installazione
```bash
# Dalla cartella frontend/
cd frontend

# Installa dipendenze
npm install
```

## Avvio in sviluppo
```bash
npm run dev
```

L'applicazione sarà disponibile su: **http://localhost:3000**

**IMPORTANTE**: Assicurati che il backend sia attivo su `http://localhost:5000` prima di avviare il frontend.

## Variabili d'ambiente

### Configurazione API Backend

L'URL del backend è configurato in `nuxt.config.ts`:
```typescript
runtimeConfig: {
  public: {
    apiBase: 'http://localhost:5000/api'
  }
}
```

Per modificare l'URL in produzione, crea un file `.env`:
```bash
NUXT_PUBLIC_API_BASE=https://your-api-url.com/api
```

## Build per produzione
```bash
# Build dell'applicazione
npm run build

# Preview della build
npm run preview
```

## Funzionalità

### Pagina principale (`/`)
- Lista di tutte le stazioni di monitoraggio
- Card cliccabili con informazioni base:
  - Nome della stazione
  - Sito di installazione
  - Indirizzo

### Pagina dettaglio (`/station/:id`)
- Informazioni complete della stazione
- **Medie ponderate** degli ultimi 7 giorni per ogni metrica
  - Weighted Min
  - Weighted Average  
  - Weighted Max
- Tabella con i dati giornalieri degli ultimi 10 giorni:
  - Data
  - Min
  - Average
  - Max
  - Sample Size

### Metriche visualizzate

**Inquinanti**:
- PM10 (Particolato ≤10µm)
- PM2.5 (Particolato ≤2.5µm)
- NO2 (Biossido di azoto)
- SO2 (Biossido di zolfo)
- O3 (Ozono)

**Dati meteorologici**:
- Pioggia
- Vento
- Pressione atmosferica

## Gestione dati mancanti

Il frontend gestisce automaticamente:
- **Valori null**: Mostrati come "N/A"
- **Metriche senza dati**: Visualizzate con placeholder
- **Errori di caricamento**: Messaggi di errore user-friendly

## Tecnologie utilizzate

- **Nuxt 3.20.0** - Framework Vue.js con SSR
- **Vue 3.5.23** - Framework JavaScript reattivo
- **Tailwind CSS** - Framework CSS utility-first
- **TypeScript** - Type safety e autocompletamento

## Struttura del progetto
```
frontend/
├── app/
│   └── app.vue              # Root component con <NuxtPage>
├── pages/
│   ├── index.vue            # Lista stazioni (route: /)
│   └── station/
│       └── [id].vue         # Dettaglio stazione (route: /station/:id)
├── composables/
│   └── useApi.ts            # API client e logica di fetch
├── nuxt.config.ts           # Configurazione Nuxt
├── tsconfig.json            # Configurazione TypeScript
└── package.json             # Dipendenze e scripts
```

## API Client (`composables/useApi.ts`)

Il composable `useApi` fornisce due metodi:
```typescript
const { getStations, getStation } = useApi()

// Recupera lista stazioni
const stations = await getStations()

// Recupera dettaglio stazione con metriche
const station = await getStation(stationId)
```

Il metodo `getStation` combina automaticamente:
1. Informazioni base dalla lista stazioni (nome, sito, indirizzo)
2. Metriche e dati dall'endpoint di dettaglio

## Note

- Il frontend richiede che il **backend sia attivo** su `http://localhost:5000`
- I dati provengono dall'API reale ZeroC tramite il backend proxy
- Le medie ponderate sono calcolate lato backend secondo la formula specificata
- L'applicazione è completamente responsive (desktop, tablet, mobile)

## Troubleshooting

**Errore "Cannot connect to backend"**:
- Verifica che il backend sia attivo su `http://localhost:5000`
- Controlla che CORS sia abilitato nel backend Flask

**Pagina bianca o 404**:
- Cancella la cartella `.nuxt/` e riavvia: `rm -rf .nuxt && npm run dev`

**Errori TypeScript nell'editor**:
- Ignora gli errori di auto-import di Nuxt (es. `useRuntimeConfig`, `useFetch`)
- Questi sono risolti automaticamente a runtime da Nuxt



# Nuxt Minimal Starter

Look at the [Nuxt documentation](https://nuxt.com/docs/getting-started/introduction) to learn more.

## Setup

Make sure to install dependencies:

```bash
# npm
npm install

# pnpm
pnpm install

# yarn
yarn install

# bun
bun install
```

## Development Server

Start the development server on `http://localhost:3000`:

```bash
# npm
npm run dev

# pnpm
pnpm dev

# yarn
yarn dev

# bun
bun run dev
```

## Production

Build the application for production:

```bash
# npm
npm run build

# pnpm
pnpm build

# yarn
yarn build

# bun
bun run build
```

Locally preview production build:

```bash
# npm
npm run preview

# pnpm
pnpm preview

# yarn
yarn preview

# bun
bun run preview
```

Check out the [deployment documentation](https://nuxt.com/docs/getting-started/deployment) for more information.
