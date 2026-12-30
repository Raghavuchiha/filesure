# Analyze CIN Checker Requirements

> **Partial export** — history start is unverified for this page layout; earlier messages may be missing.

#### You said:

hy we need to biild a project for interview demo assigned by a company . act as a a software archtiect first and a anlayze the project like what is in it , in points , describe what basic work it should do - CIN checkerThank you for applying to FileSure. This is your take-home project: one task, about 3 hours.FileSure (filesure.in) holds the official records of every Indian company and LLP: master data, directors, financials, filings and the original MCA documents. A small team builds it with the best AI tools available.Use AI. We expect it. Claude, ChatGPT, Cursor, Copilot, anything you like. We are not testing whether you can work without AI. We are testing how well you work with it: how you prompt it, how you check it, and what you make with it.There is one task. It takes about 3 hours. Send everything from the Send your work tab by Friday, 1 January at 11:59 pm India time.The task: build a CIN checkerEvery Indian company has a 21-character Corporate Identity Number (CIN), for example L17110MH1973PLC019786. Every LLP has an LLPIN, for example AAA-1234. Build a web page where someone pastes a list of CINs and LLPINs, one per line, and gets back what each one means:Valid or not (and if not, exactly what is wrong)Company or LLPListed or unlistedStateYear of incorporationCompany type (public, private, one-person company, government company, …)Research the CIN format yourself. Then put the page online on any free host (GitHub Pages, Vercel, Netlify, …).
How we assess the project. AI steering 35 points, system architecture 20, functionality 20, presentation 15 and design 10. We use automated checks and AI to assess submissions and rank qualified projects for interview slots. Design it as if it were going live on filesure.in tomorrow, for CAs, lawyers and business owners. We will judge:How clear and pleasant it is to use, the first time, with no instructionsLayout, typography, spacing and colourHow it looks and works on a phone as well as on a laptopWhat it shows when the input is empty, wrong, or very longWhat to sendLive link to the page. It must open for anyone, without signing in.Code repository. A public GitHub link, with all your code pushed.Your full AI chats. Every conversation you had with AI for this task, unedited. We read them to see how you prompt. For Claude.ai or ChatGPT, share links to the chats, and also save each chat as a Markdown file (.md) in a folder named ai-chats in your repository. Use a chat-export browser extension: it saves the whole chat as Markdown in one click. We need Markdown, not PDF or screenshots. Open the file and check it shows your own messages in full. Don’t ask the AI to write out the chat for you: that is a rewrite, not the chat. We can’t always open share links, and a chat we can’t read counts as not sent. For Claude Code, Cursor or another editor, export the chat history into that same folder.A video where you show us your project, as you would in a live interview. About 5 minutes, 10 at most. How to make it is just below.Without the AI chats and the video, the project is not reviewed.The video: show us your project, as you would in a live interviewImagine we are sitting across from you and we say, “Show us what you built.” Share your screen, turn your camera on, and talk us through it. About 5 minutes is enough, 10 at most.
We’d like to hear the story of your project:What you built. Open the page and use it, the way a customer would.How the parts connect. Trace one example from input to result. What could go wrong and how would you check it? You can use AI throughout. You don’t need to write or explain individual lines of code.The decisions you made. What did you choose, and why? What did you decide against?How you steered the AI. What did you ask for, and where did you have to change its direction?What the AI got wrong. Show us a real example.How you fixed it. How did you notice, and what did you do?Talk to us, don’t read to us. In an interview you wouldn’t read your answers from a page, so please don’t do it here, and don’t ask AI to write a script. A few points on paper are fine. So are pauses, small mistakes and simple English. You built this, so nobody can explain it better than you.If you read from a script, we can’t take your project forward, because we can’t tell what you understand.The next round: live, with your AI toolsIf we shortlist you, we meet for 30 minutes on a video call. You share your screen, and we ask you to change something in your own page, live, using whatever AI tools you like, while you talk us through it.What we look atDoes it work? We’ll paste in tricky numbers.Is it well designed? Would a first-time visitor understand it and enjoy it?How do you prompt? Clear asks, good context, steering the AI when it goes wrong, not just accepting its first answer.Do you understand what you built? Can you explain it simply?

---

#### ChatGPT said:

# **FileSure – CIN Checker | Software Architecture Analysis**

First, let's understand this assignment as a **software architect**, not immediately start writing code.

My recommendation is to build this as a small, production-style validation tool rather than just a form that checks whether someone entered 21 characters.

The company is evaluating five things:

1. Can you understand a business requirement?
2. Can you convert it into a sensible software architecture?
3. Can you build something that actually works?
4. Can you use AI effectively and identify its mistakes?
5. Can you explain and defend your technical decisions?

Since this is a three-hour take-home assignment, we need to balance functionality, architecture and presentation. We should avoid unnecessary complexity.

## **1. What exactly are we building?**

**Project name:** CIN Checker

**Purpose:** A web-based Indian company identification number validator.

Imagine a CA, lawyer or business owner has 50 company identification numbers in an Excel sheet. They want to check which numbers are valid and understand the information encoded in each number.

Instead of checking each number manually, they paste all 50 numbers into our application.

Our application should:

- Read each number separately.
- Identify whether it is a CIN or LLPIN.
- Validate its format.
- Identify errors in invalid numbers.
- Extract information from valid numbers.
- Display the results in an understandable format.

**Basic customer journey**

*[svg artifact — not exported]*

**1. User pastes identification numbers**

One CIN or LLPIN per line.

```
L17110MH1973PLC019786
U74999MH2020PTC123456
AAA-1234
INVALID123
```

*[svg artifact — not exported]*

*[svg artifact — not exported]*

**2. Validation engine**

Detects identifier type, checks format and extracts encoded fields.

*[svg artifact — not exported]*

*[svg artifact — not exported]*

**3. Results dashboard**

Displays validity, entity type, state, incorporation year and company classification.

## **2. Functional requirements – what the application must do**

I would divide the project into six core modules.

### **Module 1: Input management**

The user should be able to:

- Paste multiple CINs and LLPINs.
- Enter one identifier per line.
- Submit all entries together.
- Clear the input.
- Load sample data to understand the application.
- Handle blank lines without generating unnecessary errors.

**Important:** We should support bulk input, not just one number at a time. Bulk validation is the central requirement.

### **Module 2: Identifier detection**

The system must identify the type of identifier automatically.

| Identifier | Expected format | Type |
| --- | --- | --- |
| L17110MH1973PLC019786 | 21 characters | CIN |
| AAA-1234 | 3 letters, hyphen, 4 digits | LLPIN |

