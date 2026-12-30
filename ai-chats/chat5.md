# Analyze CIN Checker Requirements (4)

> **Partial export** — history start is unverified for this page layout; earlier messages may be missing.

#### You said:

PS D:\filesure_complete_project> & 'C:\Users\ragha\AppData\Local\Programs\Python\Python311\python.exe' 'd:\filesure_complete_project\filesure\test_company_api.py'
Enter CIN: L17110MH1973PLC019786
No matching company record found.
PS D:\filesure_complete_project> & 'C:\Users\ragha\AppData\Local\Programs\Python\Python311\python.exe' 'd:\filesure_complete_project\filesure\test_company_api.py'
Enter CIN:

---

#### ChatGPT said:

Okay, this confirms the problem is **not in the frontend**. Even the standalone test script is failing to retrieve the company record.

One important detail: earlier, your direct `curl.exe` request successfully returned a matching record. So we need to compare that working request with the request inside the Python script.

### **Do this next**

1. Stop the second running script using `Ctrl + C`.
2. Open these two files:

- `filesure/test_company_api.py`
- `filesure/app/company_lookup.py`
3. Paste both files here.

**Don't paste your API key.** If either file contains it directly, replace it with `YOUR_API_KEY`.

I'll compare the requests and fix the lookup so FileSure displays the actual company information returned by data.gov.in, including company name, status, registration date, registered address and other available fields.

---

#### You said:

import json
import os
import shutil
import subprocess
from typing import Any

API_URL = (
    "https://api.data.gov.in/resource/"
    "4dbe5667-7b6b-41d7-82af-211562424d9a"
)

def _curl_config_value(value: str) -> str:
    """Escape a string for a quoted curl config-file value."""
    return value.replace("\\\\", "\\\\\\\\").replace('"', '\\\\"').replace("\\n", "")

def get_company_details(cin: str) -> dict[str, Any] | None:
    """
    Retrieve one company record from data.gov.in using curl.

    Returns a record when found, otherwise None. API/network failures are
    raised to the caller so the batch service can mark lookup unavailable.
    """
    api_key = os.getenv("DATA_GOV_IN_API_KEY")
    if not api_key:
        raise RuntimeError("DATA_GOV_IN_API_KEY is not configured.")

    curl_executable = shutil.which("curl.exe") or shutil.which("curl")
    if not curl_executable:
        raise RuntimeError("curl executable was not found on this system.")

    clean_cin = cin.strip().upper()
    config = "\\n".join([
        f'url = "{_curl_config_value(API_URL)}"',
        "get",
        "silent",
        "show-error",
        "fail-with-body",
        "max-time = 60",
        f'data-urlencode = "{_curl_config_value("api-key=" + api_key)}"',
        'data-urlencode = "format=json"',
        f'data-urlencode = "{_curl_config_value("filters[CIN]=" + clean_cin)}"',
        'data-urlencode = "limit=1"',
        "",
    ])

    completed = subprocess.run(
        [curl_executable, "--config", "-"],
        input=config,
        capture_output=True,
        text=True,
        timeout=65,
        check=False,
    )

    if completed.returncode != 0:
        # Do not include the config or request URL in the exception; they contain the key.
        raise RuntimeError(
            f"Company lookup request failed (curl exit code {completed.returncode})."
        )

    try:
        payload = json.loads(completed.stdout)
    except json.JSONDecodeError as exc:
        raise RuntimeError("Company lookup returned invalid JSON.") from exc

    records = payload.get("records") or []
    if not records:
        return None

    # Keep only the company fields useful to the FileSure result.
    record = records[0]
    allowed_fields = {
        "CIN",
        "CompanyName",
        "CompanyROCcode",
        "CompanyCategory",
        "CompanySubCategory",
        "CompanyClass",
        "AuthorizedCapital",
        "PaidupCapital",
        "CompanyRegistrationdate_date",
        "Registered_Office_Address",
        "Listingstatus",
        "CompanyStatus",
        "CompanyStateCode",
        "CompanyIndustrialClassification",
        "nic_code",
    }
    return {key: value for key, value in record.items() if key in allowed_fields}
from dotenv import load_dotenv
from app.company_lookup import get_company_details

load_dotenv()

cin = input("Enter CIN: ").strip().upper()
company = get_company_details(cin)

if company:
    print("\\nCompany details:")
    for key, value in company.items():
        print(f"{key}: {value}")
