def test_index_route(client):
    response = client.get('/')
    assert response.status_code == 200
    assert b"CineMatch" in response.data

def test_recommend_route_no_title(client):
    response = client.get('/recommend')
    assert response.status_code == 400
    assert b"No title provided" in response.data

def test_recommend_route_with_title(client):
    # This assumes the model is built and has data. 
    # If not, it might return empty list but status 200.
    response = client.get('/recommend?title=Toy Story')
    assert response.status_code == 200
    assert isinstance(response.json, list)
