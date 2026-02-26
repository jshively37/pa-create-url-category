import json
import os
import random
import requests
import sys
from dotenv import load_dotenv

BASE_AUTH_URL = "https://auth.apps.paloaltonetworks.com/auth/v1/oauth2/access_token"
CREATE_URL_CATEGORY_API = (
    "https://api.strata.paloaltonetworks.com/config/security/v1/url-categories"
)

HEADERS = {
    "Accept": "application/json",
}

AUTH_HEADERS = {
    "Content-Type": "application/x-www-form-urlencoded",
    "Accept": "application/json",
}

FOLDER = "Prisma Access"

load_dotenv()
TSG_ID = os.environ.get("TSG_ID")
CLIENT_ID = os.environ.get("CLIENT_ID")
SECRET_ID = os.environ.get("SECRET_ID")


def create_domain(num_domains):
    return [f"example{i}.com" for i in range(num_domains)]


def create_token():
    auth_url = f"{BASE_AUTH_URL}?grant_type=client_credentials&scope:tsg_id:{TSG_ID}"

    token = requests.request(
        method="POST",
        url=auth_url,
        headers=AUTH_HEADERS,
        auth=(CLIENT_ID, SECRET_ID),
    ).json()
    HEADERS.update({"Authorization": f'Bearer {token["access_token"]}'})


def create_url(category_name, domains):
    payload = {
        "name": category_name,
        "description": "Automation created",
        "type": "URL List",
        "list": domains,
        "folder": FOLDER,
    }
    response = requests.post(CREATE_URL_CATEGORY_API, headers=HEADERS, json=payload)
    print(response.text)

if __name__ == "__main__":
    create_token()
    num_domains = input(
        "How many domains would you like to test (Press enter to accept default of 3000)? "
    )
    if not num_domains:
        num_domains = 3000
    category_name = f"automation_created_{random.randint(0,10000)}"
    domains = create_domain(num_domains=int(num_domains))
    size_bytes = sys.getsizeof(domains)
    size_mb = size_bytes / (1024 * 1024)
    print(f"{size_mb:.2f} MB")
    # create_url(category_name=category_name, domains=domains)
    print(f"Created Custom URL Category {category_name} in {FOLDER}")
