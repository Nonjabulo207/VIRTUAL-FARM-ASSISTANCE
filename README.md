# FarmWise — Virtual Farm Assistance

FarmWise is a responsive digital farm-health platform that helps farmers identify, record and manage crop and livestock health concerns. It combines AI-assisted symptom and image analysis with live weather indicators, farm records, action planning and an offline fallback assessment.

> FarmWise provides decision support, not a confirmed diagnosis. Serious or rapidly spreading conditions should be assessed by a veterinarian, agricultural extension officer or other qualified professional.

## Why FarmWise?

Disease outbreaks can spread quickly, while professional help may not always be immediately available. FarmWise gives farmers one place to:

- document symptoms while they are visible;
- receive practical first-step guidance;
- monitor concerns over time;
- turn recommendations into farm tasks;
- identify weather conditions that may increase disease pressure; and
- prepare a useful case summary for a professional.

## Main features

### AI health assistant

- Guided crop and livestock assessment
- Symptom, severity, duration and affected-count capture
- Optional JPG, PNG or WEBP image analysis
- OpenAI-powered recommendations when an API key is available
- Local symptom-matching fallback when AI is unavailable
- Safety warnings and professional escalation guidance

### Farm dashboard

- Overview of total, open and resolved cases
- Tasks requiring attention
- Daily farming guidance
- Current temperature, humidity, wind and rain probability
- Location-based weather with browser permission

### Records and follow-up

- Persistent health records using browser local storage
- Search and filter functionality
- Open, monitoring and resolved case states
- Dated action plan with normal and high-priority tasks
- Copyable case summaries for veterinarians or extension officers

### Early-warning support

- Weather-based fungal-disease and field-work indicators
- Alerts based on repeated crop or livestock concerns
- Knowledge centre covering prevention, biosecurity and useful field observations
- Clear emergency guidance for serious animal symptoms

## Technology stack

| Layer | Technology |
|---|---|
| User interface | HTML5, CSS3 and JavaScript |
| Web server | Python and Flask |
| AI analysis | OpenAI Responses API |
| Weather | Open-Meteo Forecast API |
| Local persistence | Browser `localStorage` |
| Public development tunnel | ngrok |
| Testing | Python `unittest` and Flask test client |

## Project structure

```text
VIRTUAL-FARM-ASSISTANCE/
├── app.py              # Flask server and OpenAI integration
├── index.html          # Application interface
├── style.css           # Responsive design and components
├── script.js           # Dashboard, records, tasks and weather logic
├── requirements.txt    # Python dependencies
├── .env.example        # Environment-variable example
└── tests/
    └── test_app.py     # Backend and security tests
```

## Getting started

### 1. Clone the repository

```bash
git clone https://github.com/Nonjabulo207/VIRTUAL-FARM-ASSISTANCE.git
cd VIRTUAL-FARM-ASSISTANCE
```

### 2. Create a Python environment

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

On Windows PowerShell, activate the environment with:

```powershell
.venv\Scripts\Activate.ps1
```

### 3. Configure OpenAI

Export the API key in the terminal before starting the server:

```bash
export OPENAI_API_KEY="your-api-key"
```

Windows PowerShell:

```powershell
$env:OPENAI_API_KEY="your-api-key"
```

The model can be changed through `OPENAI_MODEL`. The project currently defaults to `gpt-4o-mini`.

```bash
export OPENAI_MODEL="gpt-4o-mini"
```

Never place a real API key in `script.js`, `.env.example` or Git history. OpenAI API usage is billed separately from ChatGPT and requires available API credits.

### 4. Start FarmWise

```bash
python3 app.py
```

Open [http://localhost:5050](http://localhost:5050) in a browser.

FarmWise remains usable without an OpenAI key. In that mode, it clearly labels results as an offline assessment and uses its built-in symptom rules.

## Share a development version with ngrok

Create a free ngrok account and install the ngrok command-line tool. Add the account token directly in your terminal:

```bash
ngrok config add-authtoken YOUR_NGROK_AUTHTOKEN
```

Keep FarmWise running and start the tunnel in a second terminal:

```bash
ngrok http 5050
```

Open the HTTPS address displayed by ngrok. The tunnel is intended for demonstrations and development testing, not permanent production hosting.

## Running the tests

```bash
python3 -m unittest discover -s tests -v
```

The test suite covers:

- loading the main application;
- blocking access to hidden project files;
- handling a missing OpenAI API key; and
- sending a valid assessment through the OpenAI integration using a mocked response.

## API endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| `GET` | `/` | Loads the FarmWise interface |
| `GET` | `/api/health` | Returns the server health status |
| `POST` | `/api/diagnose` | Analyses symptoms and an optional image |

The diagnosis endpoint accepts multipart form data containing `category`, `name`, `symptoms` and an optional `photo`.

## Data and privacy

- Farm profiles, tasks and health records are stored in the current browser.
- Uploaded photos are sent to OpenAI only when AI analysis is configured and requested.
- Photos are not written to the local server by this application.
- API keys remain on the Flask server and are never returned to the browser.
- Clearing browser storage removes locally saved farm information.

## Current limitations

- Browser local storage does not synchronize between devices.
- Weather alerts indicate environmental risk, not verified local disease outbreaks.
- The offline checker covers a limited group of common symptom patterns.
- Professional contacts are guidance categories rather than a live regional directory.
- The Flask development server and ngrok tunnel are not a production deployment.

## Suggested next steps

- Add user accounts and a persistent database
- Add verified regional disease-alert feeds
- Add multilingual and voice assistance
- Support offline-first synchronization for low-connectivity farms
- Add a location-aware veterinarian and extension-office directory
- Validate recommendations with agricultural and veterinary professionals
- Deploy behind a production web server with authentication and rate limiting

## Safety notice

Do not use FarmWise as the sole basis for medicine, pesticide or dosage decisions. For breathing difficulty, collapse, seizures, severe bleeding, poisoning, unusual deaths or rapidly spreading disease, isolate the affected area where safe and contact the appropriate professional immediately.
