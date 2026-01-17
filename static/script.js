const searchInput = document.getElementById('pokemonSearch');
const resultsContainer = document.getElementById('results');
const loadingIndicator = document.getElementById('loading');

let debounceTimer;

searchInput.addEventListener('input', (e) => {
    clearTimeout(debounceTimer);
    const query = e.target.value.trim();

    if (query.length < 2) {
        resultsContainer.innerHTML = '';
        return;
    }

    debounceTimer = setTimeout(() => {
        performSearch(query);
    }, 300);
});

async function performSearch(query) {
    loadingIndicator.classList.remove('hidden');
    try {
        const response = await fetch(`/api/search?q=${encodeURIComponent(query)}`);
        const data = await response.json();
        displayResults(data);
    } catch (error) {
        console.error('Search error:', error);
    } finally {
        loadingIndicator.classList.add('hidden');
    }
}

function displayResults(data) {
    if (data.length === 0) {
        resultsContainer.innerHTML = '<p style="grid-column: 1/-1; text-align: center; color: #94a3b8;">No Pokémon found.</p>';
        return;
    }

    resultsContainer.innerHTML = data.map(pokemon => `
        <div class="card">
            <p class="id">#${pokemon.id.toString().padStart(3, '0')}</p>
            <img src="${pokemon.sprite_url}" alt="${pokemon.name}" onerror="this.src='https://raw.githubusercontent.com/PokeAPI/sprites/master/sprites/pokemon/0.png'">
            <h3>${pokemon.name}</h3>
            <div class="types">
                ${pokemon.types.split(', ').map(type => `<span class="type-badge">${type}</span>`).join('')}
            </div>
            <div class="stats">
                <div class="stat"><span>${pokemon.hp}</span>HP</div>
                <div class="stat"><span>${pokemon.attack}</span>ATK</div>
                <div class="stat"><span>${pokemon.defense}</span>DEF</div>
            </div>
        </div>
    `).join('');
}
