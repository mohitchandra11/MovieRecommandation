document.addEventListener('DOMContentLoaded', () => {
    const input = document.getElementById('movieInput');
    const searchBtn = document.getElementById('searchBtn');
    const resultsDiv = document.getElementById('results');
    const loadingDiv = document.getElementById('loading');

    async function searchMovies() {
        const query = input.value.trim();
        if (!query) return;

        // Clear previous results and show loading
        resultsDiv.innerHTML = '';
        loadingDiv.classList.remove('hidden');

        try {
            const response = await fetch(`/recommend?title=${encodeURIComponent(query)}`);
            const data = await response.json();

            loadingDiv.classList.add('hidden');

            if (response.ok) {
                if (data.length === 0) {
                    resultsDiv.innerHTML = '<p style="text-align:center; grid-column: 1/-1; color: var(--text-secondary);">No recommendations found. Try another movie!</p>';
                    return;
                }

                data.forEach((movie, index) => {
                    const card = document.createElement('div');
                    card.className = 'movie-card';
                    card.style.animationDelay = `${index * 0.1}s`; // Staggered animation
                    
                    card.innerHTML = `
                        <div class="movie-title">${movie.title}</div>
                        <div class="movie-genres">${movie.genres.replace(/\|/g, ', ')}</div>
                    `;
                    resultsDiv.appendChild(card);
                });
            } else {
                resultsDiv.innerHTML = `<p style="text-align:center; grid-column: 1/-1; color: #ff6b6b;">${data.error || 'Something went wrong'}</p>`;
            }
        } catch (error) {
            console.error('Error:', error);
            loadingDiv.classList.add('hidden');
            resultsDiv.innerHTML = '<p style="text-align:center; grid-column: 1/-1; color: #ff6b6b;">Failed to fetch recommendations.</p>';
        }
    }

    searchBtn.addEventListener('click', searchMovies);

    input.addEventListener('keypress', (e) => {
        if (e.key === 'Enter') {
            searchMovies();
        }
    });
});
