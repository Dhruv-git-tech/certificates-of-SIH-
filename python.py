from PIL import Image, ImageDraw, ImageFont
import pandas as pd
import os

# --- CONFIG ---
TEMPLATE_PATH = "Copy of Final SIH certificate Templates.png"  # your Canva exported PNG
FONT_PATH = "Pinyon script.ttf"  # path to a .ttf font file
OUTPUT_DIR = "generated_certificates"
CSV_FILE = "Untitled spreadsheet - Sheet2.csv"  # must have a column 'Name'
TEXT_POSITION = (600, 450)  # adjust (x, y) for where name should appear
FONT_SIZE = 100  # Increased for larger template
# --------------

# Load template and get dimensions for better positioning
template = Image.open(TEMPLATE_PATH)
template_width, template_height = template.size
print(f"Template dimensions: {template_width}x{template_height}")

# Adjust text position and font size based on template size
if template_width > 1500:  # Large template
    TEXT_POSITION = (template_width // 2, int(template_height * 0.6))  # Lower position for name
    FONT_SIZE = 120
else:
    TEXT_POSITION = (template_width // 2, template_height // 2)  # Center by default

# Create output dir
os.makedirs(OUTPUT_DIR, exist_ok=True)

# Load participants
df = pd.read_csv(CSV_FILE)
print(f"Processing {len(df)} participants...")

# Loop participants
for i, name in enumerate(df['Name']):
    try:
        # Skip empty names or header text
        if pd.isna(name) or str(name).strip() == '' or str(name).strip().lower() == 'name':
            continue
            
        print(f"Processing {i+1}/{len(df)}: {name}")
        img = template.copy()
        draw = ImageDraw.Draw(img)
        
        # Try to load the specified font, fallback to default if not available
        try:
            font = ImageFont.truetype(FONT_PATH, FONT_SIZE)
        except:
            font = ImageFont.load_default()
        
        # Clean the name for safe text rendering
        clean_name = str(name).strip()
        
        # Draw name
        draw.text(TEXT_POSITION, clean_name, font=font, fill="black", anchor="mm")  # mm = center
        
        # Save certificate with safe filename
        safe_filename = clean_name.replace(' ', '_').replace('/', '_').replace('\\', '_')
        filename = f"{OUTPUT_DIR}/{safe_filename}_certificate.png"
        img.save(filename)
        
    except Exception as e:
        print(f"Error processing {name}: {e}")
        continue

print("✅ Certificates generated in", OUTPUT_DIR)