import requests

def find_admin(target_url, path):
    url = f"{target_url}/{path}"
    try:
        response = requests.get(url, timeout=5)
        if response.status_code == 200:
            print(f"[+] Found: {url}")
    except requests.RequestException:
        pass