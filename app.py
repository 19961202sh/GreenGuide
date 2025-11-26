import streamlit as st
from model import PlantRecommender
from utils import load_plants, get_plant_image
import pandas as pd

# ---------------- CONFIG -----------------
API_KEY = "53423889-65e5899411d15e4f3c561a7f6"  # replace with your own key if needed
CSV_PATH = "data/plants.csv"

st.set_page_config(page_title="Plant Recommendation System", layout="wide")

# ---------------- LOAD DATA -----------------
# Fix encoding issues
def safe_load_plants(csv_path):
    try:
        df = pd.read_csv(csv_path, encoding="utf-8")
    except UnicodeDecodeError:
        df = pd.read_csv(csv_path, encoding="latin-1")  # fallback
    return df

df = safe_load_plants(CSV_PATH)

# Check and fix column name typos
df.columns = [col.strip() for col in df.columns]  # remove leading/trailing spaces
if "Plant Name" not in df.columns:
    if "Plant Name" in df.columns:
        df.rename(columns={"Plant Name": "Plant Name"}, inplace=True)
    else:
        st.error("CSV must have a column named 'Plant Name' or 'Plant Name'")
        st.stop()

model = PlantRecommender(CSV_PATH)

st.title("🌿 Plant Recommendation System with Images")
st.write("Select a plant to get similar plant recommendations!")

# ---------------- SELECT PLANT -----------------
plant_names = df["Plant Name"].tolist()
selected_plant = st.selectbox("Choose a plant:", plant_names)

# ---------------- RECOMMEND -----------------
if st.button("Find Similar Plants"):
    plant_index = df[df["Plant Name"] == selected_plant].index[0]
    recommendations = model.recommend(plant_index, top_n=5)

    st.subheader("Top Recommendations:")
    for i, plant in enumerate(recommendations):
        st.write(f"### Recommendation {i+1}")
        col1, col2 = st.columns([1, 2])
        with col1:
            # get image safely
            image_url = get_plant_image(plant["Plant Name"], API_KEY)
            if image_url:
                st.image(image_url, use_column_width=True)
            else:
                st.image("https://via.placeholder.com/150?text=No+Image")  # fallback image
        with col2:
            st.write(f"**Name**: {plant['Plant Name']}")
            st.write(f"**Growth**: {plant.get('Growth','N/A')}")
            st.write(f"**Soil**: {plant.get('Soil','N/A')}")
            st.write(f"**Sunlight**: {plant.get('Sunlight','N/A')}")
            st.write(f"**Watering**: {plant.get('Watering','N/A')}")
            st.write(f"**Fertilization Type**: {plant.get('Fertilization Type','N/A')}")
        st.write("---")
