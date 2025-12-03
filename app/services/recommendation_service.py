import joblib
import os
import pandas as pd

class RecommendationService:
    def __init__(self):
        self.movies = None
        self.cosine_sim = None
        self.load_model()

    def load_model(self):
        # Model path relative to this file
        # app/services/recommendation_service.py -> app/model_data.pkl
        model_path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'model_data.pkl')
        
        if not os.path.exists(model_path):
            print(f"CRITICAL ERROR: Model file not found at {model_path}")
            print("Please run 'python scripts/build_model.py' to generate the model.")
            # Initialize empty to prevent crash, but app won't work
            self.movies = pd.DataFrame(columns=['title', 'genres'])
            self.cosine_sim = []
            return
            
        print(f"Loading pre-computed model from {model_path}...")
        try:
            data = joblib.load(model_path)
            self.movies = data['movies']
            self.cosine_sim = data['cosine_sim']
            print("Model loaded successfully.")
        except Exception as e:
            print(f"Error loading model: {e}")
            self.movies = pd.DataFrame(columns=['title', 'genres'])
            self.cosine_sim = []

    def get_recommendations(self, movie_title, n=10):
        try:
            if self.movies is None or self.movies.empty:
                return []

            # Simple case-insensitive search
            matches = self.movies[self.movies['title'].str.contains(movie_title, case=False, na=False)]
            if matches.empty:
                return []
            
            idx = matches.index[0]
            
            # Check if index is within bounds of cosine_sim
            if idx >= len(self.cosine_sim):
                return []

            sim_scores = list(enumerate(self.cosine_sim[idx]))
            sim_scores = sorted(sim_scores, key=lambda x: x[1], reverse=True)
            
            # Filter out the query movie itself by index
            sim_scores = [x for x in sim_scores if x[0] != idx]
            
            # Get top N
            sim_scores = sim_scores[:n]
            
            movie_indices = [i[0] for i in sim_scores]
            
            # Return list of dictionaries with title and genres
            recommendations = self.movies.iloc[movie_indices][['title', 'genres']].to_dict('records')
            
            return recommendations
        except Exception as e:
            print(f"Error getting recommendations: {e}")
            return []

# Singleton instance
recommendation_service = RecommendationService()
