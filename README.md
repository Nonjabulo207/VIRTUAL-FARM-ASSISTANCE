# FarmWise — Virtual Farm Assistance

FarmWise is a digital farm-health workspace that uses OpenAI to help farmers investigate crop and livestock symptoms. It combines photo-assisted triage with local farm records, action tracking, live weather risk indicators, alerts and practical prevention guides.

## Technologies used

- HTML
- CSS
- JavaScript
- Browser local storage
- Python and Flask
- OpenAI Responses API
- ngrok for a public test link

## Features

- Select crop or livestock assistance
- Enter symptoms and receive basic advice
- Upload and preview a photo
- Save and update health records in the browser
- Convert recommendations into tracked farm tasks
- View live local weather and weather-related health risks
- Maintain a farm profile and professional-ready case summaries
- Use an offline symptom checker when OpenAI is unavailable
- Responsive design for computers and mobile phones

## How to run the project

Create a virtual environment and install the packages:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Set your OpenAI API key in the terminal. Do not put it in `script.js`:

```bash
export OPENAI_API_KEY="your-key-here"
```

Start the application:

```bash
python3 app.py
```

Then visit <http://localhost:5050>.

## Share with ngrok

Create a free ngrok account, install ngrok and add the authtoken shown in your ngrok dashboard. With the Flask app still running, open another terminal and run:

```bash
ngrok config add-authtoken YOUR_NGROK_AUTHTOKEN
ngrok http 5050
```

Share the HTTPS address shown by ngrok. Keep both terminal windows open while the website is being used.

## Important note

The OpenAI API is billed separately from ChatGPT and is not guaranteed to be free. Eligible accounts may have API credits. If the API is unavailable, the website automatically uses its simple JavaScript symptom checker. This project should not replace advice from a veterinarian or agricultural expert.
