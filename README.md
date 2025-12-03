# CineMatch - Premium Movie Recommendation System

CineMatch is a sophisticated movie recommendation engine that combines Bollywood, South Indian, and International cinema. It uses Content-Based Filtering (Cosine Similarity) to suggest movies based on genres and origin.

![CineMatch UI](https://via.placeholder.com/800x400?text=CineMatch+UI+Preview)

## 🚀 Features
-   **Hybrid Database**: Integrates MovieLens, Bollywood, and South Indian movie datasets.
-   **AI-Powered**: Uses Scikit-Learn's Cosine Similarity on movie metadata (Genres + Origin).
-   **Instant Search**: Optimized performance with pre-computed similarity matrices.
-   **Modern UI**: Glassmorphism design with responsive grid layout.
-   **Production Ready**: Dockerized and configured for Gunicorn.

## 🛠️ Tech Stack
-   **Backend**: Python, Flask
-   **ML/Data**: Pandas, Scikit-Learn, Joblib
-   **Frontend**: HTML5, CSS3 (Variables, Flexbox/Grid), JavaScript (ES6+)
-   **Deployment**: Docker, Gunicorn

## 🏃‍♂️ Getting Started

### Prerequisites
-   Python 3.9+
-   pip

### Local Setup
1.  **Clone the repository**
    ```bash
    git clone https://github.com/yourusername/cinematch.git
    cd cinematch
    ```

2.  **Install dependencies**
    ```bash
    pip install -r requirements.txt
    ```

3.  **Build the Model** (Important!)
    This step processes the raw CSV data and creates the optimized model file.
    ```bash
    python scripts/build_model.py
    ```

4.  **Run the Application**
    ```bash
    python run.py
    ```
    Open [http://localhost:5000](http://localhost:5000) in your browser.

### 🐳 Docker Setup
1.  **Build the image**
    ```bash
    docker build -t cinematch .
    ```

2.  **Run the container**
    ```bash
    docker run -p 5000:5000 cinematch
    ```

## 🧪 Running Tests
Run the test suite to verify functionality:
```bash
python -m pytest
```

## 📂 Project Structure
```
├── app/
│   ├── services/       # Business logic (Recommendation Engine)
│   ├── static/         # CSS, JS, Images
│   ├── templates/      # HTML Templates
│   ├── routes.py       # API Endpoints
│   └── __init__.py     # App Factory
├── data/               # Raw CSV datasets
├── ml-latest-small/    # MovieLens dataset
├── scripts/            # Utility scripts (ETL, Build)
├── tests/              # Unit Tests
├── Dockerfile          # Container config
├── gunicorn_config.py  # Production server config
├── requirements.txt    # Python dependencies
└── run.py              # Entry point
```

## 📝 API Documentation
### `GET /recommend`
Get movie recommendations based on a title.

**Parameters:**
-   `title` (string): The name of the movie you like.

**Response:**
```json
[
  {
    "title": "Toy Story 2",
    "genres": "Adventure|Animation|Children|Comedy|Fantasy"
  },
  ...
]
```
