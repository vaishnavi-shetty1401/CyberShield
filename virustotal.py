import requests

API_KEY = "YOUR_API_KEY"


def check_url(url):

    headers = {
        "x-apikey": API_KEY
    }

    response = requests.get(
        "https://www.virustotal.com/api/v3/urls",
        headers=headers
    )

    return response.status_code