The system should not confuse CIN and LLPIN.

### **Module 3: Validation engine**

This is the most important technical component.

For CIN, we need to validate its individual sections:

- First character: Listing status.
- Next five characters: Industry/activity code.
- Next two characters: State code.
- Next four characters: Incorporation year.
- Next three characters: Company classification.
- Last six characters: Registration number.

For LLPIN, we need a separate format-validation rule.

Invalid inputs should receive meaningful error messages, such as:

- Incorrect length.
- Invalid first character.
- Unknown state code.
- Invalid incorporation year.
- Incorrect company classification.
- Invalid character in numeric section.
- Incorrect LLPIN structure.

### **Module 4: Information extraction**

For valid CINs, the application should decode the information.

| Field | Example output |
| --- | --- |
| CIN | L17110MH1973PLC019786 |
| Entity type | Company |
| Listing status | Listed |
| State | Maharashtra |
| Incorporation year | 1973 |
| Company type | Public Limited Company |
| Industry code | 17110 |
| Registration number | 019786 |

For LLPIN, we should identify the entity as an LLP and return its available encoded information without pretending that it contains the same fields as a CIN.

### **Module 5: Results presentation**

We need to display:

- Total identifiers submitted.
- Number of valid identifiers.
- Number of invalid identifiers.
- Company count.
- LLP count.
- Individual validation results.

Each identifier should have its own result row.

### **Module 6: Error handling and usability**

The application should handle:

- Empty input.
- Only blank lines.
- Invalid identifiers.
- Duplicate identifiers.
- Very large input lists.
- Extra spaces around identifiers.
- Lowercase characters.
- Mixed CIN and LLPIN entries.

The application must never crash because someone pasted incorrect data.

## **3. Research: Understanding the actual CIN and LLPIN formats**

Before coding, we need to understand the format accurately. Otherwise, the application might look good but fail automated tests.

### **A. CIN structure**

A CIN consists of exactly 21 characters.

**Example CIN**

# **L17110MH1973PLC019786**

## **L**

1Listing## **17110**

2–6Industry## **MH**

7–8State## **1973**

9–12Year## **PLC**

13–15Type## **019786**

16–21ROC numberCharacter positions are 1-based.

| Position | Field | Meaning |
| --- | --- | --- |
| 1 | L / U | Listed / Unlisted |
| 2–6 | 5 digits | Industry code |
| 7–8 | 2 letters | State code |
| 9–12 | 4 digits | Incorporation year |
| 13–15 | 3 letters | Company type |
| 16–21 | 6 digits | ROC registration number |

