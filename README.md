# 🔍 FileSure — CIN & LLPIN Validator

<p align="center">
  <strong>Validate. Decode. Verify.</strong><br>
  A lightweight bulk identifier validation tool built with FastAPI.
  <br><br>
  <a href="https://filesure-api.vercel.app/">🌐 Live Demo</a> ·
  <a href="https://filesure-api.vercel.app/docs">📚 API Docs</a> ·
  <a href="https://github.com/Raghavuchiha/filesure">💻 GitHub Repository</a>
</p>

---

## ⚡ What is FileSure?

**FileSure** is a web-based tool for validating Corporate Identification Numbers (CIN) and Limited Liability Partnership Identification Numbers (LLPIN).

Instead of checking identifiers one at a time, users can submit a batch, validate the identifier formats, and decode the information contained in valid CINs. FileSure also supports supplementary company-data lookup through the Government of India's [data.gov.in](https://data.gov.in/) platform.

The project is built with Python and FastAPI, with a lightweight browser-based interface.

## ✨ Features

| Feature | Description |
|---|---|
| 📦 Bulk validation | Process up to 500 identifiers in one request |
| 🏢 CIN validation | Check the structure and format of CINs |
| 🤝 LLPIN validation | Check the currently implemented LLPIN format |
| 🔍 CIN decoder | Extract the fields encoded in a CIN |
| 🌍 State identification | Decode the state code |
| 📅 Incorporation year | Extract the year component |
| 🏷️ Company classification | Decode the company classification |
| 🔎 Company-data lookup | Retrieve supplementary company records through data.gov.in |
| 🔄 Duplicate handling | Preserve duplicate identifiers in the submitted batch |
| ⚡ REST API | Use validation through a FastAPI endpoint |

## 🧭 How it works

1. **Input:** The user submits one or more CIN/LLPIN identifiers.
2. **Normalize:** Input is trimmed and converted to uppercase; blank lines are ignored.
3. **Validate:** The application checks each identifier against its implemented format rules.
4. **Decode:** Valid CINs are split into their component fields.
5. **Lookup:** Where configured, a format-valid CIN can be sent to the external company-data source.
6. **Return results:** Format validation and company lookup are reported separately.

### Understanding a CIN

A CIN contains 21 characters. For example:

`L17110MH1973PLC019786`

| Characters | Example | Meaning |
|---|---|---|
| 1 | L | Listing status |
| 2–6 | 17110 | Industry code |
| 7–8 | MH | State code |
| 9–12 | 1973 | Incorporation year |
| 13–15 | PLC | Company classification |
| 16–21 | 019786 | Registration number |

## 🏗️ Technology stack

| Technology | Role |
|---|---|
| Python 3.11 | Core language |
| FastAPI | Backend and REST API |
| HTML, CSS, JavaScript | Browser interface |
| data.gov.in API | Supplementary company-data lookup |
| Pytest | Automated tests |
| Uvicorn | Local ASGI server |

## 🌐 Live application

- **Web app:** [filesure-api.vercel.app](https://filesure-api.vercel.app/)
- **Interactive API documentation:** [filesure-api.vercel.app/docs](https://filesure-api.vercel.app/docs)

## 🔌 API reference

### Validate identifiers

`POST /api/validate`

Example request:

```json
{
  "identifiers": [
    "L17110MH1973PLC019786",
    "INVALID123"
  ]
}
```

The endpoint returns validation results for the submitted identifiers, including decoded CIN fields and supplementary lookup information when available.

### Health check

`GET /health`

Returns the application's health status.

### Interactive documentation

FastAPI's Swagger UI is available at `/docs`.

## 🚀 Run locally

### 1. Clone the repository

```bash
git clone https://github.com/Raghavuchiha/filesure.git
cd filesure
```

### 2. Create and activate a virtual environment

Windows PowerShell:

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure the environment

Copy the example environment file:

```powershell
Copy-Item .env.example .env
```

Add your data.gov.in API key to `.env` if you want to use the company-data lookup:

```env
DATA_GOV_IN_API_KEY=your_actual_api_key
```

Keep the real `.env` file and API key out of version control.

### 5. Start the application

```bash
uvicorn app.main:app --reload
```

Open [http://127.0.0.1:8000](http://127.0.0.1:8000). Local API documentation is available at [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs).

## 🧪 Run tests

```bash
pytest -q
```

External company-lookup requests are mocked in the automated tests, so the test suite does not depend on the availability of data.gov.in.

## ⚠️ Validation notes and limitations

- A format-valid CIN does not prove that a company is legally registered, active, or compliant.
- Company-data lookup is supplementary and depends on the external data.gov.in source; it is not live MCA verification.
- State-code and company-classification mappings may not cover every possible value.
- The LLPIN rule implemented in this project should not be treated as a complete official MCA specification.
- The incorporation-year check is a plausibility check.
- The industry component is checked for its five-digit structure; the application does not perform a full NIC-code mapping.

## 📁 Project structure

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
│       ├── css/
│       │   └── style.css
│       └── js/
│           └── app.js
├── tests/
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## 🎯 What this project demonstrates

- Building REST APIs with FastAPI.
- Structuring and validating user input.
- Separating validation logic from external data lookup.
- Integrating a government open-data API.
- Handling external API failures and lookup limitations.
- Connecting a browser interface to a Python backend.

## 👨‍💻 Author

**Raghav Mandloi**  
B.Tech, Computer Science & Engineering

- [GitHub — @Raghavuchiha](https://github.com/Raghavuchiha)
- [LinkedIn — Raghav Mandloi](https://www.linkedin.com/in/raghav-mandloi/)

---

<p align="center">
  <strong>Built with Python, FastAPI and curiosity. 🚀</strong><br>
  If you find FileSure useful or interesting, consider starring the repository.
</p>
