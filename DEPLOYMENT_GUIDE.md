# 🚀 Jaipur Food Explorer - Deployment Guide

## 🌟 Quick Deploy Options

### Option 1: Render (Recommended - Free Tier)
**Best for**: Easy deployment, automatic HTTPS, custom domains

1. **Create Render Account**
   - Go to [render.com](https://render.com)
   - Sign up with GitHub

2. **Connect Repository**
   - Push your code to GitHub
   - Connect your GitHub repository to Render

3. **Deploy Settings**
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `gunicorn app:app`
   - **Python Version**: 3.11.0

4. **Environment Variables** (Optional)
   - `FLASK_ENV=production`
   - `PORT=10000` (Render will set this automatically)

### Option 2: Railway (Alternative - Free Tier)
**Best for**: Simple deployment, good for beginners

1. **Create Railway Account**
   - Go to [railway.app](https://railway.app)
   - Sign up with GitHub

2. **Deploy from GitHub**
   - Connect your repository
   - Railway auto-detects Flask apps

3. **No additional configuration needed!**

### Option 3: Heroku (Paid - $7/month minimum)
**Best for**: Enterprise features, advanced scaling

1. **Install Heroku CLI**
   ```bash
   # macOS
   brew install heroku/brew/heroku
   
   # Windows
   # Download from https://devcenter.heroku.com/articles/heroku-cli
   ```

2. **Deploy**
   ```bash
   heroku create jaipur-food-explorer
   git push heroku main
   heroku open
   ```

## 📁 Required Files (Already Created)

✅ **requirements.txt** - Python dependencies
✅ **Procfile** - Tells platform how to run the app
✅ **runtime.txt** - Specifies Python version
✅ **app.py** - Main Flask application

## 🔧 Local Testing Before Deployment

1. **Test with Gunicorn** (Production server)
   ```bash
   cd dishtok
   pip install gunicorn
   gunicorn app:app
   ```

2. **Test on different port**
   ```bash
   PORT=8000 gunicorn app:app
   ```

3. **Verify all features work**
   - Search functionality
   - Google Maps integration
   - Mobile responsiveness

## 🌐 Custom Domain (Optional)

### Render
1. Go to your service settings
2. Add custom domain
3. Update DNS records

### Railway
1. Go to project settings
2. Add custom domain
3. Follow DNS instructions

## 📊 Monitoring & Analytics

### Render
- Built-in metrics dashboard
- Logs viewer
- Uptime monitoring

### Railway
- Real-time logs
- Performance metrics
- Error tracking

## 🔒 Security Considerations

1. **Environment Variables**
   - Never commit sensitive data
   - Use platform's environment variable system

2. **HTTPS**
   - Both Render and Railway provide free HTTPS
   - Automatically redirects HTTP to HTTPS

3. **Rate Limiting** (Future Enhancement)
   ```python
   from flask_limiter import Limiter
   from flask_limiter.util import get_remote_address
   
   limiter = Limiter(
       app,
       key_func=get_remote_address,
       default_limits=["200 per day", "50 per hour"]
   )
   ```

## 🚀 Performance Optimization

### Current Optimizations
- ✅ CSV data loaded once at startup
- ✅ Efficient search algorithm
- ✅ Minimal dependencies
- ✅ Optimized JavaScript

### Future Enhancements
- Database integration (PostgreSQL)
- Caching layer (Redis)
- CDN for static assets
- Image optimization

## 📱 Mobile Optimization

- ✅ Responsive design with Tailwind CSS
- ✅ Touch-friendly buttons
- ✅ Fast loading times
- ✅ Google Maps mobile integration

## 🎯 Deployment Checklist

- [ ] Code pushed to GitHub
- [ ] All files present (requirements.txt, Procfile, runtime.txt)
- [ ] Local testing completed
- [ ] Environment variables set (if needed)
- [ ] Custom domain configured (optional)
- [ ] Monitoring set up
- [ ] Performance testing done

## 🆘 Troubleshooting

### Common Issues

1. **Build Fails**
   - Check Python version in runtime.txt
   - Verify all dependencies in requirements.txt

2. **App Crashes**
   - Check logs in platform dashboard
   - Verify PORT environment variable

3. **Static Files Not Loading**
   - Ensure proper file structure
   - Check Flask static folder configuration

### Support
- **Render**: [docs.render.com](https://docs.render.com)
- **Railway**: [docs.railway.app](https://docs.railway.app)
- **Heroku**: [devcenter.heroku.com](https://devcenter.heroku.com)

## 🎉 Success!

Once deployed, your Jaipur Food Explorer will be available at:
- **Render**: `https://your-app-name.onrender.com`
- **Railway**: `https://your-app-name.railway.app`
- **Heroku**: `https://your-app-name.herokuapp.com`

Share the link with friends and family to explore Jaipur's amazing food scene! 🍽️✨
