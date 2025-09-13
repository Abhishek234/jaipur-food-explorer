#!/usr/bin/env python3
"""
Jaipur Food Search App - Flask Backend
Search for Jaipur food spots by dish name
"""

import os
import csv
from flask import Flask, render_template, request, jsonify
import time

app = Flask(__name__)

class JaipurFoodSearch:
    def __init__(self):
        """Initialize the food search engine"""
        self.data = []
        self.load_data()
    
    def load_data(self):
        """Load CSV data into list of dictionaries"""
        try:
            csv_path = os.path.join(os.path.dirname(__file__), 'jaipur_food.csv')
            with open(csv_path, 'r', encoding='utf-8') as file:
                reader = csv.DictReader(file)
                self.data = list(reader)
            print(f"Loaded {len(self.data)} food items from CSV")
        except Exception as e:
            print(f"Error loading CSV: {e}")
            self.data = []
    
    def search_food(self, query):
        """
        Search for food items based on query with improved accuracy
        
        Args:
            query: Search term (dish name or keyword)
            
        Returns:
            List of matching food items with nearby places
        """
        if not self.data or not query:
            return []
        
        # Convert query to lowercase for case-insensitive search
        query_lower = query.lower().strip()
        results = []
        
        # Define search priorities - exact matches first, then partial matches
        exact_matches = []
        partial_matches = []
        
        for item in self.data:
            dish_name = item.get('dish_name', '').lower()
            caption = item.get('caption', '').lower()
            cuisine_type = item.get('cuisine_type', '').lower()
            restaurant_name = item.get('restaurant_name', '').lower()
            
            # Check for exact matches in dish name (highest priority)
            if query_lower == dish_name:
                item['nearby_places'] = item.get('nearby_places', '')
                item['cuisine_type'] = item.get('cuisine_type', '')
                item['rating'] = item.get('rating', 'N/A')
                item['instagram_reel_link'] = ''  # No Instagram links
                exact_matches.append(item)
            
            # Check for dish name starts with query
            elif dish_name.startswith(query_lower):
                item['nearby_places'] = item.get('nearby_places', '')
                item['cuisine_type'] = item.get('cuisine_type', '')
                item['rating'] = item.get('rating', 'N/A')
                item['instagram_reel_link'] = ''  # No Instagram links
                partial_matches.append(item)
            
            # Check for dish name contains query (but not too broad)
            elif query_lower in dish_name and len(query_lower) >= 3:
                item['nearby_places'] = item.get('nearby_places', '')
                item['cuisine_type'] = item.get('cuisine_type', '')
                item['rating'] = item.get('rating', 'N/A')
                item['instagram_reel_link'] = ''  # No Instagram links
                partial_matches.append(item)
            
            # Check for restaurant name matches (only for specific restaurant searches)
            elif query_lower in restaurant_name and len(query_lower) >= 4:
                item['nearby_places'] = item.get('nearby_places', '')
                item['cuisine_type'] = item.get('cuisine_type', '')
                item['rating'] = item.get('rating', 'N/A')
                item['instagram_reel_link'] = ''  # No Instagram links
                partial_matches.append(item)
        
        # Combine results: exact matches first, then partial matches
        results = exact_matches + partial_matches
        
        # Limit to top 5 results
        return results[:5]

# Initialize search engine
food_search = JaipurFoodSearch()

@app.route('/')
def index():
    """Serve the main page"""
    return render_template('index.html')

@app.route('/search')
def search():
    """
    Search endpoint for food items
    
    Query parameters:
        q: Search query string
    """
    start_time = time.time()
    
    # Get query parameter
    query = request.args.get('q', '').strip()
    
    if not query:
        return jsonify({
            'error': 'No search query provided',
            'results': [],
            'query_time': 0
        }), 400
    
    # Perform search
    results = food_search.search_food(query)
    
    # Calculate query time
    query_time = round((time.time() - start_time) * 1000, 2)  # Convert to milliseconds
    
    # Prepare response
    response = {
        'query': query,
        'results': results,
        'count': len(results),
        'query_time': query_time
    }
    
    return jsonify(response)

@app.route('/health')
def health():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'data_loaded': len(food_search.data) > 0,
        'total_items': len(food_search.data)
    })

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    debug_mode = os.environ.get('FLASK_ENV') != 'production'
    app.run(host='0.0.0.0', port=port, debug=debug_mode)
