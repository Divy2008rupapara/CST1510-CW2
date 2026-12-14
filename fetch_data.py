from pathlib import Path

import pandas as pd
import requests

URL = "https://disease.sh/v3/covid-19/countries"
PARAMS = {}
RECORDS_KEY = None

RENAME = {}
KEEP = ["country", "continent", "cases", "deaths", "recovered", "tests", "population", "active"]
MUST_HAVE = ["cases", "continent"]


def find_project_dir():
	here = Path(__file__).resolve().parent
	for folder in (here, *here.parents):
		if folder.name == "CST1510-CW2":
			return folder
	return here


RAW_FILE = find_project_dir() / "DATA" / "raw.csv"


def get_data(url, params):
	try:
		response = requests.get(url, params=params, timeout=15)
		response.raise_for_status()
		return response.json()
	except requests.RequestException as error:
		print("Could not get the data:", error)
		return None


def make_table(data, records_key):
	records = data[records_key] if records_key else data
	return pd.json_normalize(records, sep="_")


def tidy_data(df):
	df = df.rename(columns=RENAME)
	df = df[KEEP]
	return df.dropna(subset=MUST_HAVE)


def save_data(df, path):
	path.parent.mkdir(parents=True, exist_ok=True)
	df.to_csv(path, index=False)
	print(f"Saved {len(df)} rows to {path}")


def main():
	data = get_data(URL, PARAMS)
	if data is None:
		return

	table = make_table(data, RECORDS_KEY)
	tidy = tidy_data(table)
	print(tidy.head())
	save_data(tidy, RAW_FILE)


if __name__ == "__main__":
	main()