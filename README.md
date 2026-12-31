# 🔍 FileSure — CIN & LLPIN Validator

\<p align="center">   \<b>Validate. Decode. Verify.\</b>   \<br/>   A lightweight bulk identifier validation tool built with FastAPI.   \<br/>\<br/>   \<a href="[https://filesure-t50y.onrender.com](https://filesure-t50y.onrender.com)">🌐 Live Demo\</a> ·   \<a href="[https://github.com/Raghavuchiha/filesure](https://github.com/Raghavuchiha/filesure)">💻 Source Code\</a> ·   \<a href="[https://filesure-t50y.onrender.com/docs](https://filesure-t50y.onrender.com/docs)">📚 API Documentation\</a> \</p>

---

## ⚡ What is FileSure?

**FileSure** is a web-based validation tool designed to simplify the process of validating Corporate Identification Numbers (CIN) and Limited Liability Partnership Identification Numbers (LLPIN).

Instead of manually checking identifiers one by one, FileSure allows users to submit multiple identifiers simultaneously, validates their structure, and decodes important information embedded within valid CINs.

It also supports supplementary company-data lookup through the Government of India's [data.gov.in](https://data.gov.in/) platform.

Built with Python and FastAPI, FileSure focuses on simplicity, structured validation, and practical API integration.

## ✨ Features

| Feature                    | Description                                               |
| -------------------------- | --------------------------------------------------------- |
| 📦 Bulk Validation         | Validate up to 500 identifiers in one request             |
| 🏢 CIN Validation          | Check CIN structure and format                            |
| 🤝 LLPIN Validation        | Validate the currently implemented LLPIN format           |
| 🔓 CIN Decoder             | Extract meaningful information from CIN                   |
| 🌍 State Identification    | Identify the registered state from the CIN                |
| 📅 Incorporation Year      | Extract the company's incorporation year                  |
| 🏷️ Company Classification | Identify company classification                           |
| 🔎 Company Lookup          | Fetch supplementary company records using data.gov.in     |
| 🔄 Duplicate Handling      | Preserve duplicate identifiers in results                 |
| ⚡ REST API                 | Access validation functionality through FastAPI endpoints |

## 🧠 How Does It Work?

FileSure follows a straightforward validation and enrichment pipeline.

1. **Input:** Users submit CIN or LLPIN identifiers through the web interface.
2. **Normalization:** Whitespace is removed and identifiers are converted to uppercase.
3. **Validation:** The application checks identifier structure and format.
4. **Decoding:** Valid CINs are broken down into their individual components.
5. **Company Lookup:** Format-valid CINs can be submitted to the external company-data API.
6. **Results:** Validation and company lookup results are returned separately.

### CIN Structure

A Corporate Identification Number consists of 21 characters.

Example:

`L17110MH1973PLC019786`

| Component | Value  | Meaning                |
| --------- | ------ | ---------------------- |
| 1         | L      | Listing Status         |
| 2–6       | 17110  | Industry Code          |
| 7–8       | MH     | State Code             |
| 9–12      | 1973   | Incorporation Year     |
| 13–15     | PLC    | Company Classification |
| 16–21     | 019786 | Registration Number    |

## 🏗️ Technology Stack

| Technology      | Purpose                           |
| --------------- | --------------------------------- |
| Python 3.11     | Core programming language         |
| FastAPI         | Backend framework and REST API    |
| HTML            | Frontend structure                |
| CSS             | User interface styling            |
| JavaScript      | Frontend interactions             |
| data.gov.in API | Supplementary company information |
| Pytest          | Automated testing                 |
| Uvicorn         | ASGI application server           |

## 🖥️ Application Preview

\<!-- Add your actual application screenshot here -->

\<p align="center">
&#x20; \<img src="screenshots/filesure-dashboard.png" alt="FileSure Dashboard" width="90%">
\</p>

## 🔌 API Reference

### Validate Identifiers

`POST /api/validate`

**Request Body:**

```json
{
  "identifiers": [
    "L17110MH1973PLC019786",
    "AAA-1234",
    "INVALID123"
  ]
}
```

The API processes the submitted identifiers and returns structured validation results, including decoded CIN fields and supplementary lookup information where available.

### Health Check

`GET /health`

Checks whether the application is running.

### Interactive API Documentation

FastAPI automatically provides interactive API documentation:

`/docs`

## 🚀 Getting Started

Want to run FileSure locally? Follow these steps.

### 1. Clone the repository

```bash
git clone https://github.com/Raghavuchiha/filesure.git
cd filesure
```

### 2. Create a virtual environment

```powershell
py -3.11 -m venv .venv
```

### 3. Activate the environment

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure environment variables

```powershell
Copy-Item .env.example .env
```

Add your data.gov.in API key inside `.env`:

```env
DATA_GOV_IN_API_KEY=your_actual_api_key
```

**Important:** Never upload your `.env` file or API key to GitHub.

### 6. Run the application

```bash
uvicorn app.main:app --reload
```

Open the application:

`http://127.0.0.1:8000`

API documentation:

`http://127.0.0.1:8000/docs`

## 🧪 Testing

FileSure includes automated API tests.

Run the test suite:

```bash
pytest -q
```

External company lookup requests are mocked during testing, so tests do not depend on the availability of data.gov.in.

## 🔐 Security & Validation Notes

A few things worth understanding:

- A format-valid CIN does not guarantee that a company is currently registered or active.
- Company lookup is supplementary information from data.gov.in, not live MCA verification.
- State-code and company-classification mappings are working dictionaries and may not be exhaustive.
- The implemented LLPIN validation pattern should not be treated as an exhaustive official MCA specification.
- The incorporation-year check is a plausibility check.
- Industry codes are checked for five-digit structure; no NIC-code mapping is performed.

## 📁 Project Structure

```text
filesure/
│
├── app/
│   ├── main.py
│   ├── models.py
│   ├── services.py
│   ├── company_lookup.py
│   │
│   ├── validators/
│   │   ├── cin_validator.py
│   │   └── llpin_validator.py
│   │
│   ├── data/
│   │   ├── states.py
│   │   └── company_types.py
│   │
│   ├── templates/
│   │   └── index.html
│   │
│   └── static/
│       ├── css/
│       │   └── style.css
│       └── js/
│           └── app.js
│
├── tests/
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## 🎯 Project Goals

FileSure was built to explore practical backend development concepts:

- Designing RESTful APIs with FastAPI.
- Implementing structured input validation.
- Working with external government datasets.
- Handling API failures and lookup limitations.
- Separating validation logic from data enrichment.
- Building a simple frontend integrated with a Python backend.

## 👨‍💻 Author

**Raghav Mandloi**

B.Tech Computer Science & Engineering

- GitHub: [@Raghavuchiha](https://github.com/Raghavuchiha)
- LinkedIn: [Raghav Mandloi](https://www.linkedin.com/in/raghav-mandloi/)

---

\<p align="center">
&#x20; \<b>Built with Python, FastAPI and curiosity. 🚀\</b>
&#x20; \<br/>
&#x20; ⭐ If you find FileSure interesting, consider giving the repository a star!
\</p>
