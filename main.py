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

def main():
    username = input("Masukkan username GitHub: ").strip()
    if not username:
        print("Username tidak boleh kosong.")
        return
    data_user = ambil_user(username)
    if data_user is None:
        print(f"User '{username}' tidak ditemukan.")
        return
    tampilkan_profil(data_user)
    repos = ambil_repo(username)
    print("\n=== 5 REPOSITORY PERTAMA ===")
    if repos is None:
        print("Gagal mengambil daftar repository.")
    elif len(repos) == 0:
        print("User belum memiliki repository publik.")
    else:
        for repo in repos[:5]:
            nama_repo = repo.get("name")
            bahasa = repo.get("language") or "Tidak diketahui"
            print(f"- {nama_repo} ({bahasa})")
if __name__ == "__main__":
    main()