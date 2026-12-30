# FileSure

FileSure is a small FastAPI application for bulk CIN and LLPIN format validation. It decodes selected CIN fields and optionally enriches valid CINs with company records from the data.gov.in RoC-wise Company Master Data resource.

## Features

- Accepts up to 500 identifiers, one per line in the browser.
- Trims whitespace and normalizes identifiers to uppercase.
- Ignores blank lines and preserves duplicates.
- Validates CIN structure and decodes listing status, industry code, state, incorporation year, company classification and registration number.
- Validates the currently implemented LLPIN pattern.
- Optionally retrieves company data for format-valid CINs.
- Keeps format validity separate from company-data lookup results.
- Serves the frontend and API from one FastAPI application.

## Important validation limitations

- A format-valid identifier is not proof of current legal registration or active status.
- The company-data lookup is supplementary data from data.gov.in, not a live MCA verification.
- The CIN state-code and company-classification dictionaries are working mappings and may not be exhaustive or fully current.
- The LLPIN pattern implemented here is the project's current format assumption and should be checked against authoritative MCA guidance before being represented as exhaustive.
- The minimum incorporation year is a plausibility guard, not a claim about the earliest possible MCA incorporation.
- Industry code is checked for five digits only; no NIC-code mapping is performed.

## Local setup (Windows PowerShell)

```powershell
cd D:\filesure
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
```

Open `.env` and replace the placeholder with your data.gov.in API key:

```env
DATA_GOV_IN_API_KEY=your_actual_key
```

Do not commit `.env` to GitHub.

Run the application:

```powershell
uvicorn app.main:app --reload
```

Open `http://127.0.0.1:8000`. API documentation is at `http://127.0.0.1:8000/docs`.

## API example

`POST /api/validate`

```json
{
  "identifiers": [
    "L17110MH1973PLC019786",
    "AAA-1234",
    "INVALID123"
  ]
}
```

## Company lookup behaviour

The lookup uses the system `curl` executable through Python's `subprocess` module because that method was verified in the development environment. It reads `DATA_GOV_IN_API_KEY` from the environment. If lookup is unavailable or no record is returned, CIN format validation remains valid and the lookup status is reported separately.

For deployment, make sure the host has curl installed and configure `DATA_GOV_IN_API_KEY` as a Render environment variable. Never put the key in frontend JavaScript or source control.

## Tests

```powershell
pytest -q
```

The API tests mock the external lookup so the test suite does not depend on data.gov.in availability.

## Render deployment

Create one Python web service from the public GitHub repository.

- Build command: `pip install -r requirements.txt`
- Start command: `uvicorn app.main:app --host 0.0.0.0 --port $PORT`
- Health check path: `/health`
- Environment variable: `DATA_GOV_IN_API_KEY` = your API key

Verify that `curl` is available in the deployment environment. If it is not, install it in the build environment or replace the lookup transport with a Python HTTP client that works in that environment.

## Project structure

```text
filesure/
├── app/
│   ├── main.py
│   ├── models.py
│   ├── services.py
│   ├── company_lookup.py
│   ├── validators/
│   │   ├── cin_validator.py
│   │   └── llpin_validator.py
│   ├── data/
│   │   ├── states.py
│   │   └── company_types.py
│   ├── templates/
│   │   └── index.html
│   └── static/
│       ├── css/style.css
│       └── js/app.js
├── tests/
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```
