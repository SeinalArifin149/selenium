from get_url import get_link
from get_csv import to_csv


def main():
	# Endpoint contoh WordPress JSON API.
	api_url = "https://kabarmadura.id/wp-json/wp/v2/posts"

	data = get_link(api_url, target=5000, per_page=100)
	if not data:
		print("Tidak ada data yang berhasil diambil.")
		return

	to_csv(data, "dataset_kabar_madura.csv")


if __name__ == "__main__":
	main()