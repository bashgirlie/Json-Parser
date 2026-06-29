#!/usr/bin/env python3

import argparse
import json
import os
import sys

def open_json_file(file_path):
    """
    Opens a JSON file and returns the data as a Python object.
    Args:
        file_path (str): The path to the JSON file.
    """
    with open(file_path, "r", encoding="utf-8") as f:
        return json.load(f)

def parse_json_data(jsondata, query):
    """
    Recursively searches for a query in the JSON data and returns the corresponding value if found.
    Args:
        jsondata (str): The JSON data as a string.
        query (str): The query to search for in the JSON data.
    """
    if isinstance(jsondata, dict):
        if query in jsondata:
            yield jsondata[query]
        for value in jsondata.values():
            yield from parse_json_data(value, query)
    elif isinstance(jsondata, list):
        for item in jsondata:
            yield from parse_json_data(item, query)
    

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Parse a JSON file.")
    parser.add_argument("-f", "--file", required=True, type=str, help="Path to the JSON file.")
    parser.add_argument("-q", "--query", required=False, type=str, help="Query to search for in the JSON data.")    
    args = parser.parse_args()

    if not os.path.isfile(args.file):
        print(f"Error: File '{args.file}' does not exist.")
        sys.exit(1)

    try:
        data = open_json_file(args.file)
        print("Parsed JSON data:")
        if args.query:
            try:
                result = list(parse_json_data(data, args.query))
                print(result)
            except KeyError as e:
                print(e)
                sys.exit(1)
        else:
            print(json.dumps(data, indent=4))
    except json.JSONDecodeError as e:
        print(f"Error parsing JSON file: {e}")
        sys.exit(1)
