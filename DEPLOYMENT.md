# Deployment Guide

This guide will help you deploy the AI Fertilizer Recommendation Web App to various platforms.

## Prerequisites

- A GitHub account (recommended for easy deployment)
- The project code committed to a Git repository

---

## Option 1: Deploy to Render (Recommended - Free Tier Available)

### Steps:

1. **Push your code to GitHub**
   ```bash
   git init
   git add .
   git commit -m "Initial commit"
   git remote add origin <your-github-repo-url>
   git push -u origin main
   ```

2. **Create a Render Account**
   - Go to [render.com](https://render.com)
   - Sign up with your GitHub account

3. **Create a New Web Service**
   - Click "New +" → "Web Service"
   - Connect your GitHub repository
   - Select the repository containing this project

4. **Configure the Service**
   - **Name**: `fertilizer-recommendation-app` (or any name you prefer)
   - **Environment**: `Python 3`
   - **Build Command**: 
     ```bash
     pip install -r requirements.txt && python train_model.py
     ```
   - **Start Command**: 
     ```bash
     python app.py
     ```
   - **Plan**: Select "Free" plan

5. **Environment Variables** (Optional)
   - `PORT`: Will be automatically set by Render
   - `FLASK_DEBUG`: Set to `False` for production

6. **Deploy**
   - Click "Create Web Service"
   - Render will automatically build and deploy your app
   - Wait for the build to complete (first build may take 5-10 minutes)

7. **Access Your App**
   - Once deployed, you'll get a URL like: `https://fertilizer-recommendation-app.onrender.com`
   - Your app is now live!

### Note:
- Free tier services on Render spin down after 15 minutes of inactivity
- First request after spin-down may take 30-60 seconds

---

## Option 2: Deploy to Railway

### Steps:

1. **Push your code to GitHub** (same as Render)

2. **Create a Railway Account**
   - Go to [railway.app](https://railway.app)
   - Sign up with your GitHub account

3. **Create a New Project**
   - Click "New Project"
   - Select "Deploy from GitHub repo"
   - Choose your repository

4. **Configure Deployment**
   - Railway will auto-detect Python
   - It will use the `railway.json` configuration file
   - The build command will run automatically: `pip install -r requirements.txt && python train_model.py`

5. **Set Environment Variables** (if needed)
   - Go to Variables tab
   - Add `PORT` (Railway sets this automatically)
   - Add `FLASK_DEBUG=False` for production

6. **Deploy**
   - Railway will automatically deploy
   - Wait for deployment to complete

7. **Get Your URL**
   - Railway provides a public URL automatically
   - You can also add a custom domain

### Note:
- Railway offers $5 free credit monthly
- Very fast deployments

---

## Option 3: Deploy to PythonAnywhere

### Steps:

1. **Create Account**
   - Go to [pythonanywhere.com](https://www.pythonanywhere.com)
   - Sign up for a free "Beginner" account

2. **Upload Your Files**
   - Go to "Files" tab
   - Upload all project files including:
     - `app.py`
     - `train_model.py`
     - `requirements.txt`
     - `templates/` folder
     - `static/` folder
     - `Crop and fertilizer dataset.csv`

3. **Open Bash Console**
   - Go to "Consoles" tab
   - Start a new Bash console

4. **Install Dependencies**
   ```bash
   pip3.10 install --user -r requirements.txt
   ```

5. **Train the Model**
   ```bash
   python3.10 train_model.py
   ```

6. **Configure Web App**
   - Go to "Web" tab
   - Click "Add a new web app"
   - Select "Flask"
   - Choose Python 3.10
   - Enter the path to your `app.py` file

7. **Update WSGI File**
   - Click on the WSGI configuration file
   - Update it to point to your app:
   ```python
   import sys
   path = '/home/yourusername/fertilizer-app'
   if path not in sys.path:
       sys.path.append(path)
   
   from app import app as application
   ```

8. **Reload Web App**
   - Click the green "Reload" button
   - Your app will be available at: `yourusername.pythonanywhere.com`

---

## Option 4: Deploy to Heroku

### Steps:

1. **Install Heroku CLI**
   - Download from [heroku.com/cli](https://devcenter.heroku.com/articles/heroku-cli)

2. **Login to Heroku**
   ```bash
   heroku login
   ```

3. **Create Heroku App**
   ```bash
   heroku create fertilizer-recommendation-app
   ```

4. **Deploy**
   ```bash
   git init
   git add .
   git commit -m "Initial commit"
   git push heroku main
   ```

5. **Train Model on Heroku**
   ```bash
   heroku run python train_model.py
   ```

6. **Open App**
   ```bash
   heroku open
   ```

### Note:
- Heroku no longer offers free tier, but has low-cost options

---

## Option 5: Deploy to Vercel (Serverless)

### Steps:

1. **Install Vercel CLI**
   ```bash
   npm i -g vercel
   ```

2. **Create `vercel.json`**
   ```json
   {
     "version": 2,
     "builds": [
       {
         "src": "app.py",
         "use": "@vercel/python"
       }
     ],
     "routes": [
       {
         "src": "/(.*)",
         "dest": "app.py"
       }
     ]
   }
   ```

3. **Deploy**
   ```bash
   vercel
   ```

---

## General Deployment Tips

### Before Deploying:

1. **Test Locally**
   ```bash
   python train_model.py
   python app.py
   ```

2. **Check File Sizes**
   - Ensure your dataset file is not too large
   - Model files (`.pkl`) should be included in deployment

3. **Environment Variables**
   - Never commit sensitive data
   - Use environment variables for configuration

### Common Issues:

1. **Model Not Found**
   - Ensure `train_model.py` runs during build
   - Check that model files are being created

2. **Port Issues**
   - Use `os.environ.get('PORT', 5000)` in your app
   - Most platforms set PORT automatically

3. **Static Files Not Loading**
   - Ensure `static/` and `templates/` folders are included
   - Check Flask's static file configuration

---

## Quick Deploy Commands

### Render (using Render CLI):
```bash
render deploy
```

### Railway (using Railway CLI):
```bash
railway up
```

---

## Recommended Platform

**For beginners**: **Render** or **Railway**
- Easy setup
- Free tier available
- Automatic deployments from GitHub
- Good documentation

**For production**: **Railway** or **Heroku**
- More reliable
- Better performance
- Custom domains

---

## Support

If you encounter issues:
1. Check the platform's logs
2. Verify all files are uploaded
3. Ensure dependencies are installed
4. Check that the model training completes successfully

