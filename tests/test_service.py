from app.services.recommendation_service import recommendation_service

def test_service_initialization():
    # Service should be initialized and have data loaded (if build script ran)
    assert recommendation_service.movies is not None
    assert recommendation_service.cosine_sim is not None

def test_get_recommendations_valid():
    # Assuming 'Toy Story' is in the dataset
    recs = recommendation_service.get_recommendations('Toy Story', n=5)
    assert isinstance(recs, list)
    if len(recs) > 0:
        assert 'title' in recs[0]
        assert 'genres' in recs[0]
        assert len(recs) <= 5

def test_get_recommendations_invalid():
    recs = recommendation_service.get_recommendations('NonExistentMovie12345')
    assert recs == []
