#!/usr/bin/env python3
"""
SIH Certificate Portal - Complete Streamlit Application
A comprehensive solution for bulk certificate generation and web portal with SIH branding
"""

import streamlit as st
import pandas as pd
import os
from PIL import Image, ImageDraw, ImageFont
import io
import base64
from fuzzywuzzy import fuzz
from fuzzywuzzy import process
import zipfile
import tempfile
import time

# =============================================================================
# CONFIGURATION
# =============================================================================
TEMPLATE_PATH = "Copy of Final SIH certificate Templates.png"
CSV_FILE = "Untitled spreadsheet - Sheet2.csv"
OUTPUT_DIR = "generated_certificates"
FONT_SIZE = 120
FONT_PATH = "arial.ttf"

# =============================================================================
# CERTIFICATE GENERATION FUNCTIONS
# =============================================================================

def generate_certificates():
    """Generate all certificates from CSV data"""
    try:
        # Load template and get dimensions
        template = Image.open(TEMPLATE_PATH)
        template_width, template_height = template.size
        
        # Calculate text position (60% down from top, centered horizontally)
        text_position = (template_width // 2, int(template_height * 0.6))
        
        # Create output directory
        os.makedirs(OUTPUT_DIR, exist_ok=True)
        
        # Load participants data
        df = pd.read_csv(CSV_FILE)
        
        generated_count = 0
        
        # Process each participant
        for i, name in enumerate(df['Name']):
            try:
                # Skip empty names or header text
                if pd.isna(name) or str(name).strip() == '' or str(name).strip().lower() == 'name':
                    continue
                
                # Create certificate
                img = template.copy()
                draw = ImageDraw.Draw(img)
                
                # Try to load font, fallback to default
                try:
                    font = ImageFont.truetype(FONT_PATH, FONT_SIZE)
                except:
                    font = ImageFont.load_default()
                
                # Clean the name
                clean_name = str(name).strip()
                
                # Draw name on certificate
                draw.text(text_position, clean_name, font=font, fill="black", anchor="mm")
                
                # Save certificate
                safe_filename = clean_name.replace(' ', '_').replace('/', '_').replace('\\', '_')
                filename = f"{OUTPUT_DIR}/{safe_filename}_certificate.png"
                img.save(filename)
                
                generated_count += 1
                
            except Exception as e:
                st.error(f"Error processing {name}: {e}")
                continue
        
        return generated_count, len(df)
        
    except Exception as e:
        st.error(f"Error generating certificates: {e}")
        return 0, 0

# =============================================================================
# STREAMLIT WEB APPLICATION
# =============================================================================

# Page configuration
st.set_page_config(
    page_title="SIH Certificate Portal",
    page_icon="🇮🇳",
    layout="wide",
    initial_sidebar_state="expanded",
    menu_items={
        'Get Help': 'https://www.sih.gov.in/',
        'Report a bug': None,
        'About': "Smart India Hackathon Certificate Portal - Generate, search, and download your SIH certificates with ease."
    }
)

# Custom CSS with Modern Stunning Theme
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&family=Poppins:wght@300;400;500;600;700&display=swap');
    
    * {
        font-family: 'Inter', sans-serif;
    }
    
    .main {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        min-height: 100vh;
    }
    
    .main-header {
        text-align: center;
        padding: 4rem 2rem;
        background: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%);
        color: white;
        border-radius: 20px;
        margin-bottom: 3rem;
        box-shadow: 0 20px 40px rgba(79, 172, 254, 0.3);
        position: relative;
        overflow: hidden;
        backdrop-filter: blur(10px);
    }
    
    .main-header::before {
        content: '';
        position: absolute;
        top: 0;
        left: 0;
        right: 0;
        bottom: 0;
        background: linear-gradient(45deg, rgba(255,255,255,0.1) 0%, rgba(255,255,255,0.05) 100%);
        pointer-events: none;
    }
    
    .main-header h1 {
        font-family: 'Poppins', sans-serif;
        font-size: 3.5rem;
        font-weight: 700;
        margin-bottom: 1rem;
        text-shadow: 0 4px 8px rgba(0,0,0,0.2);
        position: relative;
        z-index: 2;
        background: linear-gradient(45deg, #ffffff, #f0f8ff);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
    }
    
    .main-header h2 {
        font-family: 'Poppins', sans-serif;
        font-size: 2rem;
        font-weight: 500;
        margin-bottom: 1rem;
        opacity: 0.95;
        position: relative;
        z-index: 2;
    }
    
    .main-header p {
        font-size: 1.2rem;
        margin-bottom: 0;
        opacity: 0.9;
        position: relative;
        z-index: 2;
        font-weight: 300;
    }
    
    .floating-element {
        position: absolute;
        animation: float 6s ease-in-out infinite;
    }
    
    @keyframes float {
        0%, 100% { transform: translateY(0px) rotate(0deg); }
        33% { transform: translateY(-20px) rotate(10deg); }
        66% { transform: translateY(-10px) rotate(-5deg); }
    }
    
    .search-container {
        background: rgba(255, 255, 255, 0.95);
        backdrop-filter: blur(20px);
        border-radius: 20px;
        padding: 3rem;
        margin: 2rem 0;
        border: 1px solid rgba(255, 255, 255, 0.2);
        box-shadow: 0 15px 35px rgba(0,0,0,0.1);
        position: relative;
        overflow: hidden;
    }
    
    .search-container::before {
        content: '';
        position: absolute;
        top: 0;
        left: 0;
        right: 0;
        height: 3px;
        background: linear-gradient(90deg, #4facfe 0%, #00f2fe 100%);
    }
    
    .search-title {
        color: #2d3748;
        font-family: 'Poppins', sans-serif;
        font-size: 2.2rem;
        font-weight: 600;
        margin-bottom: 1.5rem;
        text-align: center;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
    }
    
    .certificate-card {
        background: rgba(255, 255, 255, 0.98);
        border: none;
        border-radius: 16px;
        padding: 2rem;
        margin: 1.5rem 0;
        box-shadow: 0 8px 32px rgba(0,0,0,0.12);
        transition: all 0.4s cubic-bezier(0.165, 0.84, 0.44, 1);
        position: relative;
        overflow: hidden;
        backdrop-filter: blur(10px);
    }
    
    .certificate-card::before {
        content: '';
        position: absolute;
        top: 0;
        left: 0;
        width: 4px;
        height: 100%;
        background: linear-gradient(180deg, #4facfe 0%, #00f2fe 100%);
    }
    
    .certificate-card:hover {
        transform: translateY(-8px) scale(1.02);
        box-shadow: 0 20px 60px rgba(0,0,0,0.2);
    }
    
    .glass-card {
        background: rgba(255, 255, 255, 0.1);
        backdrop-filter: blur(20px);
        border: 1px solid rgba(255, 255, 255, 0.2);
        border-radius: 16px;
        padding: 2rem;
        margin: 1rem 0;
    }
    
    .stats-box {
        background: linear-gradient(135deg, rgba(255,255,255,0.95) 0%, rgba(255,255,255,0.8) 100%);
        backdrop-filter: blur(20px);
        border: 1px solid rgba(255,255,255,0.3);
        border-radius: 16px;
        padding: 2rem;
        text-align: center;
        margin: 1rem 0;
        box-shadow: 0 8px 32px rgba(0,0,0,0.1);
        transition: all 0.3s ease;
        position: relative;
        overflow: hidden;
    }
    
    .stats-box::before {
        content: '';
        position: absolute;
        top: 0;
        left: 0;
        right: 0;
        height: 3px;
        background: linear-gradient(90deg, #4facfe 0%, #00f2fe 100%);
    }
    
    .stats-box:hover {
        transform: translateY(-5px);
        box-shadow: 0 15px 40px rgba(0,0,0,0.15);
    }
    
    .stats-number {
        font-family: 'Poppins', sans-serif;
        font-size: 3rem;
        font-weight: 700;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        display: block;
        line-height: 1;
    }
    
    .stats-label {
        font-size: 1rem;
        color: #4a5568;
        margin-top: 0.5rem;
        font-weight: 500;
    }
    
    .admin-header {
        background: linear-gradient(135deg, #1a202c 0%, #2d3748 100%);
        color: white;
        padding: 2rem;
        border-radius: 16px;
        margin-bottom: 2rem;
        text-align: center;
        box-shadow: 0 10px 30px rgba(0,0,0,0.3);
    }
    
    .feature-grid {
        display: grid;
        grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
        gap: 2rem;
        margin: 3rem 0;
    }
    
    .feature-card {
        background: rgba(255, 255, 255, 0.95);
        backdrop-filter: blur(20px);
        border: 1px solid rgba(255, 255, 255, 0.2);
        border-radius: 16px;
        padding: 2rem;
        text-align: center;
        box-shadow: 0 8px 32px rgba(0,0,0,0.1);
        transition: all 0.4s cubic-bezier(0.165, 0.84, 0.44, 1);
        position: relative;
        overflow: hidden;
    }
    
    .feature-card::before {
        content: '';
        position: absolute;
        top: 0;
        left: 0;
        right: 0;
        height: 3px;
        background: linear-gradient(90deg, #4facfe 0%, #00f2fe 100%);
        transform: scaleX(0);
        transition: transform 0.3s ease;
    }
    
    .feature-card:hover::before {
        transform: scaleX(1);
    }
    
    .feature-card:hover {
        transform: translateY(-10px);
        box-shadow: 0 20px 60px rgba(0,0,0,0.2);
    }
    
    .feature-icon {
        font-size: 3rem;
        margin-bottom: 1.5rem;
        background: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
    }
    
    .match-score {
        display: inline-block;
        background: linear-gradient(135deg, #10b981 0%, #059669 100%);
        color: white;
        padding: 0.5rem 1rem;
        border-radius: 25px;
        font-size: 0.9rem;
        font-weight: 600;
        margin-left: 1rem;
        box-shadow: 0 4px 15px rgba(16, 185, 129, 0.3);
    }
    
    .download-celebration {
        animation: celebrationPulse 0.6s ease-out;
    }
    
    @keyframes celebrationPulse {
        0% { transform: scale(1); }
        50% { transform: scale(1.05); background: linear-gradient(135deg, #10b981 0%, #059669 100%); }
        100% { transform: scale(1); }
    }
    
    .footer {
        background: linear-gradient(135deg, rgba(26, 32, 44, 0.95) 0%, rgba(45, 55, 72, 0.95) 100%);
        backdrop-filter: blur(20px);
        color: white;
        padding: 3rem 2rem;
        border-radius: 20px;
        margin-top: 3rem;
        text-align: center;
        border: 1px solid rgba(255, 255, 255, 0.1);
    }
    
    .pulse {
        animation: pulse 2s infinite;
    }
    
    @keyframes pulse {
        0% { opacity: 1; transform: scale(1); }
        50% { opacity: 0.8; transform: scale(1.02); }
        100% { opacity: 1; transform: scale(1); }
    }
    
    .stTextInput > div > div > input {
        background: rgba(255, 255, 255, 0.95) !important;
        color: #2d3748 !important;
        border: 2px solid rgba(79, 172, 254, 0.3);
        border-radius: 12px;
        padding: 1rem 1.5rem;
        font-size: 1.1rem;
        transition: all 0.3s ease;
        backdrop-filter: blur(10px);
        box-shadow: 0 4px 15px rgba(0,0,0,0.1);
    }
    
    .stTextInput > div > div > input:focus {
        border-color: #4facfe !important;
        box-shadow: 0 0 0 4px rgba(79, 172, 254, 0.2), 0 8px 25px rgba(0,0,0,0.15);
        outline: none;
        background: white !important;
        transform: translateY(-2px);
    }
    
    .stTextInput > div > div > input::placeholder {
        color: #a0aec0 !important;
        opacity: 0.8;
    }
    
    .stTextInput label {
        color: #2d3748 !important;
        font-weight: 600;
        font-size: 1.1rem;
        margin-bottom: 0.5rem;
    }
    
    .stButton > button {
        background: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%) !important;
        color: white !important;
        border: none !important;
        border-radius: 12px !important;
        padding: 1rem 2rem !important;
        font-weight: 600 !important;
        font-size: 1rem !important;
        transition: all 0.3s cubic-bezier(0.165, 0.84, 0.44, 1) !important;
        box-shadow: 0 6px 20px rgba(79, 172, 254, 0.4) !important;
        text-transform: uppercase !important;
        letter-spacing: 0.5px !important;
    }
    
    .stButton > button:hover {
        transform: translateY(-3px) !important;
        box-shadow: 0 10px 30px rgba(79, 172, 254, 0.6) !important;
        background: linear-gradient(135deg, #00f2fe 0%, #4facfe 100%) !important;
    }
    
    .stButton > button:active {
        transform: translateY(-1px) !important;
    }
    
    .stSelectbox > div > div {
        background: rgba(255, 255, 255, 0.95);
        border-radius: 12px;
        border: 2px solid rgba(79, 172, 254, 0.3);
    }
    
    .stSlider {
        padding: 1rem 0;
    }
    
    .stExpander {
        background: rgba(255, 255, 255, 0.95);
        backdrop-filter: blur(20px);
        border: 1px solid rgba(255, 255, 255, 0.2);
        border-radius: 12px;
        margin: 1rem 0;
        box-shadow: 0 4px 20px rgba(0,0,0,0.08);
    }
    
    .stExpander:hover {
        box-shadow: 0 8px 30px rgba(0,0,0,0.12);
    }
    
    /* Confetti Animation - Full Screen Blast */
    .confetti {
        position: fixed;
        top: 0;
        left: 0;
        width: 100vw;
        height: 100vh;
        z-index: 9999;
        pointer-events: none;
        overflow: hidden;
    }
    
    .confetti-piece {
        position: absolute;
        width: 12px;
        height: 12px;
        background: #4facfe;
        animation: confetti-blast 4s cubic-bezier(0.25, 0.46, 0.45, 0.94) forwards;
    }
    
    @keyframes confetti-blast {
        0% {
            transform: translateY(-20px) translateX(0) rotate(0deg) scale(0);
            opacity: 1;
        }
        10% {
            transform: translateY(10vh) translateX(var(--x-velocity)) rotate(180deg) scale(1);
            opacity: 1;
        }
        100% {
            transform: translateY(120vh) translateX(calc(var(--x-velocity) * 3)) rotate(720deg) scale(0.5);
            opacity: 0;
        }
    }
    
    /* Admin button styling */
    .admin-btn {
        position: fixed;
        top: 20px;
        right: 20px;
        z-index: 999;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border: none;
        border-radius: 50px;
        padding: 12px 20px;
        font-size: 0.9rem;
        font-weight: 600;
        cursor: pointer;
        box-shadow: 0 4px 15px rgba(102, 126, 234, 0.4);
        transition: all 0.3s ease;
    }
    
    .admin-btn:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 20px rgba(102, 126, 234, 0.6);
    }
</style>

<script>
function createFullScreenConfetti() {
    const colors = ['#4facfe', '#00f2fe', '#667eea', '#764ba2', '#10b981', '#059669', '#f59e0b', '#ef4444', '#8b5cf6', '#06b6d4'];
    const confettiContainer = document.createElement('div');
    confettiContainer.className = 'confetti';
    document.body.appendChild(confettiContainer);
    
    // Create confetti pieces across the full screen
    for (let i = 0; i < 100; i++) {
        const confettiPiece = document.createElement('div');
        confettiPiece.className = 'confetti-piece';
        
        // Random starting position across the width
        const startX = Math.random() * window.innerWidth;
        confettiPiece.style.left = startX + 'px';
        confettiPiece.style.top = '-20px';
        
        // Random velocity and color
        const xVelocity = (Math.random() - 0.5) * 200; // -100 to 100px
        confettiPiece.style.setProperty('--x-velocity', xVelocity + 'px');
        confettiPiece.style.backgroundColor = colors[Math.floor(Math.random() * colors.length)];
        
        // Random delays and durations for natural effect
        confettiPiece.style.animationDelay = Math.random() * 0.5 + 's';
        confettiPiece.style.animationDuration = (Math.random() * 1 + 3) + 's';
        
        // Random shapes
        const shapes = ['square', 'circle', 'triangle', 'star'];
        const shape = shapes[Math.floor(Math.random() * shapes.length)];
        
        if (shape === 'circle') {
            confettiPiece.style.borderRadius = '50%';
        } else if (shape === 'triangle') {
            confettiPiece.style.width = '0';
            confettiPiece.style.height = '0';
            confettiPiece.style.borderLeft = '6px solid transparent';
            confettiPiece.style.borderRight = '6px solid transparent';
            confettiPiece.style.borderBottom = '12px solid ' + confettiPiece.style.backgroundColor;
            confettiPiece.style.backgroundColor = 'transparent';
        } else if (shape === 'star') {
            confettiPiece.innerHTML = '★';
            confettiPiece.style.background = 'transparent';
            confettiPiece.style.color = colors[Math.floor(Math.random() * colors.length)];
            confettiPiece.style.fontSize = '12px';
            confettiPiece.style.width = 'auto';
            confettiPiece.style.height = 'auto';
        }
        
        confettiContainer.appendChild(confettiPiece);
    }
    
    // Remove confetti after animation
    setTimeout(() => {
        if (document.body.contains(confettiContainer)) {
            document.body.removeChild(confettiContainer);
        }
    }, 5000);
}

// Enhanced download event listener with smooth confetti
document.addEventListener('click', function(e) {
    if (e.target.closest('[data-testid="download-button"]') || 
        e.target.textContent.includes('Download Certificate') ||
        e.target.textContent.includes('📥 Download') ||
        e.target.textContent.includes('🔽 Download')) {
        
        // Trigger full screen confetti
        createFullScreenConfetti();
        
        // Add celebration class to button with smooth animation
        if (e.target.closest('button')) {
            const button = e.target.closest('button');
            button.classList.add('download-celebration');
            
            // Success message with celebration
            setTimeout(() => {
                const successMsg = document.createElement('div');
                successMsg.style.cssText = `
                    position: fixed;
                    top: 50%;
                    left: 50%;
                    transform: translate(-50%, -50%);
                    background: linear-gradient(135deg, #10b981, #059669);
                    color: white;
                    padding: 1rem 2rem;
                    border-radius: 50px;
                    font-size: 1.2rem;
                    font-weight: 600;
                    z-index: 10000;
                    box-shadow: 0 10px 30px rgba(16, 185, 129, 0.4);
                    animation: celebration-popup 2s ease-out forwards;
                `;
                successMsg.innerHTML = '🎉 Certificate Downloaded! 🎉';
                document.body.appendChild(successMsg);
                
                // Add popup animation
                const style = document.createElement('style');
                style.textContent = `
                    @keyframes celebration-popup {
                        0% { opacity: 0; transform: translate(-50%, -50%) scale(0.5); }
                        20% { opacity: 1; transform: translate(-50%, -50%) scale(1.1); }
                        80% { opacity: 1; transform: translate(-50%, -50%) scale(1); }
                        100% { opacity: 0; transform: translate(-50%, -50%) scale(0.9); }
                    }
                `;
                document.head.appendChild(style);
                
                setTimeout(() => {
                    if (document.body.contains(successMsg)) {
                        document.body.removeChild(successMsg);
                    }
                    if (document.head.contains(style)) {
                        document.head.removeChild(style);
                    }
                }, 2000);
            }, 500);
            
            setTimeout(() => {
                button.classList.remove('download-celebration');
            }, 600);
        }
    }
});
</script>
""", unsafe_allow_html=True)

# Initialize session state
if 'participants_data' not in st.session_state:
    st.session_state.participants_data = None
if 'certificates_loaded' not in st.session_state:
    st.session_state.certificates_loaded = False
if 'admin_authenticated' not in st.session_state:
    st.session_state.admin_authenticated = False
if 'show_admin' not in st.session_state:
    st.session_state.show_admin = False

# Admin password (in production, use environment variables)
ADMIN_PASSWORD = "sih2024admin"

def admin_login():
    """Admin login interface"""
    st.markdown("""
    <div class="search-container">
        <h2 class="search-title">🔐 Admin Access</h2>
        <p style="text-align: center; color: #4a5568;">Enter admin password to access certificate management</p>
    </div>
    """, unsafe_allow_html=True)
    
    password = st.text_input("Password:", type="password", placeholder="Enter admin password")
    
    col1, col2, col3 = st.columns([1, 1, 1])
    with col2:
        if st.button("Login", use_container_width=True):
            if password == ADMIN_PASSWORD:
                st.session_state.admin_authenticated = True
                st.session_state.show_admin = True
                st.success("✅ Admin access granted!")
                st.rerun()
            else:
                st.error("❌ Invalid password")
    
    st.markdown("---")
    if st.button("← Back to Portal"):
        st.session_state.show_admin = False
        st.rerun()

def admin_panel():
    """Admin panel with all management features"""
    st.markdown("""
    <div class="admin-header">
        <h1>🔧 Admin Dashboard</h1>
        <p>Certificate Management & Analytics Portal</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Admin navigation
    col1, col2, col3 = st.columns([1, 1, 1])
    with col1:
        if st.button("← Back to Portal"):
            st.session_state.show_admin = False
            st.rerun()
    with col3:
        if st.button("🚪 Logout"):
            st.session_state.admin_authenticated = False
            st.session_state.show_admin = False
            st.rerun()
    
    st.markdown("---")
    
    # Check if required files exist
    missing_files = []
    if not os.path.exists(TEMPLATE_PATH):
        missing_files.append(f"Template: {TEMPLATE_PATH}")
    if not os.path.exists(CSV_FILE):
        missing_files.append(f"CSV Data: {CSV_FILE}")
    
    if missing_files:
        st.error("❌ Missing required files:")
        for file in missing_files:
            st.error(f"  • {file}")
        st.info("Please ensure all required files are in the same directory as this script.")
        return
    
    # Generate certificates section
    st.markdown("### 🔄 Certificate Generation")
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.info("Generate certificates from CSV data using the SIH template")
    
    with col2:
        if st.button("🔄 Generate Certificates", help="Generate certificates from CSV data"):
            with st.spinner("Generating certificates..."):
                generated_count, total_count = generate_certificates()
                if generated_count > 0:
                    st.success(f"✅ Generated {generated_count} certificates from {total_count} entries!")
                    # Clear cache to reload data
                    st.cache_data.clear()
                    st.session_state.certificates_loaded = False
                    st.rerun()
                else:
                    st.error("❌ No certificates were generated. Check your template and CSV files.")
    
    # Load participants data for admin view
    if not st.session_state.certificates_loaded:
        with st.spinner("Loading certificate data..."):
            st.session_state.participants_data = load_participants_data()
            st.session_state.certificates_loaded = True
    
    participants_data = st.session_state.participants_data
    
    # Statistics section
    st.markdown("### 📊 Portal Statistics")
    if participants_data:
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.markdown("""
            <div class="stats-box">
                <span class="stats-number">{}</span>
                <div class="stats-label">Total Certificates</div>
            </div>
            """.format(len(participants_data)), unsafe_allow_html=True)
        
        with col2:
            # Calculate file sizes
            total_size = sum(os.path.getsize(p['filepath']) for p in participants_data if os.path.exists(p['filepath']))
            total_size_mb = total_size / (1024 * 1024)
            st.markdown("""
            <div class="stats-box">
                <span class="stats-number">{:.1f} MB</span>
                <div class="stats-label">Total File Size</div>
            </div>
            """.format(total_size_mb), unsafe_allow_html=True)
        
        with col3:
            # CSV info
            if os.path.exists(CSV_FILE):
                df = pd.read_csv(CSV_FILE)
                st.markdown("""
                <div class="stats-box">
                    <span class="stats-number">{}</span>
                    <div class="stats-label">CSV Entries</div>
                </div>
                """.format(len(df)), unsafe_allow_html=True)
        
        # Participant list
        st.markdown("### 👥 Participant List")
        
        # Search and filter
        search_filter = st.text_input("🔍 Filter participants:", placeholder="Search by name...")
        
        filtered_participants = participants_data
        if search_filter:
            filtered_participants = [p for p in participants_data if search_filter.lower() in p['name'].lower()]
        
        # Display participants in a table format
        if filtered_participants:
            st.write(f"Showing {len(filtered_participants)} of {len(participants_data)} participants")
            
            # Create a more compact view
            for i, participant in enumerate(filtered_participants[:20]):  # Limit to first 20
                with st.expander(f"📋 {participant['name']}", expanded=False):
                    col1, col2 = st.columns([2, 1])
                    
                    with col1:
                        st.write(f"**Name:** {participant['name']}")
                        st.write(f"**File:** {participant['filename']}")
                        if os.path.exists(participant['filepath']):
                            file_size = os.path.getsize(participant['filepath']) / 1024
                            st.write(f"**Size:** {file_size:.1f} KB")
                    
                    with col2:
                        if os.path.exists(participant['filepath']):
                            with open(participant['filepath'], "rb") as file:
                                st.download_button(
                                    label="📥 Download",
                                    data=file.read(),
                                    file_name=participant['filename'],
                                    mime="image/png",
                                    key=f"admin_download_{i}",
                                    use_container_width=True
                                )
            
            if len(filtered_participants) > 20:
                st.info(f"Showing first 20 results. Use filter to narrow down the list.")
        
        # Bulk operations
        st.markdown("### 📦 Bulk Operations")
        col1, col2 = st.columns(2)
        
        with col1:
            if st.button("📦 Download All Certificates", use_container_width=True):
                try:
                    with tempfile.NamedTemporaryFile(delete=False, suffix='.zip') as tmp_file:
                        with zipfile.ZipFile(tmp_file.name, 'w') as zip_file:
                            for participant in participants_data:
                                if os.path.exists(participant['filepath']):
                                    zip_file.write(
                                        participant['filepath'],
                                        f"{participant['name'].replace(' ', '_')}_certificate.png"
                                    )
                        
                        with open(tmp_file.name, 'rb') as f:
                            st.download_button(
                                label="📥 Download ZIP File",
                                data=f.read(),
                                file_name="all_certificates.zip",
                                mime="application/zip",
                                use_container_width=True
                            )
                except Exception as e:
                    st.error(f"Error creating ZIP file: {e}")
        
        with col2:
            if st.button("🔄 Refresh Data", use_container_width=True):
                st.cache_data.clear()
                st.session_state.certificates_loaded = False
                st.rerun()
        
        # CSV Preview
        st.markdown("### 📄 CSV Data Preview")
        if os.path.exists(CSV_FILE):
            df_preview = pd.read_csv(CSV_FILE)
            st.dataframe(df_preview, use_container_width=True)
        
    else:
        st.warning("No certificates found. Generate certificates first.")
@st.cache_data
def load_participants_data():
    """Load participant data from certificate files"""
    participants = []
    
    if not os.path.exists(OUTPUT_DIR):
        return []
    
    # Get all certificate files
    certificate_files = [f for f in os.listdir(OUTPUT_DIR) if f.endswith('_certificate.png')]
    
    for filename in certificate_files:
        # Extract name from filename
        name = filename.replace('_certificate.png', '').replace('_', ' ').strip()
        if name and name.lower() != 'name':  # Skip empty names and header
            participants.append({
                'name': name,
                'filename': filename,
                'filepath': os.path.join(OUTPUT_DIR, filename)
            })
    
    return participants

@st.cache_data
def search_participants(query, participants_data, threshold=70):
    """Search participants using fuzzy matching"""
    if not query or not participants_data:
        return []
    
    # Extract names for searching
    names = [p['name'] for p in participants_data]
    
    # Use fuzzy matching to find similar names
    matches = process.extract(query, names, scorer=fuzz.partial_ratio, limit=20)
    
    # Filter matches above threshold
    filtered_matches = [match for match in matches if match[1] >= threshold]
    
    # Return participant data for matches
    results = []
    for match_name, score in filtered_matches:
        for participant in participants_data:
            if participant['name'] == match_name:
                results.append({**participant, 'match_score': score})
                break
    
    return sorted(results, key=lambda x: x['match_score'], reverse=True)

def main():
    # Check if admin page should be shown
    if st.session_state.show_admin:
        if not st.session_state.admin_authenticated:
            admin_login()
            return
        else:
            admin_panel()
            return
    
    # Header with SIH Branding and Admin Access
    col1, col2 = st.columns([6, 1])
    
    with col1:
        st.markdown("""
        <div class="main-header">
            <div class="floating-element" style="top: 20px; right: 30px; font-size: 2rem;">🎓</div>
            <div class="floating-element" style="top: 40px; left: 50px; font-size: 1.5rem;">⭐</div>
            <div class="floating-element" style="bottom: 30px; right: 60px; font-size: 1.8rem;">🏆</div>
            <h1>Certificate Portal</h1>
            <h2>Digital Achievement Hub</h2>
            <p>🌟 Search, View & Download Your Certificates 🌟</p>
            <p style="font-size: 1rem; margin-top: 1rem; opacity: 0.9;">Celebrating Success • Recognizing Excellence • Empowering Growth</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("<br><br>", unsafe_allow_html=True)
        if st.button("🔧 Admin", help="Access admin panel"):
            st.session_state.show_admin = True
            st.rerun()
    
    # Load participants data automatically for search
    if not st.session_state.certificates_loaded:
        st.session_state.participants_data = load_participants_data()
        st.session_state.certificates_loaded = True
    
    participants_data = st.session_state.participants_data
    
    # Enhanced Search Interface
    if not participants_data:
        # Getting Started Section with modern design
        st.markdown("""
        <div class="search-container">
            <h2 class="search-title">🚀 Welcome to Certificate Portal</h2>
            <p style="text-align: center; font-size: 1.2rem; color: #4a5568; margin-bottom: 2rem; font-weight: 300;">
                Your gateway to digital achievement certificates
            </p>
            <div class="feature-grid">
                <div class="feature-card">
                    <div class="feature-icon">🔍</div>
                    <h4>Smart Search</h4>
                    <p>Advanced search with typo tolerance</p>
                </div>
                <div class="feature-card">
                    <div class="feature-icon">⚡</div>
                    <h4>Instant Download</h4>
                    <p>High-quality certificates ready instantly</p>
                </div>
                <div class="feature-card">
                    <div class="feature-icon">🎆</div>
                    <h4>Celebration</h4>
                    <p>Confetti celebration on every download</p>
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)
        
        st.info("🔧 **Admin Note:** Certificates need to be generated first. Please contact the administrator.")
        return
    
    # Modern Search Interface
    st.markdown("""
    <div class="search-container">
        <h2 class="search-title">🔍 Find Your Certificate</h2>
        <p style="text-align: center; font-size: 1.2rem; color: #4a5568; margin-bottom: 2rem; font-weight: 300;">
            Enter your name below to search for your certificate. Our smart search handles typos and partial names!
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    # Search Controls
    col1, col2 = st.columns([3, 1])
    
    with col1:
        search_query = st.text_input(
            "🔍 Enter your name:",
            placeholder="Type your full name or part of it...",
            help="💡 Tip: You can search with partial names, different cases, or even with minor typos!"
        )
    
    with col2:
        search_threshold = st.slider(
            "🎯 Search Sensitivity", 
            min_value=50, 
            max_value=95, 
            value=70,
            help="Lower values find more results with typos. Higher values require closer matches."
        )
    
    # Enhanced Search Results
    if search_query and participants_data:
        with st.spinner("🔍 Searching certificates..."):
            search_results = search_participants(search_query, participants_data, search_threshold)
        
        if search_results:
            # Results Header with modern styling
            st.markdown(f"""
            <div class="glass-card" style="background: linear-gradient(135deg, rgba(16, 185, 129, 0.1) 0%, rgba(5, 150, 105, 0.1) 100%); 
                        border: 1px solid rgba(16, 185, 129, 0.3);">
                <h3 style="color: #059669; margin: 0; text-align: center;">
                    🎉 Found {len(search_results)} certificate(s) for "{search_query}"
                </h3>
            </div>
            """, unsafe_allow_html=True)
            
            # Display results
            for i, participant in enumerate(search_results):
                with st.expander(
                    f"🏆 {participant['name']}",
                    expanded=(i == 0)  # Expand first result by default
                ):
                    # Add hidden data attribute for JavaScript to access
                    st.markdown(f'<div style="display:none" data-participant-name="{participant["name"]}" data-match-score="{participant["match_score"]}"></div>', unsafe_allow_html=True)
                    col1, col2 = st.columns([3, 1])
                    
                    with col1:
                        # Display certificate image
                        try:
                            if os.path.exists(participant['filepath']):
                                image = Image.open(participant['filepath'])
                                st.image(image, caption=f"Certificate for {participant['name']}", use_column_width=True)
                            else:
                                st.error("Certificate file not found")
                        except Exception as e:
                            st.error(f"Error loading certificate image: {e}")
                    
                    with col2:
                        st.markdown("### Certificate Details")
                        st.write(f"**Name:** {participant['name']}")
                        st.write(f"**Match Score:** {participant['match_score']}%")
                        st.write(f"**File:** {participant['filename']}")
                        
                        # Download button
                        if os.path.exists(participant['filepath']):
                            with open(participant['filepath'], "rb") as file:
                                st.download_button(
                                    label="📥 Download Certificate",
                                    data=file.read(),
                                    file_name=f"{participant['name'].replace(' ', '_')}_certificate.png",
                                    mime="image/png",
                                    key=f"download_{i}"
                                )
        else:
            st.warning(f"🔍 No certificates found for '{search_query}'. Try:")
            st.info("• Check spelling\n• Use partial name\n• Lower the search sensitivity\n• Try different name variations")
    
    # Modern Footer
    st.markdown("""
    <div class="footer">
        <div style="text-align: center;">
            <h3>🎆 Certificate Portal</h3>
            <p style="opacity: 0.9; font-size: 1.1rem;">Digital Achievement Hub - Celebrating Success</p>
            <p style="font-size: 1rem; margin-top: 1rem;">🚀 Powered by Streamlit • 🌟 Built with Excellence • 🌍 Made for Everyone</p>
            <p style="font-size: 0.9rem; opacity: 0.8;">© 2024 Certificate Portal - Empowering Digital Achievement</p>
        </div>
    </div>
    """, unsafe_allow_html=True)

if __name__ == "__main__":
    # Add loading animation
    if 'show_welcome' not in st.session_state:
        st.session_state.show_welcome = True
        with st.spinner("🚀 Loading SIH Certificate Portal..."):
            time.sleep(1)  # Brief loading animation
    
    main()