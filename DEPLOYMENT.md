# 🚀 Quick Deployment Guide

## Streamlit Community Cloud (Recommended)

### Step 1: Prepare Repository
```bash
git init
git add .
git commit -m "Certificate Portal Streamlit App"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/certificate-portal.git
git push -u origin main
```

### Step 2: Deploy to Streamlit Cloud
1. Go to [share.streamlit.io](https://share.streamlit.io)
2. Sign in with GitHub
3. Click "New app"
4. Select your repository
5. Set main file path: `app.py`
6. Click "Deploy"

**Your app will be live at**: `https://YOUR_USERNAME-certificate-portal-app-xyz123.streamlit.app`

---

## Heroku Deployment

### Step 1: Install Heroku CLI
- Download from [devcenter.heroku.com](https://devcenter.heroku.com/articles/heroku-cli)

### Step 2: Deploy
```bash
heroku login
heroku create your-certificate-portal
git push heroku main
heroku open
```

---

## Local Development

### Quick Start
```bash
pip install -r requirements.txt
streamlit run app.py
```

The app opens at `http://localhost:8501`

---

## File Requirements

Ensure these files exist:
- ✅ `generated_certificates/` - Folder with 633+ certificate PNG files
- ✅ `Copy of Final SIH certificate Templates.png` - Certificate template  
- ✅ `Untitled spreadsheet - Sheet2.csv` - Participant data
- ✅ `python.py` - Certificate generator script

---

## 🎯 Features Ready

- 🔍 **Smart Search** - Find any participant with fuzzy matching
- 👀 **Live Preview** - See certificates before downloading  
- 📥 **Easy Download** - One-click certificate downloads
- 📱 **Mobile Ready** - Works perfectly on phones
- ⚡ **Fast Performance** - Handles 600+ certificates smoothly

**Your certificate portal is deployment-ready!** 🎊