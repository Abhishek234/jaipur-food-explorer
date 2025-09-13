// Modern JavaScript for Jaipur Food Explorer
class FoodExplorer {
    constructor() {
        this.searchInput = document.getElementById('searchInput');
        this.searchBtn = document.getElementById('searchBtn');
        this.suggestions = document.getElementById('suggestions');
        this.suggestionsList = document.getElementById('suggestionsList');
        this.loadingState = document.getElementById('loadingState');
        this.resultsSection = document.getElementById('resultsSection');
        this.noResultsState = document.getElementById('noResultsState');
        this.foodGrid = document.getElementById('foodGrid');
        this.resultsTitle = document.getElementById('resultsTitle');
        this.resultsCount = document.getElementById('resultsCount');
        this.popularSearches = document.querySelectorAll('.popular-tag');
        
        this.searchTimeout = null;
        this.allData = [];
        
        this.init();
    }

    init() {
        this.setupEventListeners();
        this.loadInitialData();
    }

    setupEventListeners() {
        // Search input events
        this.searchInput.addEventListener('input', (e) => {
            this.handleSearchInput(e.target.value);
        });

        this.searchInput.addEventListener('keypress', (e) => {
            if (e.key === 'Enter') {
                this.performSearch(e.target.value);
            }
        });

        // Search button
        this.searchBtn.addEventListener('click', () => {
            this.performSearch(this.searchInput.value);
        });

        // Popular search tags
        this.popularSearches.forEach(tag => {
            tag.addEventListener('click', (e) => {
                const searchTerm = e.target.getAttribute('data-search');
                this.searchInput.value = searchTerm;
                this.performSearch(searchTerm);
            });
        });

        // Click outside to close suggestions
        document.addEventListener('click', (e) => {
            if (!e.target.closest('#suggestions') && !e.target.closest('#searchInput')) {
                this.hideSuggestions();
            }
        });
    }

    async loadInitialData() {
        try {
            const response = await fetch('/search?q=');
            const data = await response.json();
            this.allData = data.results || [];
        } catch (error) {
            console.error('Error loading initial data:', error);
        }
    }

    handleSearchInput(query) {
        if (query.length < 2) {
            this.hideSuggestions();
            return;
        }

        clearTimeout(this.searchTimeout);
        this.searchTimeout = setTimeout(() => {
            this.showSuggestions(query);
        }, 300);
    }

    showSuggestions(query) {
        const suggestions = this.getSuggestions(query);
        
        if (suggestions.length === 0) {
            this.hideSuggestions();
            return;
        }

        this.suggestionsList.innerHTML = suggestions.map(item => `
            <div class="suggestion-item p-3 hover:bg-gray-100 cursor-pointer rounded-lg transition-colors" 
                 data-search="${item}">
                <i class="fas fa-search text-gray-400 mr-3"></i>
                <span class="text-gray-800 font-medium">${item}</span>
            </div>
        `).join('');

        // Add click events to suggestions
        this.suggestionsList.querySelectorAll('.suggestion-item').forEach(item => {
            item.addEventListener('click', (e) => {
                const searchTerm = e.currentTarget.getAttribute('data-search');
                this.searchInput.value = searchTerm;
                this.performSearch(searchTerm);
            });
        });

        this.suggestions.classList.remove('hidden');
    }

    hideSuggestions() {
        this.suggestions.classList.add('hidden');
    }

    getSuggestions(query) {
        const queryLower = query.toLowerCase();
        const suggestions = new Set();
        
        this.allData.forEach(item => {
            const dishName = item.dish_name?.toLowerCase() || '';
            const restaurantName = item.restaurant_name?.toLowerCase() || '';
            const cuisineType = item.cuisine_type?.toLowerCase() || '';
            
            if (dishName.includes(queryLower)) {
                suggestions.add(item.dish_name);
            }
            if (restaurantName.includes(queryLower)) {
                suggestions.add(item.restaurant_name);
            }
            if (cuisineType.includes(queryLower)) {
                suggestions.add(item.cuisine_type);
            }
        });

        return Array.from(suggestions).slice(0, 5);
    }

    async performSearch(query) {
        if (!query.trim()) return;

        this.hideSuggestions();
        this.showLoading();
        this.hideAllSections();

        try {
            const response = await fetch(`/search?q=${encodeURIComponent(query)}`);
            const data = await response.json();
            
            this.hideLoading();
            
            if (data.results && data.results.length > 0) {
                this.showResults(data.results, query, data.count);
            } else {
                this.showNoResults(query);
            }
        } catch (error) {
            this.hideLoading();
            this.showError();
        }
    }

    showLoading() {
        this.loadingState.classList.remove('hidden');
    }

    hideLoading() {
        this.loadingState.classList.add('hidden');
    }

    hideAllSections() {
        this.resultsSection.classList.add('hidden');
        this.noResultsState.classList.add('hidden');
    }

