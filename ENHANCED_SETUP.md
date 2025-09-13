# Enhanced Dishtok Setup Guide

## 🚀 **Upgrading to Real-Time Data**

Your Dishtok app can now integrate with real Zomato data! Here's how to set it up:

## 📋 **Prerequisites**

1. **Zomato API Key** (Optional but recommended)
   - Go to [Zomato Developers](https://developers.zomato.com/api)
   - Sign up and get your API key
   - Free tier available with rate limits

## 🛠️ **Setup Steps**

### 1. **Install Enhanced Dependencies**
```bash
cd dishtok
pip install -r requirements.txt
```

### 2. **Configure API Keys**
```bash
# Copy the config template
cp config.env .env

# Edit .env with your actual API key
nano .env
```

Add your Zomato API key:
```env
ZOMATO_API_KEY=your_actual_api_key_here
```

### 3. **Run Enhanced Version**
```bash
# Use the enhanced app
python3 app_enhanced.py
```

### 4. **Update Data (Optional)**
```bash
# Update CSV with real Zomato data
python3 update_data.py
```

## 🌐 **New Features**

### **Real-Time Search**
- **URL**: `http://localhost:5001/search?q=dosa&real_data=true`
- **Fallback**: `http://localhost:5001/search?q=dosa&real_data=false`

### **API Status Check**
- **URL**: `http://localhost:5001/api/status`

### **Enhanced Health Check**
- **URL**: `http://localhost:5001/health`

## 📊 **Data Sources**

### **Priority Order**
1. **Zomato API** (if configured)
2. **CSV Fallback** (always available)

### **Data Fields**
- Restaurant name
- Dish name
- Location
- Price
- Instagram link
- Caption
- Rating (from Zomato)
- Source (zomato/csv)
- Last updated timestamp

## 🔧 **Configuration Options**

### **Environment Variables**
```env
ZOMATO_API_KEY=your_key_here
PORT=5001
CACHE_DURATION=3600
RATE_LIMIT_PER_MINUTE=60
PRIMARY_DATA_SOURCE=zomato
FALLBACK_DATA_SOURCE=csv
```

## 🚀 **Usage Examples**

### **Search with Real Data**
```bash
curl "http://localhost:5001/search?q=biryani&real_data=true"
```

### **Search with CSV Only**
```bash
curl "http://localhost:5001/search?q=biryani&real_data=false"
```

### **Check API Status**
```bash
curl "http://localhost:5001/api/status"
```

## 📱 **Frontend Integration**

The enhanced app automatically detects data sources and shows:
- Real-time data when available
- Fallback to CSV when APIs are unavailable
- Source indicator in results
- Cached responses for better performance

## 🔄 **Data Updates**

### **Automatic Updates**
- Cache expires after 1 hour
- Fresh data fetched on next search

### **Manual Updates**
```bash
python3 update_data.py
```

## ⚠️ **Important Notes**

1. **API Limits**: Zomato has rate limits (60 requests/minute for free tier)
2. **Caching**: Responses are cached for 1 hour to reduce API calls
3. **Fallback**: Always falls back to CSV if APIs fail
4. **Legal**: Ensure compliance with Zomato's terms of service

## 🎯 **Next Steps**

1. **Get Zomato API Key**: Sign up at Zomato Developers
2. **Configure Environment**: Add your API key to `.env`
3. **Test Real Data**: Search with `real_data=true`
4. **Monitor Usage**: Check API status endpoint
5. **Scale Up**: Consider paid API plans for higher limits

## 🆘 **Troubleshooting**

### **API Not Working**
- Check API key configuration
- Verify internet connection
- Check rate limits
- Use CSV fallback: `real_data=false`

### **Slow Responses**
- Enable caching (default: 1 hour)
- Use CSV data for faster responses
- Check API status for issues

Your enhanced Dishtok app is now ready for real-time data! 🍽️
