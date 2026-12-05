import requests

def ambil_user(username):
    url = f"https://api.github.com/users/{username}"
    try:
        respons = requests.get(url, timeout=10)
    except requests.RequestException:
        return None
    if respons.status_code == 200:
        return respons.json()
    return None

def ambil_repo(username):
    url = f"https://api.github.com/users/{username}/repos"
    try:
        respons = requests.get(url, timeout=10)
    except requests.RequestException:
        return None
    if respons.status_code == 200:
        return respons.json()
    return None

def tampilkan_profil(data):
    print("\n=== PROFIL GITHUB ===")
    print(f"Username     : {data.get('login')}")
    print(f"Nama         : {data.get('name') or '-'}")
    print(f"Public Repos : {data.get('public_repos')}")
    print(f"Followers    : {data.get('followers')}")
    print(f"Following    : {data.get('following')}")
    print(f"Dibuat pada  : {data.get('created_at')}")
