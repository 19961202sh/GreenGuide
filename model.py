import pandas as pd
from sklearn.preprocessing import OneHotEncoder
from sklearn.metrics.pairwise import cosine_similarity

class PlantRecommender:
    def __init__(self, csv_path):
        # ------------------- SAFE CSV LOADING -------------------
        try:
            self.df = pd.read_csv(csv_path, encoding="utf-8")
        except UnicodeDecodeError:
            self.df = pd.read_csv(csv_path, encoding="latin-1")  # fallback for Windows CSVs

        # Fill missing values
        self.df.fillna("", inplace=True)

        # Remove leading/trailing spaces in column names
        self.df.columns = [col.strip() for col in self.df.columns]

        # ------------------- FEATURES -------------------
        # Ensure all expected columns exist
        expected_features = ["Growth", "Soil", "Sunlight", "Watering", "Fertilization Type"]
        for feat in expected_features:
            if feat not in self.df.columns:
                self.df[feat] = ""  # add empty column if missing

        self.features = expected_features

        # ------------------- ENCODING -------------------
        self.encoder = OneHotEncoder()
        self.feature_matrix = self.encoder.fit_transform(self.df[self.features])

        # ------------------- SIMILARITY MATRIX -------------------
        self.similarity_matrix = cosine_similarity(self.feature_matrix)

    # ------------------- RECOMMENDATION -------------------
    def recommend(self, plant_index, top_n=5):
        similarity_scores = list(enumerate(self.similarity_matrix[plant_index]))
        similarity_scores = sorted(similarity_scores, key=lambda x: x[1], reverse=True)
        top_items = similarity_scores[1 : top_n + 1]  # skip self

        recommended = []
        for item in top_items:
            index = item[0]
            recommended.append(self.df.iloc[index])
        return recommended
