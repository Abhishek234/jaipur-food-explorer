#!/usr/bin/env python3
"""
Data Updater for Dishtok
Updates CSV data with real-time information from APIs
"""

import os
import csv
import requests
import json
import time
from datetime import datetime
from typing import List, Dict

class DataUpdater:
    def __init__(self):
        self.zomato_api_key = os.getenv('ZOMATO_API_KEY')
        self.csv_path = os.path.join(os.path.dirname(__file__), 'jaipur_food.csv')
        self.backup_path = os.path.join(os.path.dirname(__file__), 'jaipur_food_backup.csv')
    
    def backup_current_data(self):
        """Create backup of current CSV data"""
        try:
            with open(self.csv_path, 'r', encoding='utf-8') as source:
                with open(self.backup_path, 'w', encoding='utf-8') as backup:
                    backup.write(source.read())
            print(f"Backup created: {self.backup_path}")
        except Exception as e:
            print(f"Backup failed: {e}")
    
    def fetch_zomato_restaurants(self, city_id: int = 1) -> List[Dict]:
        """Fetch restaurant data from Zomato API"""
        if not self.zomato_api_key:
            print("Zomato API key not configured")
            return []
        
        try:
            headers = {
                'user-key': self.zomato_api_key,
                'Accept': 'application/json'
            }
            
            # Get popular restaurants in Jaipur
            url = "https://developers.zomato.com/api/v2.1/search"
            params = {
                'entity_id': city_id,
                'entity_type': 'city',
                'count': 20,
                'sort': 'rating',
                'order': 'desc'
            }
            
            response = requests.get(url, headers=headers, params=params, timeout=10)
            
            if response.status_code == 200:
                data = response.json()
                restaurants = []
                
                for restaurant in data.get('restaurants', []):
                    rest_data = restaurant['restaurant']
                    
                    # Extract popular dishes (this would need menu API)
                    popular_dishes = self.get_popular_dishes(rest_data['id'])
                    
                    for dish in popular_dishes:
                        restaurants.append({
                            'restaurant_name': rest_data['name'],
                            'dish_name': dish['name'],
                            'location': rest_data['location']['locality'],
                            'price': f"₹{dish.get('price', 'N/A')}",
                            'instagram_reel_link': f"https://zomato.com/jaipur/{rest_data['name'].lower().replace(' ', '-')}",
                            'caption': f"Real-time from Zomato - {rest_data['cuisines']} - Rating: {rest_data.get('user_rating', {}).get('aggregate_rating', 'N/A')}",
                            'rating': rest_data.get('user_rating', {}).get('aggregate_rating', 'N/A'),
                            'source': 'zomato',
                            'last_updated': datetime.now().isoformat()
                        })
                
                return restaurants
                
        except Exception as e:
            print(f"Zomato API error: {e}")
        
        return []
    
    def get_popular_dishes(self, restaurant_id: str) -> List[Dict]:
        """Get popular dishes for a restaurant (placeholder)"""
        # This would require Zomato's menu API or web scraping
        # For now, return some common dishes
        common_dishes = [
            {'name': 'Biryani', 'price': '200'},
            {'name': 'Butter Chicken', 'price': '250'},
            {'name': 'Dal Makhani', 'price': '180'},
            {'name': 'Naan', 'price': '50'},
            {'name': 'Lassi', 'price': '80'}
        ]
        return common_dishes[:2]  # Return 2 dishes per restaurant
    
    def update_csv_data(self, new_data: List[Dict]):
        """Update CSV file with new data"""
        try:
            # Merge with existing data
            existing_data = []
            if os.path.exists(self.csv_path):
                with open(self.csv_path, 'r', encoding='utf-8') as file:
                    reader = csv.DictReader(file)
                    existing_data = list(reader)
            
            # Combine existing and new data
            all_data = existing_data + new_data
            
            # Remove duplicates based on restaurant_name + dish_name
            seen = set()
            unique_data = []
            for item in all_data:
                key = (item['restaurant_name'], item['dish_name'])
                if key not in seen:
                    seen.add(key)
                    unique_data.append(item)
            
            # Write updated data
            fieldnames = ['restaurant_name', 'dish_name', 'location', 'price', 
                         'instagram_reel_link', 'caption', 'rating', 'source', 'last_updated']
            
            with open(self.csv_path, 'w', encoding='utf-8', newline='') as file:
                writer = csv.DictWriter(file, fieldnames=fieldnames)
                writer.writeheader()
                writer.writerows(unique_data)
            
            print(f"Updated CSV with {len(unique_data)} items")
            
        except Exception as e:
            print(f"CSV update failed: {e}")
    
    def run_update(self):
        """Run the complete data update process"""
        print("Starting data update...")
        
        # Create backup
        self.backup_current_data()
        
        # Fetch new data
        new_data = self.fetch_zomato_restaurants()
        
        if new_data:
            self.update_csv_data(new_data)
            print(f"Successfully updated with {len(new_data)} new items")
        else:
            print("No new data fetched")
        
        print("Data update completed!")

if __name__ == '__main__':
    # Load environment variables
    from dotenv import load_dotenv
    load_dotenv()
    
    updater = DataUpdater()
    updater.run_update()