Source: [MCA data dictionary](https://www.mcacdm.nic.in/docs/metadata.pdf#page=1) and [ICSI CIN structure reference](https://www.icsi.edu/media/webmodules/GuidelineAnswers/PP_MODULE_1_JUNE17.pdf#page=20).

### **B. Listing status**

| Character | Meaning |
| --- | --- |
| L | Listed |
| U | Unlisted |

### **C. State codes**

We need a predefined mapping of valid state and Union Territory codes.

Examples:

| Code | State |
| --- | --- |
| MH | Maharashtra |
| MP | Madhya Pradesh |
| DL | Delhi |
| KA | Karnataka |
| GJ | Gujarat |
| TN | Tamil Nadu |
| UP | Uttar Pradesh |
| RJ | Rajasthan |

We should maintain this mapping centrally so that adding or correcting a code doesn't require changing the validation engine.

### **D. Company classification**

The three-letter section identifies the company's classification.

Some known examples:

| Code | Meaning |
| --- | --- |
| PLC | Public Limited Company |
| PTC | Private Limited Company |
| GOI | Union Government Company |
| SGC | State Government Company |
| FLC | Foreign Public Limited Company |
| FTC | Foreign Private Limited Company |
| NPL | Section 25 / historical non-profit classification |

These are examples, not an exhaustive list. We should maintain an extensible mapping and report an unknown classification rather than inventing a company type.

Reference: [Government CIN classification reference](https://des.delhi.gov.in/sites/default/files/DES/generic_multiple_files/asi_instruction_manual_1.pdf#page=24).

### **E. LLPIN structure**

LLPIN is different from CIN.

**Example LLPIN**

# **AAA-1234**

# **AAA**

3 letters# **1234**

4 digitsStandard displayed format: 3 alphabetic characters, a hyphen and 4 digits.

Important architectural distinction:

**An LLPIN does not encode the same information as a CIN.**

It does not independently reveal:

- Listing status.
- State.
- Incorporation year.
- Company classification.

We can validate its structure and identify it as an LLP, but we cannot extract information that isn't encoded in the identifier.

The [official MCA Find LLPIN service](https://mca.gov.in/content/mca/global/en/mca/fo-llp-services/find-llpin.html) provides a way to look up LLP identifiers.

## **4. Important distinction: Format validation vs actual verification**

This is one of the most important decisions in our architecture.

Suppose someone enters:

`L17110MH1973PLC019786`

Our application can check whether:

- It has 21 characters.
- Its sections have the expected character types.
- Its listing character is valid.
- Its state code is recognized.
- Its year is plausible.
- Its company classification is recognized.

But can we guarantee that this company actually exists in MCA records?

**No. Not through format validation alone.**

There are two different operations:

| Operation | What it establishes |
| --- | --- |
| Structural validation | Identifier follows the expected format and known code rules |
| Registry verification | Identifier corresponds to an actual MCA record |

For this three-hour assignment, I recommend structural validation as the primary scope.

We should clearly label the result as `Format Valid`, not claim `MCA Verified`.

This distinction will demonstrate that you understand the difference between parsing an identifier and verifying official records.

## **5. Proposed software architecture**

I recommend a simple three-layer architecture.

*[svg artifact — not exported]*

**Presentation Layer**

React web interface

Input · Validation button · Dashboard · Result table

*[svg artifact — not exported]*

Structured input and validation results

*[svg artifact — not exported]*

**Business Logic Layer**

Validation engine

**CIN Parser**

**LLPIN Parser**

**Code Dictionaries**

**Error Handler**

*[svg artifact — not exported]*

*[svg artifact — not exported]*

**Reference Data Layer**

Static, centrally maintained dictionaries

State codes · Company types · Listing codes · Validation rules

### **Recommended technology stack**

| Component | Technology | Reason |
| --- | --- | --- |
| Frontend | React + TypeScript | Reusable components and type safety |
| Styling | Tailwind CSS | Fast, consistent design |
| Icons | Lucide | Clean professional interface |
| Validation | TypeScript modules | No unnecessary backend |
| Data | Static TypeScript dictionaries | Easy to maintain |
| Hosting | Vercel | Free deployment and GitHub integration |
| Version control | GitHub | Public repository |

**Why no backend?**

The assignment does not require login, database storage, company records, or external API calls.

All the required parsing can happen in the browser. This makes the system faster to build, easier to deploy and cheaper to maintain.

We can introduce a backend later if we need MCA registry verification, saved validation history or large-scale company data.

## **6. Proposed application structure**

I would keep the codebase modular, even though this is a small project.

```
cin-checker/
│
├── public/
│
├── src/
│   ├── components/
│   │   ├── Header.tsx
│   │   ├── InputPanel.tsx
│   │   ├── SummaryCards.tsx
│   │   ├── ResultsTable.tsx
│   │   ├── ResultDetails.tsx
│   │   └── EmptyState.tsx
│   │
│   ├── validators/
│   │   ├── cinValidator.ts
│   │   ├── llpinValidator.ts
│   │   └── identifierDetector.ts
│   │
│   ├── data/
│   │   ├── states.ts
│   │   └── companyTypes.ts
│   │
│   ├── utils/
│   │   ├── parser.ts
│   │   └── errorMessages.ts
│   │
│   ├── types/
│   │   └── index.ts
│   │
│   ├── App.tsx
│   └── main.tsx
│
├── ai-chats/
│
├── README.md
├── package.json
└── .gitignore
```

One important design decision: the validation engine should not be written directly inside React components.

This means we can test CIN and LLPIN validation independently without opening the website.

## **7. How the validation engine should work**

Let's take an example:

`L17110MH1973PLC019786`

The processing pipeline should be:

1. **Normalize input**

Remove surrounding whitespace and convert alphabetic characters to uppercase.
2. **Detect identifier type**

Determine whether the input matches the CIN or LLPIN structure.
3. **Validate structure**

Check the length, character positions and expected patterns.
4. **Validate code dictionaries**

Check whether the state and company classification codes are recognized.
5. **Extract information**

Extract listing status, industry code, state, incorporation year, company type and registration number.
6. **Return a structured result**

Return the original input, normalized input, validity, errors and decoded fields.

For example, the output internally could look like:

```
{
  "input": "L17110MH1973PLC019786",
  "type": "CIN",
  "valid": true,
  "errors": [],
  "details": {
    "listingStatus": "Listed",
    "industryCode": "17110",
    "state": "Maharashtra",
    "incorporationYear": 1973,
    "companyType": "Public Limited Company",
    "registrationNumber": "019786"
  }
}
```

For an invalid CIN, the same structure should return `valid: false` and specific errors.

For an LLPIN, fields that cannot be decoded should be `null` or explicitly marked unavailable, rather than fabricated.

## **8. What should the actual website look like?**

I would build a clean financial/legal-tech dashboard.

The target audience is CAs, lawyers and business owners. So the interface should feel trustworthy, professional and simple.

*[svg artifact — not exported]*

## **FileSure**

CORPORATE INTELLIGENCECIN CHECKER# **Company identifier checker**

Decode and validate Indian company and LLP identification numbers.

**Enter your identifiers**

ONE IDENTIFIER PER LINE

```
L17110MH1973PLC019786
U74999MH2020PTC123456
AAA-1234
```

3 identifiers detectedCIN + LLPIN supported

**Validate identifiers →**

**Validation overview**

# **3**

Total# **2**

Valid format# **1**

Invalid**Results**

**L17110MH1973PLC019786**

Valid formatCompany · Listed · Maharashtra

1973 · Public Limited Company

**AAA-1234**

Valid formatLimited Liability Partnership

Additional details require registry lookup.**INVALID123**

InvalidDoes not match a supported CIN or LLPIN format.

This is a conceptual interface direction, not a live application or verified result dataset.### **Features I would include in the UI**

| Feature | Priority |
| --- | --- |
| Multi-line input | Essential |
| Validate button | Essential |
| Valid/invalid status | Essential |
| Detailed error messages | Essential |
| Decoded CIN information | Essential |
| Summary cards | High |
| Copy individual results | High |
| Download CSV | High |
| Sample data button | High |
| Search/filter results | Medium |
| Mobile responsive layout | Essential |

I particularly recommend CSV export because CAs and business users often work with spreadsheets.

## **9. Edge cases and testing strategy**

This is where we can differentiate our submission.

We should not only test normal examples.

| Test input | Expected behaviour |
| --- | --- |
| L17110MH1973PLC019786 | Structurally valid CIN |
| U74999MH2020PTC123456 | Structurally valid CIN |
| AAA-1234 | Structurally valid LLPIN |
| L17110XX1973PLC019786 | Invalid/unknown state |
| X17110MH1973PLC019786 | Invalid listing code |
| L17110MH1973ABC019786 | Unknown company classification |
| L17110MH197PLC019786 | Incorrect length |
| 123456789 | Unsupported identifier |
| Empty string | Skip blank line |
| l17110mh1973plc019786 | Normalize and validate |
| LABCDEMH1973PLC019786 | Invalid industry code format |
| AAA-ABCD | Invalid LLPIN numeric section |

We also need to consider:

- Future incorporation years.
- Unknown but potentially legitimate company classifications.
- Duplicate identifiers.
- Very long pasted input.
- Mixed valid and invalid records.

**One subtle point:** A five-digit industry code can be structurally correct without being a recognized NIC code. Ideally, we should distinguish between a malformed code and an unknown code. Similarly, a recognized state or company type does not establish that a particular company exists.

## **10. Three-hour development plan**

We have a limited time, so I would allocate it carefully.

**Total development budget**

# **180 min**

Requirement research and architecture

20 min

Project setup and validation engine

45 min

Frontend and results dashboard

50 min

Testing and edge cases

25 min

Responsive design and polish

15 min

Deployment and documentation

15 min

Final verification

10 min

## **11. What will make our project stand out?**

Let's map our work against FileSure's assessment criteria.

| Assessment | Weight | Our strategy |
| --- | --- | --- |
| AI steering | 35 | Structured prompts, review, correction and documented AI mistakes |
| Architecture | 20 | Modular validation engine, clear separation of concerns |
| Functionality | 20 | Accurate parsing, bulk processing and edge-case handling |
| Presentation | 15 | Clear result hierarchy, useful information and good demo |
| Design | 10 | Professional legal-tech appearance and responsive layout |

### **Three things I particularly want us to get right**

**1. Don't confuse validation with verification.**

A format-valid CIN is not necessarily an existing or active company. This distinction must be reflected in the UI and documentation.

**2. Don't over-engineer.**

No authentication, no database, no complex backend, no unnecessary APIs. We have three hours and the requirements can be met entirely on the frontend.

**3. Make the error messages intelligent.**

Instead of saying simply "Invalid CIN", show exactly which part failed and why.

For example:

- Expected 21 characters, received 20.
- Unknown state code: XX.
- Invalid listing indicator: X.

That is much more useful to the actual customer.

# **12. Before we start coding: Architecture decisions**

I want us to agree on the following decisions before we start asking AI to generate code.

**Project configuration**

**1. Frontend framework**

React + TypeScript (recommended)React + JavaScript**2. Design direction**

Professional legal-tech (recommended)Minimal modern SaaSTraditional corporate dashboard**3. Additional functionality**

CSV export of validation results**4. Backend architecture**

Frontend only (recommended)React + FastAPI**5. Testing**

Unit tests + manual edge-case testingManual testing only**My architectural recommendation:** React + TypeScript, frontend-only, Tailwind CSS, modular validators, unit tests, and CSV export.

One final requirement we must not overlook: FileSure explicitly requires the original AI conversations saved as Markdown inside `ai-chats/`, along with a public GitHub repository and a 5-minute demonstration video. We should preserve our actual conversations as we work, not recreate them at the end.

I want us to build something that you can confidently modify and explain in the live interview, rather than something that merely looks impressive.

---

#### You said:

give me cmd to build this folder with empty fiels

---

#### ChatGPT said:

Run this in **Windows CMD** from the location where you want to create the project.

```
mkdir filesure
cd filesure

mkdir app
mkdir app\validators
mkdir app\data
mkdir app\templates
mkdir app\static
mkdir app\static\css
mkdir app\static\js
mkdir tests
mkdir ai-chats

type nul > app\__init__.py
type nul > app\main.py
type nul > app\models.py
type nul > app\services.py

type nul > app\validators\__init__.py
type nul > app\validators\cin_validator.py
type nul > app\validators\llpin_validator.py

type nul > app\data\__init__.py
type nul > app\data\states.py
type nul > app\data\company_types.py

type nul > app\templates\index.html
type nul > app\static\css\style.css
type nul > app\static\js\app.js

type nul > tests\test_cin.py
type nul > tests\test_llpin.py
type nul > tests\test_api.py

type nul > requirements.txt
type nul > README.md
type nul > .gitignore
```

**Verify the structure:**

```
tree /F
```

All files will be created empty, ready for implementation.

---

#### You said:

i want to python as tech stack for now ,

---

#### ChatGPT said:

Perfect. We can build this using **Python as the primary technology**, and I recommend keeping the architecture Python-centric rather than introducing unnecessary JavaScript complexity.

For this assignment, I suggest **Python + FastAPI + HTML/CSS/JavaScript**.

## **1. Updated technology stack**

| Component | Technology | Purpose |
| --- | --- | --- |
| Backend | Python 3.11+ | Main application logic |
| API framework | FastAPI | Handle validation requests |
| Frontend | HTML5 | Page structure |
| Styling | CSS3 | Professional interface |
| Interactivity | Vanilla JavaScript | Input and API communication |
| Validation | Python + Regex | CIN and LLPIN validation |
| Testing | Pytest | Test validation rules |
| Hosting | Render | Deploy Python application |
| Repository | GitHub | Public source code |

**Why FastAPI?**

- Lightweight and quick to develop.
- Automatic API documentation.
- Clean separation between frontend and backend.
- Easy to test individual validation functions.
- Suitable for future integration with MCA data.

## **2. Updated architecture**

*[svg artifact — not exported]*

**Frontend**

HTML + CSS + JavaScript

Input → Validate → Display results

*[svg artifact — not exported]*

HTTP POST /api/validate

*[svg artifact — not exported]*

**FastAPI Backend**

Python application

CIN Validator

LLPIN Validator

State Mapping

Error Handler

*[svg artifact — not exported]*

*[svg artifact — not exported]*

**Reference dictionaries**

State codes, company types, listing codes and validation rules

## **3. Proposed Python project structure**

```
cin-checker/
│
├── app/
│   ├── main.py
│   │
│   ├── validators/
│   │   ├── cin_validator.py
│   │   ├── llpin_validator.py
│   │   └── detector.py
│   │
│   ├── data/
│   │   ├── states.py
│   │   └── company_types.py
│   │
│   ├── services/
│   │   └── validation_service.py
│   │
│   └── utils/
│       └── error_messages.py
│
├── templates/
│   └── index.html
│
├── static/
│   ├── css/
│   │   └── style.css
│   └── js/
│       └── app.js
│
├── tests/
│   ├── test_cin.py
│   └── test_llpin.py
│
├── ai-chats/
├── requirements.txt
├── README.md
└── .gitignore
```

## **4. API design**

We only need a small number of endpoints.

| Method | Endpoint | Responsibility |
| --- | --- | --- |
| GET | / | Serve the website |
| POST | /api/validate | Validate multiple identifiers |
| GET | /health | Application health check |
| GET | /docs | FastAPI documentation |

Example API request:

```
{
  "identifiers": [
    "L17110MH1973PLC019786",
    "AAA-1234",
    "INVALID123"
  ]
}
```

The API should return individual results for every submitted line, including errors.

## **5. One architectural improvement**

I recommend keeping the validation engine completely independent of FastAPI.

For example:

Pythondef validate_cin(cin: str) -> dict:    # Normalize input    # Check structure    # Validate individual sections    # Extract company information    # Return structured result    passThis means we can test the Python function independently, reuse it in another application and modify the API without rewriting validation logic.

## **6. Our next step**

Before coding, let's settle the development environment.

**Confirm the Python setup**

**Python version**

Python 3.11Python 3.12**Frontend**

HTML + CSS + Vanilla JavaScriptJinja2 templates + HTML + CSS + JavaScript**Deployment**

RenderRailwayOther free Python hostMy preference is Python 3.11 + FastAPI + Jinja2 + CSS + Vanilla JavaScript.

This gives us a proper Python backend while keeping the frontend simple enough to finish within the assignment deadline.

---

#### You said:

if the cin pin is correct then how we are going to identify that its true or find company name and related details

---

#### ChatGPT said:

That's an excellent question. And this is actually an important architectural decision for our project.

**A CIN can be structurally correct without belonging to an actual registered company.**

For example, suppose someone enters:

`L17110MH1973PLC019786`

Our Python validator can decode it and tell us:

- Listed company indicator.
- Industry code.
- Maharashtra.
- Incorporation year 1973.
- Public limited company.
- Registration number.

But it cannot tell us the company's actual name just by decoding the CIN.

To identify the company and retrieve its real details, we need an **external company registry data source**.

## **1. Two stages of validation**

I recommend that our application have two distinct stages.

**Stage 1 – Structural validation**

Python validation engineChecks whether the CIN follows the official format and contains recognized codes.

`L17110MH1973PLC019786`

*[svg artifact — not exported]*

**Format appears valid**

**Stage 2 – Registry verification**

MCA/company data sourceChecks whether that CIN exists in the registry and retrieves its associated company information.

*[svg artifact — not exported]*

**Search official company records**

- Company name
- Company status
- Incorporation date
- Registered office
- Directors
- Other available master data

*[svg artifact — not exported]*

**Final result: Registry verified or not verified**

This gives us much more meaningful results than simply displaying Valid or Invalid.

## **2. Where can we get actual company information?**

There are three possible sources.

### **Option A: Ministry of Corporate Affairs (MCA) – official source**

![DK FOUNDATION OF FREEDOM AND JUSTICE | HUMAN RIGHTS PROTECTION](https://images.openai.com/static-rsc-4/82dSxYxsZcXft36bVw_SCsnPA06-z77acqKQiKo-xLgUBzEIpSHAhaunPa8WVJ0RZGhEKCMkNxUwf6SnB_bVYSUSlb5zBLB6CNJK6t7NtVxltfjo0B8_R_7b9jEvG6qAfktlaUGoDVnsqQ5ArhIMHjHuGUrZ1H8-xKc4yvM-wBc?purpose=inline)

**Ministry of Corporate Affairs**

Official company registry authority

[MCA Company Master Details](https://mcacdm.nic.in/company-master-details)MCA provides a service called **View Company or LLP Master Data**.

You can enter a CIN or LLPIN and retrieve the corresponding master data.

It can provide information such as:

- Company/LLP registered name.
- CIN or LLPIN.
- Incorporation date.
- Company status.
- Company category and class.
- Registered office address.
- Authorized and paid-up capital.
- ROC details.
- Director/signatory information, through relevant services.

MCA's own documentation describes this lookup service. Online Help+1

**The limitation:** MCA's website is designed primarily for interactive human use. We should not assume that it provides a freely available, documented real-time REST API. Its lookup process can involve CAPTCHA and other access controls.

### **Option B: Government Open Data – downloadable company database**

![Hyperlinking Policy | Terms & Conditions | Mazagon Dock](https://images.openai.com/static-rsc-4/5NGyrmKGE1wFMwllvoa0TXynhLnb2gaZvOY6Ytz_kiyFQIxloSF9yZi-xuwVGXUgYsKNNPhOkyEjB7KfqR0qptwl2SV-hU07lEoddDQHZx8AroEnt80XCfz3-GFYAeKYNobGvCN7rV9KPdSg80lnT7nFi_fvhybK3YshxqI5UIc?purpose=inline)

**data.gov.in**

Ministry of Corporate Affairs datasets

[Company Master Data](https://data.gov.in/catalog/company-master-data)This is particularly interesting for our project.

The government publishes Company Master Data containing fields including:

- CIN
- Company name
- Company status
- Company class
- Company category
- Date of registration
- Registered state
- ROC
- Authorized capital
- Paid-up capital
- Registered office address
- Business activity

Open Government Data (OGD) Platform India+1We could download the dataset and build our own searchable company database.

For example:

**Our local company database**

*[svg artifact — not exported]*

**MCA Company Master Data**

Government dataset

*[svg artifact — not exported]*

**Python data import**

Clean, normalize and index CIN records.

*[svg artifact — not exported]*

*[svg artifact — not exported]*

**SQLite database**

CIN → Company name → Status → Incorporation date → Address

*[svg artifact — not exported]*

**FastAPI lookup**

Search by CIN and return the matching company record.

There is one important limitation: government datasets are snapshots, not necessarily real-time registry records. The resource page also identifies a historical data cutoff for one of its downloads. We must check the actual file's date and coverage before relying on it. Open Government Data (OGD) Platform India

### **Option C: Third-party company data APIs**

There are commercial providers that expose company lookup through APIs.

Our Python backend could call their API:

Pythonresponse = requests.get(    "PROVIDER_API_ENDPOINT",    params={"cin": cin},    headers={"Authorization": "Bearer API_KEY"})
company_data = response.json()This is illustrative code, not a working provider integration.

Advantages:

- Easier API integration.
- Potentially fresher data.
- Structured JSON responses.
- Less work maintaining our own database.

Disadvantages:

- May require payment.
- Rate limits.
- Data coverage varies.
- We must check the provider's reliability.

For a three-hour assignment, I would not make a paid third-party API a dependency.

## **3. My recommendation: Hybrid verification architecture**

I would combine the first two options.

We build our own company database using official government data, then keep the architecture ready for a live registry API in the future.

The lookup flow would be:

**User enters CIN / LLPIN**

*[svg artifact — not exported]*

**Python validation engine**

Check structure and decode identifier

*[svg artifact — not exported]*

**Search local company database**

Exact CIN / LLPIN matchMatch found**Company record**

Return registered name and available details.

No match**Not found**

Explain that the identifier was not found in our dataset.

**Return final results**

Format validity + registry match + decoded informationI would also maintain separate company and LLP datasets.

## **4. What will the customer actually see?**

Our results should distinguish three possible situations.

| Situation | Result |
| --- | --- |
| Incorrect CIN format | Invalid format |
| Correct format, no database match | Not found |
| Correct format, database match | Record found |

For a matching record, show:

- Registered company name.
- CIN.
- Company status.
- Listing status.
- Incorporation date.
- State.
- Company type.
- Industry classification.
- Registered office.
- Capital information, if available.
- Data source and last updated date.

This is much closer to what a professional company-information product should deliver.

## **5. One important question before implementation**

There is a difference between building a CIN format checker and building a mini company-information lookup system.

The assignment asks for the first, but FileSure's business is much closer to the second.

My recommendation is to implement both, with clear labels distinguishing format validation from actual registry verification.

**I suggest we use the government Company Master Data dataset as our initial lookup source, provided we can obtain a suitable current dataset within our time budget.**

We should not spend the entire three hours building a data-import pipeline if the dataset is unavailable or incomplete.

One thing I want to establish before we code:

**Do you want us to include actual company-name lookup using a downloadable government database, or initially build the validator with a clean integration point for company lookup?**

I favour the first approach because it makes the demo considerably more convincing, provided the data is accessible.

---

#### You said:

does here they ask company data for what we are discussing Valid or not (and if not, exactly what is wrong)Company or LLPListed or unlistedStateYear of incorporationCompany type (public, private, one-person company, government company, …)

---

#### ChatGPT said:

Yes. **They are asking us to decode information contained in the CIN/LLPIN itself, not necessarily to retrieve the complete company profile from an external database.**

Let's interpret the assignment carefully.

## **1. What exactly are they asking?**

| Requirement | Can we extract from CIN? | External database needed? |
| --- | --- | --- |
| Valid or invalid | Yes | No |
| Company or LLP | Yes, based on identifier format | No |
| Listed or unlisted | Yes, CIN character 1 | No |
| State | Yes, CIN characters 7–8 | No |
| Incorporation year | Yes, CIN characters 9–12 | No |
| Company type | Yes, CIN characters 13–15 | No |

For LLPINs, we can identify the LLP and validate its structure, but we cannot extract all the CIN-specific fields.

## **2. What does this mean for our architecture?**

We do NOT need an MCA database, external API, SQLite database or web scraping for the required assignment.

Our Python application can perform all the required operations locally.

**Recommended final architecture**

**User input**

Multiple CINs and LLPINs

*[svg artifact — not exported]*

**FastAPI**

Receives and processes identifiers

*[svg artifact — not exported]*

**Python validation engine**

- Identifier detection
- CIN validation
- LLPIN validation
- State mapping
- Company classification mapping
- Information extraction

*[svg artifact — not exported]*

**Results dashboard**

Validity, errors and decoded information## **3. One example of the expected result**

Input:

`L17110MH1973PLC019786`

Output:

**CIN validation**

Format valid| Field | Result |
| --- | --- |
| Identifier type | Company |
| Listing status | Listed |
| State | Maharashtra |
| Incorporation year | 1973 |
| Company type | Public Limited Company |
| Industry code | 17110 |
| Registration number | 019786 |

Illustrative structural decoding, not confirmation of an actual MCA company record.## **4. My final recommendation**

Let's stick strictly to the assignment.

- No external company database.
- No MCA API integration.
- No authentication.
- No database.
- No unnecessary backend complexity.
- Python + FastAPI for the validation engine.
- HTML, CSS and JavaScript for the interface.
- Proper testing of valid and invalid identifiers.

**One important distinction:** The assignment asks for a valid CIN format and its encoded meaning. It does not explicitly ask us to establish that the CIN belongs to an existing company.

I would rather build six requirements correctly than add ten unnecessary features.

Our next step should be researching and documenting the official CIN and LLPIN validation rules before implementing the Python validators.

---

#### You said:

so we dont need to retrive the company info , like name , comapny address and all

---

#### ChatGPT said:

Correct. **We do not need to retrieve the actual company profile** for this assignment.

FileSure is asking us to decode the identification number, not fetch the company's complete MCA record.

### **What we need to display**

| Information | Required? |
| --- | --- |
| CIN/LLPIN validity | Yes |
| Exact validation errors | Yes |
| Company or LLP | Yes |
| Listed or unlisted | Yes |
| State | Yes |
| Incorporation year | Yes |
| Company type | Yes |
| Actual company name | Not required |
| Registered address | Not required |
| Directors' names | Not required |
| Paid-up capital | Not required |

### **What our application actually does**

For example, the user enters:

`L17110MH1973PLC019786`

Our Python engine decodes the identifier and returns:

- Format: Valid
- Entity: Company
- Listing: Listed
- State: Maharashtra
- Year: 1973
- Type: Public Limited Company

No external company lookup is necessary.

**My architectural decision:** Let's build a pure Python-based CIN/LLPIN decoding and validation engine with FastAPI. We will focus our development time on accurate validation, meaningful error messages, bulk processing and excellent UI.

That is exactly the scope we should prioritize for FileSure.

---

#### You said:

so it would be preety easy i guess , we can use pydantic validation here

---

#### ChatGPT said:

Yes, absolutely. **Pydantic is a good fit for this project**, especially because we're using FastAPI.

But there's one important distinction: **Pydantic will validate the request structure; our Python validation logic will validate the CIN/LLPIN format and decode its fields.**

### **How I'd structure it**

**1. Pydantic — Input validation**

- Ensure `identifiers` is a list of strings.
- Reject incorrect request types.
- Apply reasonable input-size limits.

**2. Python validation engine — Business logic**

- Detect CIN or LLPIN.
- Validate length and character positions.
- Validate state and company classification codes.
- Extract listing status, state, year and company type.
- Return precise error reasons.

**3. FastAPI — API layer**

- Receive bulk input.
- Call the validation engine.
- Return structured JSON results.

### **Example Pydantic models**

Pythonfrom pydantic import BaseModel, Fieldfrom typing import List, Literal, Optional

class ValidationRequest(BaseModel):    identifiers: List[str] = Field(        min_length=1,        max_length=500    )

class ValidationResult(BaseModel):    identifier: str    is_valid: bool    identifier_type: Optional[Literal["CIN", "LLPIN"]]    entity_type: Optional[str] = None    listing_status: Optional[str] = None    state: Optional[str] = None    incorporation_year: Optional[int] = None    company_type: Optional[str] = None    error: Optional[str] = None### **One architectural decision I'd make**

Don't put all validation inside Pydantic validators.

Keep the actual logic in separate functions:

```
validate_identifier()
    ├── detect_identifier()
    ├── validate_cin()
    ├── validate_llpin()
    └── decode_cin()
```

This makes the engine independently testable and easier to explain during your interview.

**My recommendation:** Python 3.11 + FastAPI + Pydantic + Jinja2 + Vanilla JS + pytest. No database required.

The project is manageable. The real challenge isn't coding complexity; it's getting the CIN/LLPIN rules and error messages correct. Let's establish those rules before implementation.

---

#### You said:

ok now let discuss business logic of the app

---

#### ChatGPT said:

Good. Before coding, let's settle the **business logic** properly. This is the most important part of FileSure because the UI and API are relatively straightforward; the quality of the application depends on whether it interprets identifiers correctly.

I'd design it around one central operation:

> Take a list of CINs and LLPINs, validate each identifier independently, decode the information that is actually encoded in it, and return a clear result with an exact reason when invalid.
> 
> 

## **1. End-to-end business flow**

*[svg artifact — not exported]*

## **2. Input processing**

The user can paste multiple identifiers, one per line.

Example:

```
L17110MH1973PLC019786
AAA-1234
INVALID123
l17110mh1973plc019786
```

Our application should:

- Trim leading and trailing whitespace.
- Ignore blank lines.
- Convert lowercase letters to uppercase.
- Preserve the original input for display.
- Process each identifier independently.
- Preserve duplicate entries rather than silently removing them.

**Why preserve duplicates?** If a user pastes the same CIN twice, they should receive two corresponding results.

## **3. Identifier detection**

We should detect the type based on the identifier's structure, not ask the user to select it.

| Input pattern | Detected type |
| --- | --- |
| 21-character CIN candidate | CIN |
| LLPIN candidate | LLPIN |
| Anything else | Unknown |

One important point: detection does not mean validation. An identifier can look like a CIN but still contain invalid characters or codes.

For example, a 21-character string beginning with `L` is a CIN candidate, not automatically a valid CIN.

## **4. CIN validation and decoding**

A CIN has 21 characters. We can divide it into six sections:

**CIN structure**

**L**

1 char**17110**

5 digits**MH**

2 chars**1973**

4 digits**PLC**

3 chars**019786**

6 digitsIllustrative CIN: L17110MH1973PLC019786| Positions | Meaning | Validation |
| --- | --- | --- |
| 1 | Listing status | L or U |
| 2–6 | Industry/activity code | 5 digits |
| 7–8 | State code | Recognized code |
| 9–12 | Incorporation year | Four digits and plausible year |
| 13–15 | Company classification | Recognized classification |
| 16–21 | Registration number | 6 digits |

The validation engine should perform these checks in order:

1. Check total length.
2. Check listing character.
3. Check industry-code characters.
4. Check state code.
5. Check incorporation year.
6. Check company classification.
7. Check registration-number characters.
8. Decode the fields if the identifier passes validation.

**Important:** We should distinguish between a section having the correct format and its code being recognized. For example, a five-digit industry code can be structurally correct even if we don't have its meaning in our mapping. We should not invent a classification for it.

## **5. LLPIN validation**

LLPINs need a separate validation function. We should not attempt to decode them using CIN positions.

For an accepted LLPIN, the application should return:

- Identifier type: LLP
- Validity: Valid
- Any information genuinely encoded in the LLPIN format

It should not show CIN-only fields such as listing status, state or incorporation year as though they were available.

We'll verify the exact LLPIN format against an authoritative source before locking the regex.

## **6. What should happen when something is invalid?**

I recommend returning **specific errors**, not just `Invalid CIN`.

For example:

| Input issue | Error message |
| --- | --- |
| Wrong length | CIN must contain exactly 21 characters. |
| Invalid listing character | First character must be L or U. |
| Invalid state code | Unrecognized state code: XX. |
| Invalid year | Incorporation year is outside the accepted range. |
| Invalid classification | Unrecognized company classification: XYZ. |
| Invalid registration number | Last six characters must be numeric. |

We should collect multiple independent errors when possible, rather than stopping at the first error. However, if the length is wrong, we may not be able to safely interpret all positions.

## **7. Result format**

Every input should produce one result object, whether valid or invalid.

For example, a valid CIN could produce:

```
{
  "identifier": "L17110MH1973PLC019786",
  "type": "CIN",
  "is_valid": true,
  "details": {
    "listing_status": "Listed",
    "state": "Maharashtra",
    "incorporation_year": 1973,
    "company_type": "Public Limited Company"
  },
  "errors": []
}
```

An invalid CIN could produce:

```
{
  "identifier": "X17110XX1973XYZ019786",
  "type": "CIN",
  "is_valid": false,
  "details": null,
  "errors": [
    "Invalid listing character: X",
    "Unrecognized state code: XX",
    "Unrecognized company classification: XYZ"
  ]
}
```

For LLPIN, the details object would contain only the information supported by its format.

## **8. Dashboard summary**

After processing the list, the application should calculate:

# **10**

Total identifiers# **7**

Valid identifiers# **3**

Invalid identifiers# **6 / 4**

CIN / LLPIN candidatesThese are illustrative figures. The real dashboard will calculate them from the results.

## **9. Important business rules**

I would establish these rules before implementation:

1. **No MCA database lookup:** We validate and decode the identifier format, not confirm that the company exists.
2. **No fabricated information:** Unknown codes must be identified as unknown, not guessed.
3. **Independent processing:** One invalid identifier must not prevent other identifiers from being processed.
4. **Consistent errors:** The same invalid input should produce the same error messages.
5. **No misleading fields:** Don't show state or listing status for LLPINs.
6. **Clear distinction:** A structurally valid identifier is not proof of an active or registered business.

## **10. Three decisions to finalize**

There are three things I'd like us to agree on before writing the validation engine.

**1. How should we display multiple validation errors?**

Show all detectable errors (recommended)Show only the first error**2. How deeply should we validate the industry code?**

Check only that it contains five digits (simpler)Check against a recognized industry-code reference too**3. How should we validate incorporation year?**

Check that it's a plausible year and not in the future (recommended)Check only that it contains four digitsMy preference is the recommended choice for all three. After that, we'll have a clear business-logic specification to implement and test.

---

#### You said:

For the FileSure business logic, my decisions are: validation errors: all; industry code: format; incorporation year: plausible. Let's finalize the specification.

---

#### ChatGPT said:

Perfect. We'll lock those decisions into the FileSure specification:

- **Errors:** Return all independently detectable validation errors.
- **Industry code:** Validate its five-digit format only. No NIC database or industry-name lookup.
- **Incorporation year:** Must be four digits, plausible, and not later than the current year.

One architectural principle will guide the implementation: **separate structural validation, code recognition, and information extraction.** This prevents us from accidentally treating a correctly formatted identifier as proof of a real registered company.

# **FileSure — Business Logic Specification v1.0**

Business rules agreed Ready for implementation planning

## **1. Application objective**

FileSure accepts multiple Corporate Identification Numbers (CINs) and Limited Liability Partnership Identification Numbers (LLPINs), validates their formats, extracts supported information, and explains invalid inputs.

It does not verify company existence or retrieve live company records from MCA.

## **2. Input contract**

| Rule | Expected behavior |
| --- | --- |
| Input | Multiple identifiers, one per line |
| Maximum | 500 identifiers per request |
| Whitespace | Trim leading/trailing spaces |
| Case | Normalize to uppercase |
| Blank lines | Ignore |
| Duplicates | Preserve |
| Empty request | Return a clear validation error |
| Invalid characters | Report appropriate errors |

The original input should remain available for display, while normalized input is used for validation.

## **3. Identifier classification**

The detection stage will classify each input as:

- CIN candidate
- LLPIN candidate
- Unknown identifier

Classification is not validation. An identifier can be classified as a CIN candidate and subsequently fail CIN validation.

## **4. CIN validation specification**

| Field | Position | Rule |
| --- | --- | --- |
| Listing status | 1 | L or U |
| Industry code | 2–6 | Exactly five digits |
| State code | 7–8 | Recognized state/territory code |
| Incorporation year | 9–12 | Four digits, plausible, not future |
| Company classification | 13–15 | Recognized classification |
| Registration number | 16–21 | Exactly six digits |

**Validation behavior:**

- Wrong length: report length error and avoid unsafe positional decoding.
- Invalid listing character: report it.
- Non-numeric industry code: report it.
- Unknown state code: report the exact code.
- Implausible or future year: report it.
- Unknown company classification: report the exact code.
- Non-numeric registration number: report it.
- Return all detectable errors together.
- Only mark valid when all required checks pass.

Industry code recognition is deliberately out of scope.

## **5. LLPIN validation specification**

LLPIN will use a separate validator and separate decoding rules.

We will verify its exact official structure and character constraints before implementation. We will not reuse CIN positions or display unsupported CIN attributes for LLPs.

## **6. Result contract**

Every processed input returns:

| Field | Purpose |
| --- | --- |
| original_input | What the user entered |
| normalized_input | Normalized identifier |
| identifier_type | CIN, LLPIN or unknown |
| is_valid | Boolean |
| details | Decoded information, when valid |
| errors | List of validation errors |

For a valid CIN, `details` includes listing status, industry code, state, incorporation year, company classification and registration number.

For a valid LLPIN, it includes only information supported by the verified LLPIN format.

## **7. Summary calculations**

The dashboard will calculate:

- Total processed
- Valid and invalid
- CIN and LLPIN candidates
- Unknown identifiers
- Validation success percentage

All counts must be derived from the result objects, not separately maintained.

## **8. API contract**

| Endpoint | Responsibility |
| --- | --- |
| GET / | Serve the application |
| POST /api/validate | Validate a batch |
| GET /health | Health check |
| GET /docs | FastAPI documentation |

The API should return HTTP 200 when a batch is successfully processed, even if some identifiers are invalid. HTTP 422 should be reserved for invalid request payloads.

## **9. Technical boundaries**

- Python validation engine independent of FastAPI.
- Pydantic request and response models.
- Separate CIN and LLPIN validators.
- Static reference mappings for state and company classification codes.
- No database.
- No MCA API integration.
- No authentication.
- No company-name or registered-address lookup.

## **10. Acceptance criteria**

The application is ready when:

1. It accepts multiple identifiers in one request.
2. It correctly distinguishes CIN, LLPIN and unknown inputs.
3. It validates all specified structural fields.
4. It returns all detectable errors.
5. It decodes valid CIN fields correctly.
6. It does not invent unsupported LLPIN details.
7. It handles duplicates, blank lines, lowercase input and malformed input.
8. It works on desktop and mobile.
9. It is deployed publicly and has automated tests.

## **11. Reference material to verify before coding**

The basic CIN structure is documented in an MCA data metadata document: [MCA data metadata](https://www.mcacdm.nic.in/docs/metadata.pdf#page=1). MCA's online help also distinguishes company and LLP master data and their respective identifiers: [MCA21 online help](https://www.mca.gov.in/MCA21/dca/WebHelp/Help_MCA21_English.pdf#page=24).

The LLPIN example `AAB-4321` appears in the National Single Window System's government registration guide: [NSWS registration guide](https://www.nsws.gov.in/s3fs/2022-05/Fill%20Common%20Registration%20Form.pdf#page=8).

We should still verify the complete accepted LLPIN pattern, state-code mapping, company classification mapping and plausible year range before treating those reference tables as authoritative.

## **12. Proposed implementation modules**

```
app/
├── main.py
├── models/
│   ├── request.py
│   └── response.py
├── validators/
│   ├── detector.py
│   ├── cin_validator.py
│   └── llpin_validator.py
├── services/
│   ├── validation_service.py
│   └── summary_service.py
├── data/
│   ├── states.py
│   └── company_types.py
├── templates/
│   └── index.html
└── static/
    ├── css/style.css
    └── js/app.js

tests/
├── test_cin.py
├── test_llpin.py
└── test_api.py

ai-chats/
requirements.txt
README.md
```

Specification v1.0 agreed**My recommendation for the next step:** create a formal validation reference table before coding. It will contain every accepted state code, company classification, LLPIN rule and year constraint, with its source. That becomes the single source of truth for our implementation and tests.

---

#### You said:

there are lots of directories you are saying to build , let one file of models , two files of validators , one file of servives , keep data as it is

---

#### ChatGPT said:

Agreed. We don't need to over-engineer a 3-hour assignment. Let's simplify the architecture while keeping responsibilities separate.

## **Revised FileSure structure**

```
filesure/
│
├── app/
│   ├── main.py
│   ├── models.py
│   │
│   ├── validators/
│   │   ├── cin_validator.py
│   │   └── llpin_validator.py
│   │
│   ├── services.py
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
│   ├── test_cin.py
│   ├── test_llpin.py
│   └── test_api.py
│
├── ai-chats/
├── requirements.txt
├── README.md
└── .gitignore
```

## **Responsibility of each file**

| File | Responsibility |
| --- | --- |
| main.py | FastAPI application and endpoints |
| models.py | Pydantic request and response models |
| cin_validator.py | CIN validation and decoding |
| llpin_validator.py | LLPIN validation |
| services.py | Input normalization, detection, orchestration and summary |
| states.py | State-code mapping |
| company_types.py | Company classification mapping |

### **Simplified processing flow**

```
main.py
   ↓
services.py
   ↓
Detect identifier
   ├── CIN → cin_validator.py
   ├── LLPIN → llpin_validator.py
   └── Unknown → error
   ↓
models.py
   ↓
JSON response
```

**One small architectural decision:** Keep `services.py` responsible for coordinating validators, not implementing their validation rules. That way, each file has a clear purpose.

This is the structure I'd use. Simple enough to build quickly, but organized enough to explain confidently in your FileSure interview.