else:
    print("No matching company record found.")

---

#### ChatGPT said:

Found the bug. There are **two issues** in your `company_lookup.py`.

1. You're joining the curl configuration using `"\\n"` instead of actual newline characters (`"\n"`).
2. Your `_curl_config_value()` escaping is unnecessarily complicated and can produce incorrectly escaped values.

Let's fix the request first.

### **1. Replace **`app/company_lookup.py`** completely**

Python
import jsonimport osimport shutilimport subprocessfrom typing import Any
API_URL = (    "https://api.data.gov.in/resource/"    "4dbe5667-7b6b-41d7-82af-211562424d9a")

def get_company_details(cin: str) -> dict[str, Any] | None:    api_key = os.getenv("DATA_GOV_IN_API_KEY")
    if not api_key:        raise RuntimeError("DATA_GOV_IN_API_KEY is not configured.")
    curl = shutil.which("curl.exe") or shutil.which("curl")
    if not curl:        raise RuntimeError("curl executable not found.")
    clean_cin = cin.strip().upper()
    # Pass API parameters through stdin instead of exposing the key in arguments.    config = "\n".join([        f'url = "{API_URL}"',        "get",        "silent",        "show-error",        "max-time = 60",        f'data-urlencode = "api-key={api_key}"',        'data-urlencode = "format=json"',        f'data-urlencode = "filters[CIN]={clean_cin}"',### **2. Run the test again**

```
cd D:\filesure_complete_project\filesure

& 'C:\Users\ragha\AppData\Local\Programs\Python\Python311\python.exe' test_company_api.py
```

Enter:

```
L17110MH1973PLC019786
```

### **3. Expected result**

You should see company information such as:

- Company name
- CIN
- ROC code
- Company category and class
- Authorized and paid-up capital
- Registration date
- Registered office address
- Company status
- Listing status

**One important thing:** Your earlier successful `curl.exe` request proves the dataset is reachable. This change fixes the malformed configuration formatting in the Python request.

Run this and share the output. Then we'll verify the complete flow from API → FastAPI → frontend.

---

#### You said:

the zip file wont work i fixed by myself add complete and test bymself and push it to github

---

#### ChatGPT said:

Yes. Let's work with your **actual fixed version**, not the ZIP I generated earlier.

I found your GitHub repository:

*[svg artifact — not exported]*

**Raghavuchiha/filesure**

