# Certificate Portal - Single File Solution

**A complete certificate generation and search portal in just one Python file!** 

This streamlined application combines bulk certificate generation with a beautiful web interface for searching and downloading certificates.

## 🎯 **Ultra-Simple Setup**

### Required Files (Only 4!):
- ✅ `certificate_portal.py` - The complete application
- ✅ `Copy of Final SIH certificate Templates.png` - Your certificate template
- ✅ `Untitled spreadsheet - Sheet2.csv` - Participant names
- ✅ `requirements_minimal.txt` - Just 4 dependencies!

### Quick Start:
```bash
# 1. Install dependencies
pip install -r requirements_minimal.txt

# 2. Run the app
streamlit run certificate_portal.py

# 3. Open http://localhost:8501 and start using!
```

**That's it!** 🎉

## 🌐 Deployment Options

### Option 1: Streamlit Community Cloud (Recommended)

1. **Push to GitHub**
   ```bash
   git init
   git add .
   git commit -m "Initial Streamlit app"
   git branch -M main
   git remote add origin https://github.com/yourusername/certificate-portal.git
   git push -u origin main
   ```

2. **Deploy on Streamlit Cloud**
   - Go to [share.streamlit.io](https://share.streamlit.io)
   - Click "New app"
   - Connect your GitHub repository
   - Set main file: `app.py`
   - Click "Deploy"

### Option 2: Heroku Deployment

1. **Install Heroku CLI**
   ```bash
   # Follow instructions at https://devcenter.heroku.com/articles/heroku-cli
   ```

2. **Deploy to Heroku**
   ```bash
   heroku create your-certificate-portal
   git push heroku main
   ```

### Option 3: Docker Deployment

```dockerfile
FROM python:3.9-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .

EXPOSE 8501

CMD ["streamlit", "run", "app.py", "--server.address", "0.0.0.0"]
```

```bash
docker build -t certificate-portal .
docker run -p 8501:8501 certificate-portal
```

## 📁 File Structure

```
certificate-portal-streamlit/
├── app.py                          # Main Streamlit application
├── python.py                       # Certificate generator script
├── requirements.txt                # Python dependencies
├── .streamlit/
│   └── config.toml                 # Streamlit configuration
├── generated_certificates/         # Certificate PNG files (633+ files)
├── Copy of Final SIH certificate Templates.png  # Certificate template
├── Untitled spreadsheet - Sheet2.csv           # Participant data
├── Procfile                        # Heroku deployment
├── setup.sh                        # Heroku setup script
└── README.md                       # This file
```

## 🛠️ How It Works

1. **Load Data**: App loads 633+ certificates and participant names
2. **Smart Search**: Uses fuzzy matching to find names (handles typos)
3. **Live Preview**: Shows certificate images in expandable cards
4. **Easy Download**: One-click download for individual certificates
5. **Bulk Actions**: Download all certificates or regenerate them

## 📊 App Features

### Search Interface
- ✨ **Real-time search** with fuzzy matching
- 🎯 **Adjustable sensitivity** slider
- 📈 **Match scoring** shows search accuracy
- 🔄 **Auto-suggestions** for similar names

### Certificate Management
- 🖼️ **Full-size preview** of certificates
- 📥 **Individual downloads** with proper filenames
- 📦 **Bulk ZIP download** of all certificates
- 🔄 **Regenerate certificates** from the UI

### User Experience
- 📱 **Mobile responsive** design
- ⚡ **Fast loading** with caching
- 🎨 **Beautiful UI** with gradients and cards
- 📊 **Live statistics** in sidebar

## 🔧 Technology Stack

- **Frontend**: Streamlit (Python-based web framework)
- **Search**: FuzzyWuzzy with Levenshtein distance
- **Image Processing**: Pillow (PIL)
- **Data Handling**: Pandas
- **Certificate Generation**: Custom Python script with PIL
- **Deployment**: Streamlit Cloud, Heroku, or Docker

## 💾 Dependencies

```txt
streamlit>=1.28.0       # Web framework
pandas>=1.5.0          # Data manipulation
pillow>=9.0.0           # Image processing
fuzzywuzzy[speedup]     # Fuzzy string matching
python-levenshtein>=0.12.0  # Fast string distance
```

## 🔍 Search Algorithm

The app uses **fuzzy string matching** to find certificates:

1. **Partial Ratio Matching**: Finds partial matches in names
2. **Levenshtein Distance**: Calculates string similarity
3. **Configurable Threshold**: Adjustable search sensitivity (50-95%)
4. **Score Ranking**: Results sorted by match confidence

**Examples:**
- "John Doe" finds "John A. Doe", "Doe, John", "Jon Doe"
- "smith" finds "John Smith", "Smith, Jane", "Smithson"
- Handles typos: "Jhon" finds "John"

## 🎆 Screenshots

### Main Interface
- Beautiful gradient header with portal branding
- Clean search interface with sensitivity slider
- Real-time search results with match scores

### Certificate Preview
- Full-size certificate display in expandable cards
- Individual download buttons with proper filenames
- Sidebar statistics showing total certificates

### Mobile Experience
- Fully responsive design
- Touch-friendly interface
- Optimized for mobile viewing

## 🐛 Troubleshooting

### Common Issues

1. **No certificates found**
   - Check if `generated_certificates/` folder exists
   - Ensure PNG files follow naming pattern: `Name_certificate.png`
   - Verify certificate files aren't corrupted

2. **Search not working**
   - Try lowering the search sensitivity slider
   - Check for special characters in names
   - Ensure participant data is properly loaded

3. **Download issues**
   - Check file permissions on certificate files
   - Verify certificate files exist and aren't corrupted
   - Try refreshing the browser

4. **App won't start**
   - Install all requirements: `pip install -r requirements.txt`
   - Check Python version (3.7+ required)
   - Verify Streamlit installation: `streamlit --version`

## 🚀 Performance

- **Data Caching**: Participant data cached for fast loading
- **Lazy Loading**: Images loaded only when needed
- **Optimized Search**: Fast fuzzy matching with C extensions
- **Memory Efficient**: Processes 600+ certificates smoothly

## 📞 Support

### Getting Help
- Check the **troubleshooting section** above
- Review **browser console** for error messages
- Ensure all **dependencies** are properly installed
- Verify **file permissions** and directory structure

### Contributing
We welcome contributions! Please:
1. Fork the repository
2. Create a feature branch
3. Submit a pull request with clear description

---

**🎉 Congratulations!** Your certificate portal is now a beautiful, fast, and user-friendly Streamlit application ready for deployment!