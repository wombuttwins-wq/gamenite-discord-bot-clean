import requests

WEBHOOK_URL = "https://script.google.com/macros/s/AKfycbyZ9UadiKb2sifGe9oHi-zbOWDjThlpmZOxdw79BNPwDqdwgTMtkXJm9UVfKsHLjdCP/exec"

def write_to_sheet(data):
    try:
        response = requests.post(WEBHOOK_URL, json=data, timeout=5)
        print("Sheets response:", response.text)
    except Exception as e:
        print("Error sending to Sheets:", e)