Public[Open FileSure repository](https://github.com/Raghavuchiha/filesure)The repository is currently empty, and I have permission to push to it.

### **One thing I need**

Please upload a ZIP of your **current working folder** (`D:\filesure_complete_project\filesure`).

Before zipping, exclude:

- `.env` (never upload your API key)
- `__pycache__`
- `.venv`
- `*.pyc`

Keep `.env.example`.

### **What I'll do with your actual code**

1. Review and complete the company API integration.
2. Check the frontend displays the fetched company information.
3. Run the automated tests and fix failures.
4. Check error handling, invalid inputs and missing API records.
5. Update the README with setup and deployment instructions.
6. Push the verified project to `Raghavuchiha/filesure` on `main`.

I'll report the actual test results rather than claim everything works without testing.

---

#### You said:

no its not empty check once againhttps://github.com/Raghavuchiha/filesure.git

---

#### ChatGPT said:

You're right. I checked the repository again, this time directly through GitHub's API. **Your repository is not empty.** Sorry for the incorrect information earlier.

Repository contents confirmedI can see these files on your `main` branch:

| Directory | Files |
| --- | --- |
| app/ | main.py, models.py, services.py, company_lookup.py |
| app/data/ | states.py, company_types.py |
| app/validators/ | cin_validator.py, llpin_validator.py |
| app/templates/ | index.html |
| app/static/ | style.css, app.js |
| tests/ | test_api.py, test_cin.py, test_llpin.py |
| Root | README.md, requirements.txt, .gitignore |

[View actual repository](https://github.com/Raghavuchiha/filesure/tree/main)### **One important distinction**

I can inspect the code committed to GitHub, but I cannot automatically see uncommitted changes on your computer.

Your current GitHub repository also doesn't show `test_company_api.py` or `.env.example` in its file tree.

**Next step:** Upload your latest working project ZIP, including your fixes but excluding `.env` and other secrets.

I'll use that version as the source of truth, compare it against GitHub, test it, and then update the existing repository without unnecessarily overwriting your work.

---

#### You said:

no i remove test_comanpy_api bcoz that was for testing purpose and i changed .env.eexample into .env

---

#### ChatGPT said:

Got it. Both changes make sense:

1. `test_company_api.py` — removing it is correct. It was only a temporary manual testing script, not part of the final application.
2. `.env.example`** → **`.env` — this needs correcting before the GitHub push. `.env` should remain local because it contains your API key. GitHub should contain an `.env.example` with placeholder values.

For example:

```
DATA_GOV_IN_API_KEY=your_api_key_here
```

Make sure `.env` is in `.gitignore`.

**One important thing:** Since your local project is now working, I don't want to overwrite your fixes with an older GitHub version.

Please upload your current project ZIP (excluding `.env`) or attach the updated source files. I'll use those as the source of truth, run the tests, review the complete application, and push the verified changes to your existing `Raghavuchiha/filesure` repository.

---

#### You said:

but why the code running somtley i checked and then only i push everything

---

#### ChatGPT said:

That's exactly the right approach. If you've already tested the application locally and confirmed that it works, there's no reason to replace your working code just to match my earlier suggestions.

And yes, **you can keep **`.env`** locally**. Just make sure:

- `.env` is included in `.gitignore`.
- Your actual API key is not committed to GitHub.
- You don't need `test_company_api.py` in the final repository.
- Your `requirements.txt` includes all dependencies needed to run the application.

Before pushing, I'd still recommend one final check:

```
python -m pytest -v
```

Then:

```
git status
git add .
git commit -m "Complete FileSure CIN and LLPIN validation"
git push origin main
```

**One thing to verify:** If `.env` was ever committed previously, adding it to `.gitignore` alone won't remove it from Git history. Check that separately.

I agree with your decision: test your working version first, then push it.

---

#### You said:

its completed now lets deploy it on vercel , or what we needed

---

#### ChatGPT said:

For **FileSure, I recommend Render rather than Vercel**.

Your application is built with FastAPI and serves both the API and frontend. Render is the simpler option for deploying it as one Python web service.

| Platform | Suitability |
| --- | --- |
| Render | Best fit: deploy the complete FastAPI application together |
| Vercel | Possible, but requires adapting the FastAPI deployment to Vercel's serverless model |

Our original deployment target was Render, so let's stick with that unless there's a specific reason you prefer Vercel.

I checked the Render connection and found one available workspace: **My Workspace**.

We'll deploy:

- **Repository:** `Raghavuchiha/filesure`
- **Runtime:** Python
- **Build command:** `pip install -r requirements.txt`
- **Start command:** `uvicorn app.main:app --host 0.0.0.0 --port $PORT`
- **Region:** Singapore
- **Environment variable:** `DATA_GOV_IN_API_KEY` (we'll configure the secret securely in Render).

**Should I use My Workspace to create the FileSure web service?**

---

#### You said:

what does this mean Should I use My Workspace to create the FileSure web service?

---

#### ChatGPT said:

It simply means Render needs to know **which account/workspace should own your deployed application**.

Think of a workspace as a folder or account area in Render where your projects and services are managed.

I found one available workspace called **My Workspace**.

If you say yes, we'll:

1. Connect your GitHub repository (`Raghavuchiha/filesure`) to Render.
2. Create a web service for FileSure.
3. Configure your API key securely.
4. Deploy the application and get a public URL.

**You can simply reply: Yes, use My Workspace.**

---

#### You said:

give me 4 cin no .

---

#### ChatGPT said:

Here are 4 CINs you can use to test FileSure:

```
L17110MH1973PLC019786
U17299MP2022PTC062296
U74140MH2010PTC204001
L24230MH1995PLC086689
```

Use them one per line. Note: I haven't verified all four against the live MCA dataset.

---

#### You said:

https://filesure-t50y.onrender.com

---

#### ChatGPT said:

Deployment URL receivedYour FileSure app is live at:

[https://filesure-t50y.onrender.com](https://filesure-t50y.onrender.com/)

I couldn't inspect the page through my browser tool, but the URL is ready for you to test.

**Run these checks before submitting:**

1. Open the link in an incognito window.
2. Test valid CINs and LLPINs.
3. Test invalid formats and multiple inputs.
4. Check whether company enrichment works (if the API key is configured).
5. Test on mobile.

One important thing: check that the Render service is fully deployed and not showing a startup error. Share a screenshot of the live page or any error, and I'll review it.