    showResults(results, query, count) {
        this.resultsTitle.textContent = `Results for "${query}"`;
        this.resultsCount.textContent = `${count} delicious options found`;
        
        this.foodGrid.innerHTML = results.map((item, index) => 
            this.createFoodCard(item, index)
        ).join('');

        this.resultsSection.classList.remove('hidden');
        
        // Animate cards
        setTimeout(() => {
            this.foodGrid.querySelectorAll('.food-card').forEach((card, index) => {
                setTimeout(() => {
                    card.classList.add('slide-up');
                }, index * 100);
            });
        }, 100);
    }

    createFoodCard(item, index) {
        const rating = item.rating || 'N/A';
        const nearbyPlaces = item.nearby_places || '';
        const cuisineType = item.cuisine_type || '';
        
        return `
            <div class="food-card bg-white rounded-2xl shadow-lg overflow-hidden hover:shadow-2xl transition-all duration-300 transform hover:-translate-y-2">
                <div class="p-6">
                    <!-- Header -->
                    <div class="flex justify-between items-start mb-4">
                        <div class="flex-1">
                            <h3 class="text-xl font-bold text-gray-800 mb-1">${item.dish_name}</h3>
                            <p class="text-indigo-600 font-semibold">${item.restaurant_name}</p>
                        </div>
                        <div class="text-right">
                            <div class="flex items-center text-yellow-500 mb-1">
                                <i class="fas fa-star text-sm"></i>
                                <span class="ml-1 font-semibold">${rating}</span>
                            </div>
                            <div class="text-2xl font-bold text-green-600">${item.price}</div>
                        </div>
                    </div>

                    <!-- Location & Cuisine -->
                    <div class="mb-4">
                        <div class="flex items-center text-gray-600 mb-2">
                            <i class="fas fa-map-marker-alt text-red-500 mr-2"></i>
                            <span class="text-sm">${item.location}</span>
                        </div>
                        ${cuisineType ? `
                            <div class="flex items-center text-gray-600 mb-2">
                                <i class="fas fa-utensils text-orange-500 mr-2"></i>
                                <span class="text-sm">${cuisineType}</span>
                            </div>
                        ` : ''}
                        ${nearbyPlaces ? `
                            <div class="flex items-center text-gray-600">
                                <i class="fas fa-building text-blue-500 mr-2"></i>
                                <span class="text-sm">${nearbyPlaces}</span>
                            </div>
                        ` : ''}
                    </div>

                    <!-- Caption -->
                    <div class="mb-4">
                        <p class="text-gray-700 text-sm leading-relaxed">${item.caption}</p>
                    </div>

                    <!-- Action Buttons -->
                    <div class="flex justify-center">
                        <a href="${this.getGoogleMapsUrl(item.location, item.restaurant_name)}" 
                           target="_blank" 
                           rel="noopener noreferrer"
                           class="w-full bg-green-600 hover:bg-green-700 text-white py-2 px-4 rounded-lg font-semibold transition-colors duration-200 flex items-center justify-center">
                            <i class="fas fa-directions mr-2"></i>
                            Get Directions
                        </a>
                    </div>
                </div>
            </div>
        `;
    }

    showNoResults(query) {
        this.noResultsState.classList.remove('hidden');
    }

    showError() {
        this.noResultsState.classList.remove('hidden');
        const errorElement = this.noResultsState.querySelector('h3');
        errorElement.textContent = 'Oops! Something went wrong';
        const errorDesc = this.noResultsState.querySelector('p');
        errorDesc.textContent = 'We encountered an error while searching. Please try again.';
    }

    getGoogleMapsUrl(location, restaurantName) {
        // Clean up the location and restaurant name for better Google Maps search
        const cleanLocation = location.replace(/[^\w\s]/gi, '').trim();
        const cleanRestaurant = restaurantName.replace(/[^\w\s]/gi, '').trim();
        
        // Create a search query that includes both restaurant name and location
        const searchQuery = `${cleanRestaurant} ${cleanLocation} Jaipur`;
        
        // Encode the query for URL
        const encodedQuery = encodeURIComponent(searchQuery);
        
        // Return Google Maps search URL
        return `https://www.google.com/maps/search/?api=1&query=${encodedQuery}`;
    }
}

// Initialize the app when DOM is loaded
document.addEventListener('DOMContentLoaded', () => {
    new FoodExplorer();
});

// Add some fun interactions
document.addEventListener('DOMContentLoaded', () => {
    // Add hover effects to popular tags
    const popularTags = document.querySelectorAll('.popular-tag');
    popularTags.forEach(tag => {
        tag.addEventListener('mouseenter', () => {
            tag.style.transform = 'scale(1.05)';
        });
        tag.addEventListener('mouseleave', () => {
            tag.style.transform = 'scale(1)';
        });
    });

    // Add search input focus effects
    const searchInput = document.getElementById('searchInput');
    searchInput.addEventListener('focus', () => {
        searchInput.parentElement.style.transform = 'scale(1.02)';
    });
    searchInput.addEventListener('blur', () => {
        searchInput.parentElement.style.transform = 'scale(1)';
    });
});