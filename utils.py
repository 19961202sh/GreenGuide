import pandas as pd
import requests

def load_plants(csv_path):
    df = pd.read_csv(csv_path)
    df.fillna("", inplace=True)
    return df


def get_plant_image(plant_name, api_key):
    url = f"https://pixabay.com/api/?key={api_key}&q={plant_name}+plant&image_type=photo"
    response = requests.get(url).json()
    if response["hits"]:
        return response["hits"][0]["largeImageURL"]
    return None
