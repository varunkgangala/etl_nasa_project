import json
from pathlib import Path
from datetime import datetime
import requests
from imageio import imread
from imageio import imwrite
from imageio import imsave

DATA_DIR=Path(__file__).resolve().parents[1]/"data"/"raw"
DATA_DIR.mkdir(parents=True,exist_ok=True)
def extract():
    url="https://api.nasa.gov/planetary/apod"
    params={
        "api_key":"E5aL2Iqw4hmTK6F8JXqoI9wvljGcYnWCg6oETNzm",
        "date":datetime.now().strftime('%Y-%m-%d'),
        "hd":True
            }
    resp = requests.get(url, params=params)
    resp.raise_for_status()
    data = resp.json()

    filename = DATA_DIR / f"nasa_apod_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
    filename.write_text(json.dumps(data, indent=2))

    print(f"Extracted NASA data saved to: {filename}")
    return data


    
if __name__=="__main__":
    extract()