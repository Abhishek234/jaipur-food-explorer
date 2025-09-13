#!/usr/bin/env python3
"""
Enhanced Jaipur Food Search App with Real API Integration
Supports Zomato API and web scraping for real-time data
"""

import os
import csv
import requests
import json
import time
from datetime import datetime, timedelta
from flask import Flask, render_template, request, jsonify
from typing import Dict, List, Optional

app = Flask(__name__)

class RealTimeFoodSearch:
    def __init__(self):
        """Initialize the enhanced food search engine"""
        self.data = []
        self.cache = {}
        self.cache_duration = 3600  # 1 hour cache
        self.zomato_api_key = os.getenv('ZOMATO_API_KEY')
        self.load_data()
    
    def load_data(self):
        """Load CSV data as fallback"""
        try:
            csv_path = os.path.join(os.path.dirname(__file__), 'jaipur_food.csv')
            with open(csv_path, 'r', encoding='utf-8') as file:
                reader = csv.DictReader(file)
                self.data = list(reader)
            print(f"Loaded {len(self.data)} fallback food items from CSV")
        except Exception as e:
            print(f"Error loading CSV: {e}")
            self.data = []
    
    def get_zomato_data(self, query: str, location: str = "Jaipur") -> List[Dict]:
        """Fetch data from Zomato API"""
        if not self.zomato_api_key:
            return []
        
        try:
            headers = {
                'user-key': self.zomato_api_key,
                'Accept': 'application/json'
            }
            
            # Search for restaurants
            search_url = "https://developers.zomato.com/api/v2.1/search"
            params = {
                'q': query,
                'entity_id': 1,  # Jaipur city ID
                'entity_type': 'city',
                'count': 5
            }
            
            response = requests.get(search_url, headers=headers, params=params, timeout=10)
            
            if response.status_code == 200:
                data = response.json()
                restaurants = []
                
                for restaurant in data.get('restaurants', []):
                    rest_data = restaurant['restaurant']
                    restaurants.append({
                        'restaurant_name': rest_data['name'],
                        'dish_name': query.title(),
                        'location': rest_data['location']['locality'],
                        'price': f"₹{rest_data.get('average_cost_for_two', 'N/A')}",
                        'instagram_reel_link': f"https://zomato.com/jaipur/{rest_data['name'].lower().replace(' ', '-')}",
                        'caption': f"Real-time data from Zomato - {rest_data['cuisines']}",
                        'rating': rest_data.get('user_rating', {}).get('aggregate_rating', 'N/A'),
                        'source': 'zomato'
                    })
                
                return restaurants
                
        except Exception as e:
            print(f"Zomato API error: {e}")
        
        return []
    
    def get_swiggy_data(self, query: str) -> List[Dict]:
        """Fetch data from Swiggy (web scraping approach)"""
        try:
            # This is a placeholder - actual implementation would require
            # careful web scraping with proper headers and rate limiting
            headers = {
                'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36'
            }
            
            # Note: This is just a template - actual implementation needs
            # to comply with Swiggy's terms of service
            return []
            
        except Exception as e:
            print(f"Swiggy data error: {e}")
        
        return []
    
    def search_food(self, query: str, use_real_data: bool = True) -> List[Dict]:
        """
        Enhanced search with real-time data integration
        
        Args:
            query: Search term
            use_real_data: Whether to use real APIs or fallback to CSV
            
        Returns:
            List of matching food items
        """
        if not query:
            return []
        
        query_lower = query.lower().strip()
        
        # Check cache first
        cache_key = f"{query_lower}_{use_real_data}"
        if cache_key in self.cache:
            cached_data, timestamp = self.cache[cache_key]
            if time.time() - timestamp < self.cache_duration:
                return cached_data
        
        results = []
        
        # Try real-time data first
        if use_real_data:
            # Try Zomato API
            zomato_results = self.get_zomato_data(query)
            results.extend(zomato_results)
            
            # Try Swiggy data (if available)
            swiggy_results = self.get_swiggy_data(query)
            results.extend(swiggy_results)
        
        # Fallback to CSV data if no real data or if requested
        if not results or not use_real_data:
            for item in self.data:
                dish_name = item.get('dish_name', '').lower()
                caption = item.get('caption', '').lower()
                
                if query_lower in dish_name or query_lower in caption:
                    item['source'] = 'csv'
                    results.append(item)
                    
                    if len(results) >= 5:
                        break
        
        # Cache results
        self.cache[cache_key] = (results, time.time())
        
        return results[:5]  # Limit to top 5 results

# Initialize search engine
food_search = RealTimeFoodSearch()

@app.route('/')
def index():
    """Serve the main page"""
    return render_template('index.html')

@app.route('/search')
def search():
    """
    Enhanced search endpoint with real-time data support
    
    Query parameters:
        q: Search query string
        real_data: Use real APIs (true/false, default: true)
    """
    start_time = time.time()
    
    # Get query parameters
    query = request.args.get('q', '').strip()
    use_real_data = request.args.get('real_data', 'true').lower() == 'true'
    
    if not query:
        return jsonify({
            'error': 'No search query provided',
            'results': [],
            'query_time': 0
        }), 400
    
    # Perform search
    results = food_search.search_food(query, use_real_data)
    
    # Calculate query time
    query_time = round((time.time() - start_time) * 1000, 2)
    
    # Prepare response
    response = {
        'query': query,
        'results': results,
        'count': len(results),
        'query_time': query_time,
        'data_source': 'real-time' if use_real_data else 'csv',
        'timestamp': datetime.now().isoformat()
    }
    
    return jsonify(response)

@app.route('/health')
def health():
    """Enhanced health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'data_loaded': len(food_search.data) > 0,
        'total_items': len(food_search.data),
        'zomato_api_available': bool(food_search.zomato_api_key),
        'cache_size': len(food_search.cache),
        'timestamp': datetime.now().isoformat()
    })

@app.route('/api/status')
def api_status():
    """API status and configuration"""
    return jsonify({
        'zomato_api': {
            'available': bool(food_search.zomato_api_key),
            'configured': bool(food_search.zomato_api_key)
        },
        'swiggy_api': {
            'available': False,
            'note': 'No public API available'
        },
        'fallback_data': {
            'csv_items': len(food_search.data),
            'available': len(food_search.data) > 0
        }
    })

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=True)
