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
