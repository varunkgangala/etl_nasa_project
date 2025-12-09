import glob
import os
import json
import pandas as pd

def transform():
    os.makedirs("../data/staged", exist_ok=True)

    # Get newest raw file
    files = glob.glob("../data/raw/nasa_*.json")
    if not files:
        raise FileNotFoundError("No raw NASA JSON files found.")
    latest_file = sorted(files)[-1]

    # Load JSON
    with open(latest_file) as f:
        data = json.load(f)

    # Build DataFrame (wrap dict in list)
    df = pd.DataFrame([{
        "date": data.get("date"),
        "explanation": data.get("explanation"),
        "hdurl": data.get("hdurl"),
        "media_type": data.get("media_type"),
        "service_version": data.get("service_version"),
        "title": data.get("title"),
        "url": data.get("url"),
        "extracted_at": pd.Timestamp.now()
    }])

    # Save
    output_path = '../data/staged/nasa_apod.csv'
    df.to_csv(output_path, sep=",", index=False)

    print(f"Transformed data saved to: {output_path}")
    return df


if __name__ == "__main__":
    transform()