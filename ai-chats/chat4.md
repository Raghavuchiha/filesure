# Analyze CIN Checker Requirements (3)

> **Partial export** — history start is unverified for this page layout; earlier messages may be missing.

#### You said:

File "C:\Users\ragha\AppData\Local\Programs\Python\Python311\Lib\site-packages\httpcore\_exceptions.py", line 14, in map_exceptions
    raise to_exc(exc) from exc
httpcore.ReadTimeout: The read operation timed out

The above exception was the direct cause of the following exception:

Traceback (most recent call last):
  File "<string>", line 1, in <module>
  File "C:\Users\ragha\AppData\Local\Programs\Python\Python311\Lib\site-packages\httpx\_api.py", line 195, in get
    return request(
           ^^^^^^^^
  File "C:\Users\ragha\AppData\Local\Programs\Python\Python311\Lib\site-packages\httpx\_api.py", line 109, in request
    return client.request(
           ^^^^^^^^^^^^^^^
  File "C:\Users\ragha\AppData\Local\Programs\Python\Python311\Lib\site-packages\httpx\_client.py", line 825, in request
    return self.send(request, auth=auth, follow_redirects=follow_redirects)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "C:\Users\ragha\AppData\Local\Programs\Python\Python311\Lib\site-packages\httpx\_client.py", line 914, in send
    response = self._send_handling_auth(
               ^^^^^^^^^^^^^^^^^^^^^^^^^
  File "C:\Users\ragha\AppData\Local\Programs\Python\Python311\Lib\site-packages\httpx\_client.py", line 942, in _send_handling_auth
    response = self._send_handling_redirects(
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "C:\Users\ragha\AppData\Local\Programs\Python\Python311\Lib\site-packages\httpx\_client.py", line 979, in _send_handling_redirects
    response = self._send_single_request(request)
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "C:\Users\ragha\AppData\Local\Programs\Python\Python311\Lib\site-packages\httpx\_client.py", line 1014, in _send_single_request
    response = transport.handle_request(request)
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "C:\Users\ragha\AppData\Local\Programs\Python\Python311\Lib\site-packages\httpx\_transports\default.py", line 249, in handle_request
    with map_httpcore_exceptions():
  File "C:\Users\ragha\AppData\Local\Programs\Python\Python311\Lib\contextlib.py", line 158, in __exit__
    self.gen.throw(typ, value, traceback)
  File "C:\Users\ragha\AppData\Local\Programs\Python\Python311\Lib\site-packages\httpx\_transports\default.py", line 118, in map_httpcore_exceptions
    raise mapped_exc(message) from exc
httpx.ReadTimeout: The read operation timed out
PS D:\filesure>

---

#### ChatGPT said:

Good, this gives us a useful clue.

The error is `httpx.ReadTimeout`. It means Python established a request but **didn't receive a response within the timeout period**.

Since this happened even when testing the domain without your API key, authentication is unlikely to be the immediate problem.

However, the root URL timing out doesn't conclusively prove the API service is down.

### **Let's run two more tests**

**1. Check whether the API domain responds using curl:**

```
curl.exe -I --max-time 30 https://api.data.gov.in
```

**2. Try the same request from another network.**

If possible, enable your phone's mobile hotspot, connect your laptop, and run:

```
python test_company_api.py
```

### **What we're trying to establish**

| Result | Likely explanation |
| --- | --- |
| Works on hotspot, not Wi-Fi | Network/ISP issue |
| Times out on both | API service or endpoint availability issue |
| Responds with 401/403 | API key or access issue |
| Responds with JSON | We can proceed to inspect the dataset |

**My recommendation:** Don't spend too much time debugging this optional integration. Your core FileSure validator doesn't need it. Let's get the main application finished and deployed first, then revisit company-data enrichment if the API becomes accessible.

---

#### You said:

raise mapped_exc(message) from exc
httpx.ReadTimeout: The read operation timed out
PS D:\filesure> curl.exe -I --max-time 30 https://api.data.gov.in
HTTP/1.1 405 Method Not Allowed
Content-Type: application/octet-stream
Date: Wed, 30 Dec 2026 14:00:01 GMT
Content-Length: 4
Via: 1.1 ID-7716077341207407 uproxy-7, 1.1 ID-6630504ed153c463 uproxy-07
Connection: Keep-alive
Via: 1.1 ID-7716077341203407 uproxy-7

PS D:\filesure>

---

#### ChatGPT said:

That's actually a useful result! Your laptop **can reach **`api.data.gov.in`.

The response:

```
HTTP/1.1 405 Method Not Allowed
```

is not a connectivity failure. You used `curl -I`, which sends a `HEAD` request. The server is rejecting that HTTP method. It doesn't necessarily mean the API's GET endpoint is unavailable.

So we have two separate observations:

- Domain is reachable.
- Python GET requests are still timing out.

### **Next test: Send a GET request**

Run this exact command:

```
curl.exe -v --max-time 60 "https://api.data.gov.in/resource/4dbe5667-7b6b-41d7-82af-211562424d9a?format=json&limit=1"
```

This request deliberately doesn't include your API key.

**Send me the final 15–20 lines of its output.**

We'll check whether the resource endpoint responds, redirects, or times out.

One thing I want to avoid: changing your Python timeout repeatedly without identifying the actual problem. Let's diagnose the endpoint first.

---

#### You said:

PS D:\filesure> curl.exe -v --max-time 60 "https://api.data.gov.in/resource/4dbe5667-7b6b-41d7-82af-211562424d9a?format=json&limit=1"
*   Trying 164.100.61.198:443...
* Host api.data.gov.in:443 was resolved.
* IPv6: (none)
* IPv4: 164.100.61.198
* schannel: disabled automatic use of client certificate
* ALPN: curl offers http/1.1
* ALPN: server did not agree on a protocol. Uses default.
* Established connection to api.data.gov.in (164.100.61.198 port 443) from 10.50.233.176 port 56575 
* using HTTP/1.x
> GET /resource/4dbe5667-7b6b-41d7-82af-211562424d9a?format=json&limit=1 HTTP/1.1
> Host: api.data.gov.in
> User-Agent: curl/8.23.0
> Accept: */*
> 
* Request completely sent off
* schannel: remote party requests renegotiation
* schannel: renegotiating SSL/TLS connection
* schannel: SSL/TLS connection renegotiated
* schannel: remote party requests renegotiation
* schannel: renegotiating SSL/TLS connection
* schannel: SSL/TLS connection renegotiated
< HTTP/1.1 400 Bad Request
< Content-Type: application/json
< Date: Wed, 30 Dec 2026 14:00:53 GMT
< X-Generator: tyk.io
< Content-Length: 46
< Via: 1.1 ID-7716077341207407 uproxy-12, 1.1 ID-6630504ed153c463 uproxy-12
< Connection: Keep-alive
< Via: 1.1 ID-7716077341203407 uproxy-12
< 
{
    "error": "Authorization field missing"
}* Connection #0 to host api.data.gov.in:443 left intact
PS D:\filesure>

---

#### ChatGPT said:

Great! We've finally isolated the issue. The dataset endpoint **is reachable and responding**. Your `curl` request received an HTTP `400` response with:

```
{
    "error": "Authorization field missing"
}
```

This is important: the server is explicitly asking for an `Authorization` field. Our earlier Python test only passed the API key as a query parameter (`api-key`), so we may have been using the wrong authentication method for this endpoint.

Let's check the current API documentation before changing the code.

The official data.gov.in help page confirms that registered users can generate API keys and use them to access dataset API URLs. Open Government Data (OGD) Platform India

### **Next: Test with your API key using curl**

First, check whether the key is available in your current PowerShell session:

```
if ($env:DATA_GOV_IN_API_KEY) {
    Write-Host "API key is set"
} else {
    Write-Host "API key is NOT set"
}
```

If it is set, run this request:

```
curl.exe -sS -G --max-time 60 `
  --data-urlencode "api-key=$env:DATA_GOV_IN_API_KEY" `
  --data-urlencode "format=json" `
  --data-urlencode "limit=1" `
  "https://api.data.gov.in/resource/4dbe5667-7b6b-41d7-82af-211562424d9a"
```

This sends the key as a query parameter without printing it in the command output.

**Send me the response.** Don't use `-v` for this request because verbose output could expose the API key.

If this works, we'll update `test_company_api.py`. If it still says authorization is missing, we'll investigate the API's authentication requirements rather than guessing.

---

#### You said:

PS D:\filesure> curl.exe -v --max-time 60 "https://api.data.gov.in/resource/4dbe5667-7b6b-41d7-82af-211562424d9a?format=json&limit=1"
*   Trying 164.100.61.198:443...
* Host api.data.gov.in:443 was resolved.
* IPv6: (none)
* IPv4: 164.100.61.198
* schannel: disabled automatic use of client certificate
* ALPN: curl offers http/1.1
* ALPN: server did not agree on a protocol. Uses default.
* Established connection to api.data.gov.in (164.100.61.198 port 443) from 10.50.233.176 port 56575 
* using HTTP/1.x
> GET /resource/4dbe5667-7b6b-41d7-82af-211562424d9a?format=json&limit=1 HTTP/1.1
> Host: api.data.gov.in
> User-Agent: curl/8.23.0
> Accept: */*
> 
* Request completely sent off
* schannel: remote party requests renegotiation
* schannel: renegotiating SSL/TLS connection
* schannel: SSL/TLS connection renegotiated
* schannel: remote party requests renegotiation
* schannel: renegotiating SSL/TLS connection
* schannel: SSL/TLS connection renegotiated
< HTTP/1.1 400 Bad Request
< Content-Type: application/json
< Date: Wed, 30 Dec 2026 14:00:53 GMT
< X-Generator: tyk.io
< Content-Length: 46
< Via: 1.1 ID-7716077341207407 uproxy-12, 1.1 ID-6630504ed153c463 uproxy-12
< Connection: Keep-alive
< Via: 1.1 ID-7716077341203407 uproxy-12
< 
{
    "error": "Authorization field missing"
}* Connection #0 to host api.data.gov.in:443 left intact
PS D:\filesure> if ($env:DATA_GOV_IN_API_KEY) {
>>     Write-Host "API key is set"
>> } else {
>>     Write-Host "API key is NOT set"
>> }
API key is set
PS D:\filesure> curl.exe -sS -G --max-time 60 `
>>   --data-urlencode "api-key=$env:DATA_GOV_IN_API_KEY" `
>>   --data-urlencode "format=json" `
>>   --data-urlencode "limit=1" `
>>   "https://api.data.gov.in/resource/4dbe5667-7b6b-41d7-82af-211562424d9a"
{
    "created": 1495709716,
    "updated": 1791884852,
    "title": "Registrars of Companies (RoC)-wise Company Master Data",
    "desc": "Registrars of Companies (RoC)-wise Company Master Data",
    "source": "data.gov.in",
    "org_type": "Central",
    "org": [
        "Ministry of Corporate Affairs"
    ],
    "sector": [
        "Companies"
    ],
    "visualizable": "1",
    "index_name": "4dbe5667-7b6b-41d7-82af-211562424d9a",
    "catalog_uuid": "ec58dab7-d891-4abb-936e-d5d274a6ce9b",
    "status": "ok",
    "field": [
        {
            "name": "CIN",
            "id": "CIN",
            "type": "keyword"
        },
        {
            "name": "CompanyName",
            "id": "CompanyName",
            "type": "keyword"
        },
        {
            "name": "CompanyROCcode",
            "id": "CompanyROCcode",
            "type": "keyword"
        },
        {
            "name": "CompanyCategory",
            "id": "CompanyCategory",
            "type": "keyword"
        },
        {
            "name": "CompanySubCategory",
            "id": "CompanySubCategory",
            "type": "keyword"
        },
        {
            "name": "CompanyClass",
            "id": "CompanyClass",
            "type": "keyword"
        },
        {
            "name": "AuthorizedCapital",
            "id": "AuthorizedCapital",
            "type": "keyword"
        },
        {
            "name": "PaidupCapital",
            "id": "PaidupCapital",
            "type": "keyword"
        },
        {
            "name": "CompanyRegistrationdate_date",
            "id": "CompanyRegistrationdate_date",
            "type": "keyword"
        },
        {
            "name": "Registered_Office_Address",
            "id": "Registered_Office_Address",
            "type": "keyword"
        },
        {
            "name": "Listingstatus",
            "id": "Listingstatus",
            "type": "keyword"
        },
        {
            "name": "CompanyStatus",
            "id": "CompanyStatus",
            "type": "keyword"
        },
        {
            "name": "CompanyStateCode",
            "id": "CompanyStateCode",
            "type": "keyword"
        },
        {
            "name": "CompanyIndian\/Foreign Company",
            "id": "CompanyIndian\/Foreign Company",
            "type": "keyword"
        },
        {
            "name": "nic_code",
            "id": "nic_code",
            "type": "keyword"
        },
        {
            "name": "CompanyIndustrialClassification",
            "id": "CompanyIndustrialClassification",
            "type": "keyword"
        }
    ],
    "created_date": "2017-05-25T16:25:16Z",
    "updated_date": "2026-10-13T09:47:32Z",
    "active": "1",
    "external_ws_url": "",
    "external_ws": "0",
    "target_bucket": {
        "index": "mca_final",
        "type": "ec58dab7-d891-4abb-936e-d5d274a6ce9b"
    },
    "field_exposed": [
        {
            "name": "Company State Code",
            "id": "CompanyStateCode",
            "type": "keyword",
            "mandatory": true
        }
    ],
    "aggregation": [],
    "field_dependent": [],
    "message": "Resource lists",
    "version": "2.2.0",
    "total": 3738721,
    "count": 1,
    "limit": "1",
    "offset": "0",
    "records": [
        {
            "CIN": "U27900GJ2025PTC166696",
            "CompanyName": "EMSGLOB TECHNOLOGIES PRIVATE LIMITED",
            "CompanyROCcode": "ROC Ahmedabad",
            "CompanyCategory": "Company limited by shares",
            "CompanySubCategory": "Non-government company",
            "CompanyClass": "Private",
            "AuthorizedCapital": "500000.00",
            "PaidupCapital": "500000.00",
            "CompanyRegistrationdate_date": "2025-08-26",
            "Registered_Office_Address": "SHOP-G1  SHIVAM AVENUE,JUNA BAZAR  DHAVAT ROAD,Karjan,Vadodara,Gujarat,391240-India",
            "Listingstatus": "Unlisted",
            "CompanyStatus": "Active",
            "CompanyStateCode": "gujarat",
            "CompanyIndian\/Foreign Company": "91",
            "nic_code": "NA",
            "CompanyIndustrialClassification": "Manufacturing (Machinery and Equipments)"
        }
    ]
}
PS D:\filesure>

---

#### ChatGPT said:

Excellent! **Your API key works, and the dataset endpoint is responding.** We have successfully received a JSON response containing company records.

We now know:

- Dataset: Registrars of Companies (RoC)-wise Company Master Data.
- Total records reported: 3,738,721.
- Dataset metadata update date: 13 October 2026.
- Available fields include company name, CIN, status, category, class, capital, registration date, registered address and industry classification.

The earlier timeout is therefore not consistently reproducible. The successful request also confirms that `api-key` as a query parameter works.

### **Next: Test your actual CIN**

Let's check whether the API can find:

`L17110MH1973PLC019786`

Run this in PowerShell:

```
curl.exe -sS -G --max-time 60 `
  --data-urlencode "api-key=$env:DATA_GOV_IN_API_KEY" `
  --data-urlencode "format=json" `
  --data-urlencode "filters[CIN]=L17110MH1973PLC019786" `
  --data-urlencode "limit=5" `
  "https://api.data.gov.in/resource/4dbe5667-7b6b-41d7-82af-211562424d9a"
```

### **What happens next?**

If the API returns a matching record, we'll add company enrichment as an optional service in FileSure.

The architecture will remain simple:

1. **Validation:** Check CIN/LLPIN structure and decode CIN fields.
2. **Company lookup:** Fetch additional company information from data.gov.in.
3. **Results:** Show validation and lookup information separately.

One important distinction: a format-valid CIN with no matching dataset record must not be marked invalid.

Run the command and share the response. We're very close to getting this integration working.

---

#### You said:

yes we getting matching records

---

#### ChatGPT said:

Perfect! Now we have confirmed that **FileSure can retrieve actual company records using the data.gov.in API.**

Let's integrate it, but keep the architecture clean. We won't mix external API calls into the CIN validator.

### **Updated architecture**

```
User Input
    |
    v
FastAPI
    |
    v
Validation Service
    |
    +---- CIN Validator
    |
    +---- LLPIN Validator
    |
    v
Company Lookup Service (CIN only)
    |
    v
data.gov.in API
    |
    v
Combined Results
```

### **What we'll implement**

For CIN:

- Format validation and CIN decoding.
- Company name.
- Company status.
- Company category and class.
- Authorized and paid-up capital.
- Registration date.
- Registered address.
- Industry classification.

For LLPIN:

- Existing format validation only.

If the API fails or returns no record, the format-validation result will still be returned successfully.

### **First, one small change**

Let's create one new file:

```
app/
    services.py
    company_lookup.py
```

Run this in PowerShell from `D:\filesure`:

```
New-Item app\company_lookup.py -ItemType File
```

Then tell me when it's created. We'll implement and test this service independently before connecting it to `services.py`.

---

#### You said:

created

---

#### ChatGPT said:

Great. Now let's implement `app/company_lookup.py`.

This file will have one responsibility: **fetch company information from data.gov.in using a CIN.**

Open `app/company_lookup.py` and add:

Python
import osimport httpx
API_URL = (    "https://api.data.gov.in/resource/"    "4dbe5667-7b6b-41d7-82af-211562424d9a")

def get_company_details(cin: str) -> dict | None:    api_key = os.getenv("DATA_GOV_IN_API_KEY")
    if not api_key:        return None
    params = {        "api-key": api_key,        "format": "json",        "filters[CIN]": cin,        "limit": 1    }
    try:        response = httpx.get(            API_URL,            params=params,            timeout=httpx.Timeout(30.0, connect=10.0)        )        response.raise_for_status()
        data = response.json()        records = data.get("records", [])
        if not records:            return None### **Understand what this function does**

1. Reads your API key from the environment.
2. Builds the request with the CIN filter.
3. Sends a GET request to data.gov.in.
4. Checks the HTTP response.
5. Returns the first matching company record.
6. Returns `None` if no record is found or the external API fails.

**Important:** `None` does not mean the CIN is invalid. It means company information couldn't be retrieved.

### **Test it independently**

Create `test_company_api.py` with:

Python
from app.company_lookup import get_company_details
cin = input("Enter CIN: ").strip().upper()
company = get_company_details(cin)
if company:    print("\nCompany details:")    for key, value in company.items():        print(f"{key}: {value}")else:    print("No company details retrieved.")
Run:

```
python test_company_api.py
```

Enter the CIN you tested earlier.

**Tell me whether it returns the company details.** Then we'll connect it to the existing validation service without disturbing your working validation logic.

---

#### You said:

should i strore api key in .env ?

---

#### ChatGPT said:

Yes! **Store your API key in a **`.env`** file** during local development. It's much better than hardcoding it in Python.

### **1. Install python-dotenv**

```
pip install python-dotenv
```

Add this to `requirements.txt`:

```
python-dotenv
```

### **2. Create **`.env`** in your project root**

Your structure should look like:

```
D:\filesure
│
├── .env
├── .gitignore
├── requirements.txt
└── app/
```

Inside `.env`:

```
DATA_GOV_IN_API_KEY=your_actual_api_key
```

### **3. Update **`app/main.py`

At the top of the file, add:

Pythonfrom dotenv import load_dotenv
load_dotenv()This loads environment variables when your FastAPI application starts.

For your standalone `test_company_api.py`, add the same two lines at the top because it runs independently.

### **4. Protect your API key**

Add this to `.gitignore`:

```
.env
__pycache__/
.venv/
venv/
```

Important Never push `.env` to GitHub.

### **5. For Render deployment**

Don't upload `.env`. Instead, open your Render service:

**Environment → Add Environment Variable**

- Key: `DATA_GOV_IN_API_KEY`
- Value: your actual API key

Your existing `os.getenv("DATA_GOV_IN_API_KEY")` code will work in both environments.

Once you've done this, we'll test the lookup again.

---

#### You said:

let test now

---

#### ChatGPT said:

Let's test it independently before integrating it into FileSure.

### **Step 1: Update **`test_company_api.py`

Add `load_dotenv()` so the test script can read your `.env` file.

Python
from dotenv import load_dotenvfrom app.company_lookup import get_company_details
load_dotenv()
cin = input("Enter CIN: ").strip().upper()
company = get_company_details(cin)
if company:    print("\nCompany details:")    for key, value in company.items():        print(f"{key}: {value}")else:    print("No company details retrieved.")
### **Step 2: Run the test**

From `D:\filesure`:

```
python test_company_api.py
```

Enter:

```
L17110MH1973PLC019786
```

### **Step 3: Check the result**

We should see the company information, including its name, status, registration date and address.

**Send me the terminal output.** We'll verify it before connecting the lookup service to your main API.

---

#### You said:

PS D:\filesure> & 'C:\Users\ragha\AppData\Local\Programs\Python\Python311\python.exe' 'd:\filesure\test_company_api.py'
Enter CIN: L17110MH1973PLC019786
No company details retrieved.
PS D:\filesure>

---

#### ChatGPT said:

Okay, don't worry. The API worked through `curl`, so we need to find out why our Python function returns `None`.

I suspect one of two things:

1. The Python request is timing out again.
2. The function is catching an HTTP error and silently returning `None`.

Currently, our exception handling hides the actual error. Let's expose it temporarily.

### **Step 1: Modify **`app/company_lookup.py`

Replace the function with this debugging version:

Python
import osimport httpx
API_URL = (    "https://api.data.gov.in/resource/"    "4dbe5667-7b6b-41d7-82af-211562424d9a")

def get_company_details(cin: str) -> dict | None:    api_key = os.getenv("DATA_GOV_IN_API_KEY")
    if not api_key:        print("ERROR: API key not found.")        return None
    params = {        "api-key": api_key,        "format": "json",        "filters[CIN]": cin,        "limit": 1    }
    try:        response = httpx.get(            API_URL,            params=params,            timeout=60        )
        print("HTTP Status:", response.status_code)
        response.raise_for_status()
        data = response.json()### **Step 2: Run it again**

```
python test_company_api.py
```

Use the same CIN.

**Send me the complete output.** This time we'll see the actual failure instead of just `No company details retrieved.`

Don't change anything in `services.py` yet.

---

#### You said:

give me fulll code of this app/company_lookup.py

---

#### ChatGPT said:

Replace the entire contents of `app/company_lookup.py` with this code. This version includes debugging messages so we can identify exactly why the lookup is failing.

### `app/company_lookup.py`

Python
import osimport httpx
API_URL = (    "https://api.data.gov.in/resource/"    "4dbe5667-7b6b-41d7-82af-211562424d9a")

def get_company_details(cin: str) -> dict | None:    """    Fetch company details from the data.gov.in API.
    Returns:        dict: Company details if a matching record is found.        None: If no record is found or the API request fails.    """
    # Step 1: Get API key from environment    api_key = os.getenv("DATA_GOV_IN_API_KEY")
    if not api_key:        print("ERROR: DATA_GOV_IN_API_KEY is not configured.")        return None
    # Step 2: Prepare API request parameters    params = {        "api-key": api_key,        "format": "json",        "filters[CIN]": cin.strip().upper(),        "limit": 1    }
    try:        # Step 3: Send GET request### **Run the test**

```
python test_company_api.py
```

Use:

```
L17110MH1973PLC019786
```

This version distinguishes between timeout, HTTP errors, network errors and empty results. It never prints your API key.

**Send me the terminal output.** We'll fix the actual issue before integrating this into the main application.

---

#### You said:

PS D:\filesure> & 'C:\Users\ragha\AppData\Local\Programs\Python\Python311\python.exe' 'd:\filesure\test_company_api.py'
Enter CIN: U17299MP2022PTC062296
Looking up company: U17299MP2022PTC062296
ERROR: API request timed out.
No company details retrieved.
PS D:\filesure>

---

#### ChatGPT said:

Now we've identified the actual problem: **the Python request is timing out, not returning an empty company record.**

Your earlier `curl` request successfully retrieved a matching record, so the dataset and API key are working at least through curl.

Let's avoid changing the API endpoint or authentication parameters. First, we'll compare Python and curl under the same conditions.

I found a useful clue in the request logs: your Windows environment appears to be routing traffic through a proxy. `curl` and HTTPX may be handling that connection differently.

Let's test using Python's `requests` library. This will help determine whether the issue is specific to HTTPX.

### **Step 1: Install requests**

```
pip install requests
```

### **Step 2: Temporarily replace **`app/company_lookup.py`

Python
import osimport requests
API_URL = (    "https://api.data.gov.in/resource/"    "4dbe5667-7b6b-41d7-82af-211562424d9a")

def get_company_details(cin: str) -> dict | None:    api_key = os.getenv("DATA_GOV_IN_API_KEY")
    if not api_key:        print("ERROR: API key not configured.")        return None
    params = {        "api-key": api_key,        "format": "json",        "filters[CIN]": cin.strip().upper(),        "limit": 1    }
    try:        print(f"Looking up: {cin}")
        response = requests.get(            API_URL,            params=params,            timeout=(15, 60)        )
        print("HTTP Status:", response.status_code)        response.raise_for_status()
### **Step 3: Run your existing test**

```
python test_company_api.py
```

Use the same CIN that worked with curl.

**Why this test?**

- If `requests` works, we'll know HTTPX is likely the source of the problem.
- If both fail, we'll investigate the network/proxy behaviour further.
- If it works, we can decide which HTTP client to keep in FileSure.

We're testing one thing at a time rather than changing multiple parts of your application.

---

#### You said:

cant we use curl

---

#### ChatGPT said:

Yes! We absolutely can use `curl` instead of HTTPX.

Since curl already successfully retrieved company records on your machine, using it is a reasonable option. Python can execute curl through its `subprocess` module and parse the returned JSON.

However, there's one consideration: **curl must also be installed in the Render deployment environment.** Render's standard Python environment generally includes curl, but we'll verify that during deployment.

### **Replace **`app/company_lookup.py`** with this**

Python
import osimport jsonimport subprocess
API_URL = (    "https://api.data.gov.in/resource/"    "4dbe5667-7b6b-41d7-82af-211562424d9a")

def get_company_details(cin: str) -> dict | None:    api_key = os.getenv("DATA_GOV_IN_API_KEY")
    if not api_key:        print("ERROR: API key not configured.")        return None
    url = (        f"{API_URL}"        f"?api-key={api_key}"        f"&format=json"        f"&filters%5BCIN%5D={cin.strip().upper()}"        f"&limit=1"    )
    try:        print(f"Looking up company: {cin}")
        result = subprocess.run(            [                "curl",                "-sS",                "--max-time", "60",                url            ],### **One important improvement**

For production, I'd actually prefer Python's HTTP client once we resolve its timeout issue. But curl is perfectly reasonable for this diagnostic integration.

Also, this version builds a URL manually. Before production, we'll improve parameter encoding and avoid exposing the API key in process arguments.

Run:

```
python test_company_api.py
```

Let's see whether the Python-to-curl approach retrieves your company record.

---

#### You said:

yes its working using curl

---

#### ChatGPT said:

Excellent! We've confirmed that **FileSure can retrieve company records through curl invoked from Python.**

Let's keep this implementation temporarily. No need to spend more time debugging HTTPX right now.

### **Current progress**

Working Company lookup through data.gov.in

| Component | Status |
| --- | --- |
| CIN validation | Working |
| LLPIN validation | Working |
| CIN decoding | Working |
| API key via .env | Working |
| Company lookup via curl | Working |
| FastAPI integration | Pending |
| Frontend company details | Pending |

### **Next step: Integrate company lookup**

We'll modify `app/services.py` so that:

1. Every CIN goes through the existing CIN validator.
2. Only format-valid CINs are sent to the company lookup service.
3. Matching company information is attached to the result.
4. API failure never changes the CIN validation status.
5. LLPIN validation remains unchanged.

**One small design decision:** I'd like to add a separate `company_data` field to `ValidationResult` rather than mixing registry information into the existing decoded `details` field. This keeps format validation and company records clearly separated.

---

#### You said:

yes

---

#### ChatGPT said:

Perfect. We'll keep the two types of information separate:

- `details` → information decoded from the CIN format.
- `company_data` → information retrieved from the MCA dataset through data.gov.in.

Let's implement this step by step.

### **Step 1: Update **`app/models.py`

Find your existing `ValidationResult` model:

Pythonclass ValidationResult(BaseModel):    original_input: str    normalized_input: str    identifier_type: Literal["CIN", "LLPIN", "UNKNOWN"]    is_valid: bool    details: Optional[IdentifierDetails] = None    errors: list[str] = Field(default_factory=list)Add one field:

Pythoncompany_data: Optional[dict[str, str]] = NoneYour updated model should look like:

Python
class ValidationResult(BaseModel):    original_input: str    normalized_input: str    identifier_type: Literal["CIN", "LLPIN", "UNKNOWN"]    is_valid: bool    details: Optional[IdentifierDetails] = None    company_data: Optional[dict[str, str]] = None    errors: list[str] = Field(default_factory=list)
**Why a dictionary?**

The API returns multiple company fields, and keeping them in a separate dictionary means we don't need to create another Pydantic model for every external field right now.

For example, the response can contain:

```
{
  "details": {
    "listing_status": "Listed",
    "state": "Maharashtra",
    "incorporation_year": 1973
  },
  "company_data": {
    "CompanyName": "Example Company Limited",
    "CompanyStatus": "Active",
    "AuthorizedCapital": "500000.00"
  }
}
```

*The company values above are illustrative.*

Make this change and tell me when it's done. Then we'll update `services.py` to connect the lookup without disturbing your existing validators.

---

#### You said:

give me all the files i will just change or put in folder and complete the project

---

#### ChatGPT said:

I've prepared the **complete FileSure project** with 22 files, including the backend, validators, company lookup, frontend, tests, configuration and README.

*[svg artifact — not exported]*

**FileSure — Complete Project**

ZIP archive · 22 files

ReadyDownload FileSure project

### **How to use it**

1. Download and extract the ZIP.
2. Replace your existing `D:\filesure` project files with the extracted files.
3. Create your `.env` file:

```
DATA_GOV_IN_API_KEY=your_actual_api_key
```

4. Open PowerShell:

```
cd D:\filesure
pip install -r requirements.txt
uvicorn app.main:app --reload
```

5. Open `http://127.0.0.1:8000`.

### **Important before submission**

- The project uses curl for company lookup because we verified it works in your environment.
- Company lookup failures do not invalidate CINs.
- The state/company classification mappings and LLPIN format are working assumptions, not exhaustive official validation rules.
- Run `pytest -q` and test the application locally before deploying.
- Keep `.env` out of GitHub. Configure the API key separately in Render.

**My recommendation:** Don't submit immediately after replacing the files. First run the application, test a valid CIN, an invalid CIN, an LLPIN and a batch containing multiple identifiers.

---

#### You said:

run cmd

---

#### ChatGPT said:

Open PowerShell and run these commands one by one:

**1. Go to project folder**

```
cd D:\filesure
```

**2. Install dependencies**

```
pip install -r requirements.txt
```

**3. Run FileSure**

```
python -m uvicorn app.main:app --reload
```

**4. Open in browser**

- Website: [http://127.0.0.1:8000](http://127.0.0.1:8000/)
- API documentation: [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)
- Health check: [http://127.0.0.1:8000/health](http://127.0.0.1:8000/health)

If the server starts successfully, keep that PowerShell window open.

---

#### You said:

but its not showing info of compainies what we are fetching from api key

---

#### ChatGPT said:

I can see the issue in your screenshot. **CIN validation is working, but company-data enrichment is not.**

The result confirms:

- CIN format validation: successful.
- CIN decoding: successful.
- API enrichment: `No matching company record was returned by the dataset.`

So the frontend is displaying the API lookup status correctly; the problem is likely in the API request or how `company_lookup.py` reads the response.

### **Let's isolate the problem first**

Run your existing API test script directly:

```
cd D:\filesure
python test_company_api.py
```

Enter this CIN:

```
L17110MH1973PLC019786
```

**Tell me what happens:**

- If the test script returns company details, our integration in `services.py` or `company_lookup.py` is the issue.
- If it also returns no matching record, we need to investigate the API request.

Please also paste your current `app/company_lookup.py` here. Don't share your API key.

We'll fix the actual cause rather than changing the frontend or guessing.

---

## Files

[image.webp](./Analyze-CIN-Checker-Requirements-(3)-001-image.webp)
[filesure_complete_project.zip](./Analyze-CIN-Checker-Requirements-(3)-002-filesure_complete_project.zip)