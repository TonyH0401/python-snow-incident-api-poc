# Imports:
import os
from dotenv import load_dotenv
import requests

# Load env variables:
load_dotenv()
base_url = os.getenv("BASE_SNOW_URL")
user_id = os.getenv("INTEGRATE_USER_ID")
user_pwd = os.getenv("INTEGRATE_USER_PWD")

# Constants:
SNOW_ENDPOINT_FILTER = "sysparm_display_value=all&sysparm_fields=number%2Cshort_description%2Cdescription%2Cstate"
HEADERS = {
    "Content-Type": "application/json",
    "Accept": "application/json"
}


def get_incident(sys_id):
    url = f"{base_url}/api/now/v1/table/incident/{sys_id}?{SNOW_ENDPOINT_FILTER}"

    response = requests.get(
        url,
        auth=(user_id, user_pwd),
        headers=HEADERS
    )

    response.raise_for_status()
    return response.json()["result"]
