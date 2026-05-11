// On utilise les ports définis dans docker-compose
const BOOKS_API = "http://localhost:8001/books";
const RECO_API = "http://localhost:8004/recommendations";

// Charger les livres au démarrage
async function loadBooks() {
    try {
        const response = await fetch(BOOKS_API);
        const books = await response.json();
        const list = document.getElementById('books-list');
        list.innerHTML = books.map(book => `
            <div class="col-md-6 mb-3">
                <div class="card h-100 shadow-sm">
                    <div class="card-body">
                        <h6 class="card-title">${book.title}</h6>
                        <p class="card-text text-muted small">Auteur: ${book.author}</p>
                        <span class="badge bg-primary">ISBN: ${book.isbn}</span>
                    </div>
                </div>
            </div>
        `).join('');
    } catch (error) {
        console.error("Erreur lors du chargement des livres", error);
    }
}

// Charger les recommandations pour un utilisateur
async function fetchRecommendations() {
    const userId = document.getElementById('user-id-input').value;
    if (!userId) return alert("Veuillez entrer un ID utilisateur");

    const list = document.getElementById('reco-list');
    list.innerHTML = '<li class="list-group-item">Chargement...</li>';

    try {
        const response = await fetch(`${RECO_API}/${userId}`);
        const data = await response.json();
        list.innerHTML = data.recommendations.map(title => `
            <li class="list-group-item small">📖 ${title}</li>
        `).join('') || '<li class="list-group-item">Aucune recommandation</li>';
    } catch (error) {
        list.innerHTML = '<li class="list-group-item text-danger">Erreur API</li>';
    }
}

window.onload = loadBooks;