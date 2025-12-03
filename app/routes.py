from flask import Blueprint, render_template, request, jsonify
from app.services.recommendation_service import recommendation_service

main_bp = Blueprint('main', __name__)

@main_bp.route('/')
def index():
    return render_template('index.html')

@main_bp.route('/recommend', methods=['GET'])
def recommend():
    title = request.args.get('title', '')
    if not title:
        return jsonify({'error': 'No title provided'}), 400
    
    recommendations = recommendation_service.get_recommendations(title)
    return jsonify(recommendations)
