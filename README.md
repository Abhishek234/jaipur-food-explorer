# 🍽️ Jaipur Food Explorer

A modern, interactive web application to discover the best food spots in Jaipur, Rajasthan. Search for dishes, restaurants, and cuisines with instant results and Google Maps integration.

[![Deploy to Render](https://render.com/images/deploy-to-render-button.svg)](https://render.com/deploy)

## ✨ Features

- 🔍 **Smart Search**: Find dishes, restaurants, and cuisines instantly
- 📍 **Google Maps Integration**: Get directions to any restaurant with one click
- 📱 **Mobile Responsive**: Perfect experience on all devices
- ⚡ **Fast Performance**: Sub-second search results (0.18ms average)
- 🎨 **Modern UI**: Beautiful interface with Tailwind CSS and animations
- 💡 **Auto-complete**: Smart suggestions as you type
- 🌟 **Popular Searches**: Quick access to trending dishes

## 🚀 Live Demo

**Deployed on Render**: [https://jaipur-food-explorer.onrender.com](https://jaipur-food-explorer.onrender.com)

## 📊 Database

- **102+ Restaurants** in Jaipur
- **Multiple Cuisines**: South Indian, North Indian, Chinese, Rajasthani, Street Food
- **Complete Information**: Names, locations, prices, ratings, nearby places
- **Verified Data**: Real restaurant information

## 🛠️ Technology Stack

- **Backend**: Flask (Python 3.11)
- **Frontend**: HTML5, Tailwind CSS, Vanilla JavaScript
- **Data**: CSV database with 102 restaurants
- **Maps**: Google Maps API integration
- **Deployment**: Render (with Railway/Heroku options)

## 🚀 Quick Start

### Option 1: Deploy to Render (Recommended)
1. Click the "Deploy to Render" button above
2. Connect your GitHub account
3. Deploy automatically!

### Option 2: Local Development

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/jaipur-food-explorer.git
   cd jaipur-food-explorer
   ```

2. **Create virtual environment**
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the application**
   ```bash
   python app.py
   ```

5. **Open your browser**
   Visit `http://localhost:5000`

## 📱 Usage

### Search Features
- **Dish Names**: "dosa", "biryani", "pav bhaji", "butter chicken"
- **Restaurants**: "LMB", "Dasaprakash", "Tapri Central"
- **Cuisines**: "South Indian", "Chinese", "Rajasthani"
- **Auto-complete**: Get suggestions as you type

### Popular Searches
- 🥞 **Dosa** (South Indian)
- 🍚 **Biryani** (Mughlai)
- 🍔 **Pav Bhaji** (Street Food)
- 🍗 **Butter Chicken** (North Indian)
- 🥢 **Chinese** Cuisine

## 🏗️ Project Structure

```
jaipur-food-explorer/
├── app.py                 # Flask application
├── jaipur_food.csv       # Restaurant database (102 entries)
├── requirements.txt      # Python dependencies
├── Procfile             # Render deployment config
├── runtime.txt          # Python 3.11 specification
├── deploy.py            # Deployment helper script
├── templates/
│   └── index.html       # Main HTML template with Tailwind
├── static/
│   └── script.js        # Modern JavaScript with animations
├── DEPLOYMENT_GUIDE.md  # Detailed deployment instructions
└── README.md            # This file
```

## 🔧 API Endpoints

- `GET /` - Main application page
- `GET /search?q=<query>` - Search for food items
- `GET /health` - Health check endpoint

### Example API Usage
```bash
# Search for dosa
curl "https://jaipur-food-explorer.onrender.com/search?q=dosa"

# Health check
curl "https://jaipur-food-explorer.onrender.com/health"
```

## 🎨 UI Features

- **Gradient Background**: Eye-catching purple gradient
- **Smooth Animations**: Hover effects and transitions
- **Interactive Cards**: Lift and scale on hover
- **Smart Search Bar**: Focus effects and visual feedback
- **Loading States**: Spinner and progress indicators
- **No Results Handling**: Helpful tips and suggestions

## 📊 Performance

- **Search Speed**: 0.18ms average response time
- **Database**: 102 restaurants loaded at startup
- **Memory**: Optimized for production deployment
- **Mobile**: Fast loading on all devices

## 🚀 Deployment Options

### Render (Recommended - Free)
- **Free Tier**: 750 hours/month
- **Auto HTTPS**: Included
- **Easy Setup**: Connect GitHub → Deploy
- **URL**: `https://your-app-name.onrender.com`

### Railway (Alternative - Free)
- **Free Tier**: $5 credit monthly
- **Simple**: Auto-detects Flask apps
- **URL**: `https://your-app-name.railway.app`

### Heroku (Paid - $7/month)
- **Enterprise**: Advanced features
- **URL**: `https://your-app-name.herokuapp.com`

## 🔧 Development

### Adding New Restaurants

1. Edit `jaipur_food.csv`
2. Add new entries with required fields:
   ```csv
   restaurant_name,dish_name,location,price,rating,caption,nearby_places,cuisine_type
   ```

### Customizing Search

Modify the search algorithm in `app.py`:
```python
def search_food(self, query):
    # Customize search logic here
    # Current: exact match → starts with → contains → restaurant name
    pass
```

### Testing Locally

```bash
# Test with production server
python deploy.py

# Test with development server
python app.py
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📝 License

This project is open source and available under the [MIT License](LICENSE).

## 🆘 Support

- **Issues**: [GitHub Issues](https://github.com/yourusername/jaipur-food-explorer/issues)
- **Documentation**: See `DEPLOYMENT_GUIDE.md`
- **Email**: your-email@example.com

## 🙏 Acknowledgments

- **Restaurant Data**: Curated from local Jaipur food scene
- **UI Framework**: Tailwind CSS
- **Icons**: Font Awesome
- **Maps**: Google Maps API
- **Deployment**: Render platform

---

**Made with ❤️ for Jaipur food lovers!** 🍽️✨

*Discover the best food spots in the Pink City with just a few clicks!*