import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import re
import os
import joblib
import sys

def build_model():
    print("Starting model build process...")
    
    # Define paths relative to this script
    # Script is in /scripts, so we go up one level to root
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    
    # Input paths
    ml_path = os.path.join(base_dir, 'ml-latest-small', 'movies.csv')
    bolly_path = os.path.join(base_dir, 'data', 'bollywood.csv')
    south_path = os.path.join(base_dir, 'data', 'south_indian_movies.csv')
    
    # Output path (inside app folder so it's included in package)
    output_file = os.path.join(base_dir, 'app', 'model_data.pkl')

    print("Loading data...")
    # 1. MovieLens Data
    try:
        ml_movies = pd.read_csv(ml_path)
        ml_movies = ml_movies[['title', 'genres']]
        ml_movies['origin'] = 'International'
    except Exception as e:
        print(f"Error loading MovieLens data: {e}")
        ml_movies = pd.DataFrame(columns=['title', 'genres', 'origin'])
    
    # 2. Bollywood Data
    try:
        bolly_movies = pd.read_csv(bolly_path)
        bolly_movies = bolly_movies.rename(columns={'movie_name': 'title', 'genre': 'genres'})
        bolly_movies = bolly_movies[['title', 'genres']]
        bolly_movies['origin'] = 'Bollywood'
        # Convert comma separated genres to pipe separated
        bolly_movies['genres'] = bolly_movies['genres'].str.replace(', ', '|')
    except Exception as e:
        print(f"Warning: Could not load Bollywood data: {e}")
        bolly_movies = pd.DataFrame(columns=['title', 'genres', 'origin'])

    # 3. South Indian Data
    try:
        south_movies = pd.read_csv(south_path)
        south_movies = south_movies.rename(columns={'Title': 'title', 'Genre': 'genres'})
        south_movies = south_movies[['title', 'genres']]
        south_movies['origin'] = 'South'
    except Exception as e:
        print(f"Warning: Could not load South Indian data: {e}")
        south_movies = pd.DataFrame(columns=['title', 'genres', 'origin'])

    # Merge all - Prioritize Indian movies
    print("Merging and cleaning data...")
    all_movies = pd.concat([bolly_movies, south_movies, ml_movies], ignore_index=True)
    
    # Clean titles for deduplication (remove year in parenthesis)
    all_movies['clean_title'] = all_movies['title'].apply(lambda x: re.sub(r'\s*\(\d{4}\)', '', str(x)).strip().lower())
    
    # Deduplicate based on clean_title, keeping the first occurrence
    all_movies = all_movies.drop_duplicates(subset=['clean_title'], keep='first').reset_index(drop=True)
    
    # Preprocessing
    all_movies['genres'] = all_movies['genres'].fillna('')
    all_movies['origin'] = all_movies['origin'].fillna('')
    
    # Create soup
    all_movies['soup'] = all_movies['genres'].apply(lambda x: str(x).replace('|', ' ').replace(',', ' ')) + ' ' + all_movies['origin'] + ' ' + all_movies['origin'] + ' ' + all_movies['origin']
    
    print("Computing similarity matrix...")
    cv = CountVectorizer()
    count_matrix = cv.fit_transform(all_movies['soup'])
    # Convert to float32 to save memory
    count_matrix = count_matrix.astype('float32')
    cosine_sim = cosine_similarity(count_matrix)

    # Save to file
    print(f"Saving model to {output_file}...")
    model_data = {
        'movies': all_movies,
        'cosine_sim': cosine_sim
    }
    
    # Create app directory if it doesn't exist (though it should)
    os.makedirs(os.path.dirname(output_file), exist_ok=True)
    
    joblib.dump(model_data, output_file)
    print("Model built successfully!")

if __name__ == "__main__":
    build_model()
