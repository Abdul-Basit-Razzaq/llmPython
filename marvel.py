# # # # import requests
# # # # import hashlib
# # # # import time
# # # # import json
# # # #
# # # # public_key = "1602523ad01c416d725d69dd16fe340d".strip()
# # # # private_key = "28ec3df7b65fd07679fe33c742d08c928f5b01b5".strip()
# # # #
# # # # ts = str(int(time.time()))
# # # # to_hash = ts + private_key + public_key
# # # # hash_value = hashlib.md5(to_hash.encode()).hexdigest()
# # # #
# # # # # Correct Marvel Comics API endpoint
# # # # url = "https://gateway.marvel.com/v1/public/comics"
# # # #
# # # # params = {
# # # #     "ts": ts,
# # # #     "apikey": public_key,
# # # #     "hash": hash_value,
# # # #     "limit": 20,
# # # #     "offset": 0
# # # # }
# # # #
# # # # response = requests.get(url, params=params)
# # # #
# # # # if response.status_code == 200:
# # # #     data = response.json()
# # # #     with open("marvel_comics.json", "w", encoding="utf-8") as f:
# # # #         json.dump(data, f, indent=4)
# # # #     print("Data saved to marvel_comics.json")
# # # # else:
# # # #     print("Failed to fetch data:", response.status_code, response.text)
# # #
# # #
# # # import csv
# # # import json
# # #
# # # def csv_to_json(csv_file, json_file):
# # #     data = []
# # #     with open(csv_file, mode='r', encoding='utf-8') as file:
# # #         csv_reader = csv.DictReader(file)
# # #         for row in csv_reader:
# # #             data.append(row)  # Each row is a dict
# # #
# # #     with open(json_file, 'w', encoding='utf-8') as file:
# # #         json.dump(data, file, indent=4)
# # #
# # # # Example usage:
# # # csv_to_json('data.csv', 'data.json')
# # import json
# #
# # # Input and output file paths
# # input_file = "data.json"  # Your original JSON file
# # output_file = "clean_comics.json"  # File to store cleaned data
# #
# #
# # def remove_duplicates(input_file, output_file):
# #     # Load the JSON data
# #     with open(input_file, "r", encoding="utf-8") as f:
# #         data = json.load(f)
# #
# #     # Ensure the data is a list of dictionaries
# #     if not isinstance(data, list):
# #         raise ValueError("JSON file must contain a list of objects")
# #
# #     # Use a set to track seen entries and a list to store unique items
# #     seen = set()
# #     unique_data = []
# #
# #     for item in data:
# #         # Create a tuple of values that uniquely identify the entry (e.g., comic_name + issue_title)
# #         identifier = (item.get("comic_name"), item.get("issue_title"))
# #
# #         if identifier not in seen:
# #             seen.add(identifier)
# #             unique_data.append(item)
# #
# #     # Save the cleaned, deduplicated data
# #     with open(output_file, "w", encoding="utf-8") as f:
# #         json.dump(unique_data, f, indent=4, ensure_ascii=False)
# #
# #     print(f"Cleaned data saved to {output_file}, total records: {len(unique_data)}")
# #
# #
# # # Run the function
# # remove_duplicates(input_file, output_file)
#
# import json
# import os
# from datetime import datetime
#
# def create_json_snapshot(data_file, snapshot_dir='snapshots'):
#     """
#     Create a JSON snapshot of the given data file.
#
#     Args:
#         data_file (str): Path to the JSON file containing your collection data.
#         snapshot_dir (str): Directory to store snapshots.
#
#     Returns:
#         str: Path of the created snapshot file.
#     """
#     # Read the original data file
#     with open(data_file, 'r', encoding='utf-8') as f:
#         data = json.load(f)
#
#     # Ensure snapshot directory exists
#     os.makedirs(snapshot_dir, exist_ok=True)
#
#     # Create a timestamp-based snapshot filename
#     timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
#     snapshot_file = os.path.join(snapshot_dir, f"snapshot_{timestamp}.json")
#
#     # Write snapshot
#     with open(snapshot_file, 'w', encoding='utf-8') as f:
#         json.dump(data, f, indent=4)
#
#     print(f"Snapshot created: {snapshot_file}")
#     return snapshot_file
#
# # Example usage
# # Replace 'data.json' with your Marvel collection data file
# create_json_snapshot('data.json')
