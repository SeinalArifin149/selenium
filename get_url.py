import requests


def get_link(url, target=5000, per_page=100):
    base_url = url
    per_page = max(1, min(per_page, 100))
    page = 1
    hasil = []
    total_pages = None

    while len(hasil) < target:
        try:
            res = requests.get(
                base_url,
                params={"per_page": per_page, "page": page},
                timeout=20
            )
            res.raise_for_status()
            data = res.json()

            if "X-WP-TotalPages" in res.headers:
                total_pages = int(res.headers.get("X-WP-TotalPages", "0")) or None

        except Exception as e:
            print(f"Gagal di page {page}: {e}")
            break

        if not data:
            break

        for post in data:
            title_data = post.get("title", {})
            judul = title_data.get("rendered", "").strip()
            link = post.get("link", "").strip()

            if judul and link:
                hasil.append({"judul": judul, "link": link})
                if len(hasil) >= target:
                    break

        page += 1
        if total_pages is not None and page > total_pages:
            break

    return hasil