
import os
import json
import subprocess

API_URL = (
    "https://api.data.gov.in/resource/"
    "4dbe5667-7b6b-41d7-82af-211562424d9a"
)


def get_company_details(cin: str) -> dict | None:
    api_key = os.getenv("DATA_GOV_IN_API_KEY")

    if not api_key:
        print("ERROR: API key not configured.")
        return None

    url = (
        f"{API_URL}"
        f"?api-key={api_key}"
        f"&format=json"
        f"&filters%5BCIN%5D={cin.strip().upper()}"
        f"&limit=1"
    )

    try:
        print(f"Looking up company: {cin}")

        result = subprocess.run(
            [
                "curl",
                "-sS",
                "--max-time", "60",
                url
            ],
            capture_output=True,
            text=True,
            check=True
        )

        data = json.loads(result.stdout)

        records = data.get("records", [])

        print("API Status:", data.get("status"))
        print("Records received:", len(records))

        if records:
            print("Company record found.")
            return records[0]

        print("No matching record found.")
        return None

    except subprocess.TimeoutExpired:
        print("ERROR: curl request timed out.")

    except subprocess.CalledProcessError as error:
        print("ERROR: curl failed:", error.stderr)

    except FileNotFoundError:
        print("ERROR: curl is not installed or not available in PATH.")

    except json.JSONDecodeError:
        print("ERROR: API returned invalid JSON.")

    return None
