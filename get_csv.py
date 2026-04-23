import pandas as pd


def to_csv(data, filename="dataset_kabar_madura.csv"):
	df = pd.DataFrame(data)
	df.to_csv(filename, index=False)
	print(f"Dataset berhasil disimpan ke {filename}!")