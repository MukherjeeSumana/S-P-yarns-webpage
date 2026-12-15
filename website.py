import streamlit as st
from pathlib import Path
from urllib.parse import quote
from PIL import Image
from PIL import ImageOps
from PIL import Image, ImageOps
import plotly.graph_objects as go
import streamlit.components.v1 as components
import base64
import fitz
import json

BASE_DIR = Path(__file__).parent
gallery_path = BASE_DIR / "assets" / "gallery"

# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="S.P. YARNS | Textile Manufacturer & Exporter",
    page_icon="🧵",
    layout="wide"
)

# ==========================================
# CUSTOM CSS
# ==========================================

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Montserrat:wght@400;500;600;700;800&family=Poppins:wght@300;400;500;600&display=swap');

/* GENERAL */

html, body, [class*="css"] {
    font-family: 'Poppins', sans-serif;
}

.stApp {
    background-color: #F8F9FC;
}

#MainMenu, footer, header {
    visibility: hidden;
}

.block-container {
    padding-top: 1rem;
    padding-bottom: 0rem;
    max-width: 1400px;
}

/* BRAND */

.brand {
    font-family: 'Montserrat', sans-serif;
    font-size: 34px;
    font-weight: 800;
    color: #102B4E;
    letter-spacing: 2px;
}

.brand span {
    color: #C9A44C;
}

/* NAVIGATION */

.nav-text {
    color: #102B4E;
    font-weight: 600;
    text-align: center;
    padding-top: 12px;
}

/* HERO */

.hero {
    background: linear-gradient(110deg, #0B1F38, #173D63);
    padding: 90px 55px;
    border-radius: 12px;
    color: white;
    margin-top: 20px;
    width: 100%;
    box-sizing: border-box;
}

.hero h1 {
    font-family: 'Montserrat', sans-serif;
    font-size: 48px;
    font-weight: 800;
    color: white;
    line-height: 1.25;
}

.hero h3 {
    color: #D8B96C;
    font-weight: 500;
}

.hero p {
    font-size: 17px;
    color: #E1E8F0;
    line-height: 1.8;
}

@media screen and (max-width: 768px) {
    .hero {
        padding: 40px 22px;
    }

    .hero h1 {
        font-size: 30px;
    }

    .hero p {
        font-size: 14px;
    }

    .hero-buttons {
        flex-wrap: wrap;
    }
}

/* SECTION HEADINGS */

.section-title {
    color: #102B4E;
    font-family: 'Montserrat', sans-serif;
    font-size: 30px;
    font-weight: 800;
    text-align: center;
}

.section-subtitle {
    color: #68778A;
    text-align: center;
    font-size: 15px;
    margin-bottom: 35px;
}

/* PRODUCT CARDS */

.product-card {
    background: white;
    padding: 25px;
    border-radius: 12px;
    border: 1px solid #E5EAF0;
    text-align: center;
    min-height: 170px;
    box-shadow: 0px 3px 12px rgba(0,0,0,0.04);
}

.product-card h3 {
    color: #102B4E;
    font-size: 19px;
}

.product-card p {
    color: #718096;
    font-size: 13px;
}

/* ABOUT */

.about-box {
    background: white;
    padding: 35px;
    border-radius: 12px;
    line-height: 1.9;
    color: #536174;
    border-left: 5px solid #C9A44C;
}

/* WHY CHOOSE US */

.feature-container {
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 20px;
    margin-top: 35px;
    margin-bottom: 45px;
}

.feature-card {
    background: white;
    padding: 28px 20px;
    border-radius: 12px;
    text-align: center;
    border: 1px solid #E5EAF0;
    box-shadow: 0 4px 15px rgba(0,0,0,0.05);
    transition: 0.3s ease;
    height: 300px;
box-sizing: border-box;
display: flex;
flex-direction: column;
justify-content: center;
}

.feature-card:hover {
    transform: translateY(-6px);
    box-shadow: 0 8px 22px rgba(0,0,0,0.10);
}

.feature-card h3 {
    color: #102B4E;
    font-size: 19px;
    margin-bottom: 12px;
}

.feature-card p {
    color: #64748B;
    font-size: 14px;
    line-height: 1.7;
}

/* CONTACT US */

.contact-container {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 20px;
    margin: 35px 0;
}

.contact-card {
    background: white;
    padding: 28px 20px;
    border-radius: 12px;
    text-align: center;
    border: 1px solid #E5EAF0;
    box-shadow: 0 4px 15px rgba(0,0,0,0.05);
}

.contact-card h3 {
    color: #102B4E;
    margin-bottom: 15px;
}

.contact-card p {
    color: #64748B;
    font-size: 14px;
    line-height: 1.7;
}

/* PROFESSIONAL FOOTER */

.footer {
    background: #102B4E;
    color: white;
    text-align: left;
    padding: 55px 35px 25px;
    border-radius: 14px;
    margin-top: 35px;
    box-sizing: border-box;
}

/* THREE-COLUMN LAYOUT */

.footer > div:first-child {
    display: grid;
    grid-template-columns: repeat(3, minmax(0, 1fr));
    gap: 45px;
    text-align: left;
    align-items: start;
}

.footer h2 {
    color: #FFFFFF;
    font-size: 32px;
    margin-bottom: 12px;
}

.footer h3 {
    color: #C9A44C;
    margin-bottom: 22px;
}

.footer p {
    color: #D5DCE5;
    line-height: 1.8;
}

.footer a {
    color: #FFFFFF;
    text-decoration: none;
}

.footer a:hover {
    color: #C9A44C;
}

/* TABLET */

@media screen and (max-width: 768px) {
    .footer {
        padding: 35px 22px;
    }

    .footer > div:first-child {
        grid-template-columns: repeat(2, minmax(0, 1fr));
        gap: 25px;
    }
}

/* MOBILE */

@media screen and (max-width: 480px) {
    .footer {
        padding: 30px 18px !important;
    }

    .footer > div:first-child {
        grid-template-columns: 1fr;
        gap: 20px;
        text-align: center;
    }

    .footer h2 {
        font-size: 27px !important;
    }
}
/* MOBILE */

@media screen and (max-width: 480px) {
    .footer {
        padding: 30px 18px !important;
    }

    .footer > div:first-child {
        grid-template-columns: 1fr;
        gap: 20px;
        text-align: center;
    }

    .footer h2 {
        font-size: 27px !important;
    }
}

/* ENQUIRY SUBMIT BUTTON */

div[data-testid="stFormSubmitButton"] button {
    background: linear-gradient(90deg, #102B4E, #C9A44C) !important;
    color: white !important;
    border: none !important;
    border-radius: 10px !important;
    min-height: 52px !important;
    font-size: 17px !important;
    font-weight: 700 !important;
    letter-spacing: 0.5px !important;
    transition: all 0.3s ease !important;
    box-shadow: 0 5px 15px rgba(16, 43, 78, 0.20) !important;
}

div[data-testid="stFormSubmitButton"] button:hover {
    background: #C9A44C !important;
    color: #102B4E !important;
    transform: translateY(-2px);
}
/* ==========================================
   MOBILE RESPONSIVE DESIGN
========================================== */

@media only screen and (max-width: 768px) {

    .block-container {
        padding-left: 15px !important;
        padding-right: 15px !important;
    }

    .navbar {
        flex-direction: column;
        text-align: center;
        gap: 15px;
    }

    .nav-links {
        display: flex;
        flex-wrap: wrap;
        justify-content: center;
        gap: 12px;
    }

    .hero {
        padding: 35px 20px;
        text-align: center;
    }

    .hero h1 {
        font-size: 30px !important;
    }

    .section-title {
        font-size: 25px !important;
        padding: 0 10px;
    }

    .section-subtitle {
        font-size: 14px !important;
        padding: 0 15px;
    }

    .feature-card {
        height: auto !important;
        min-height: 220px;
        padding: 22px 15px;
        margin-bottom: 15px;
    }

    .feature-card h3 {
        font-size: 16px;
    }

    .contact-card {
        margin-bottom: 15px;
        padding: 20px 15px;
    }

    .footer {
        padding: 30px 15px;
    }

    .hero-buttons {
        flex-wrap: wrap;
        justify-content: center;
    }

    .about-box {
        height: auto !important;
        min-height: 0 !important;
        padding: 22px !important;
        overflow: visible;
    }

    .st-key-about_journey_image img {
        height: auto !important;
        max-height: 450px;
        object-fit: cover;
    }
}

@media only screen and (max-width: 480px) {

    .section-title {
        font-size: 23px !important;
    }

    .hero h1 {
        font-size: 26px !important;
    }

    .brand {
        font-size: 25px;
    }

    .feature-card {
        min-height: 180px;
    }

    .contact-card h3 {
        font-size: 18px;
    }

    .footer {
        padding: 25px 12px;
    }
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# HEADER
# ==========================================

logo_path = BASE_DIR / "assets" / "sp_yarns_logo.png"

header_col1, header_col2, header_col3 = st.columns(
    [0.85, 3.2, 4.5]
)

# CIRCULAR LOGO
with header_col1:
    if logo_path.exists():
        st.image(str(logo_path), width=105)
    else:
        st.warning("Logo not found!")



# COMPANY NAME AND TAGLINE
with header_col2:
    st.markdown("""<div style="padding-top:15px; line-height:1.3;">

<div style="font-size:44px; font-weight:800; letter-spacing:1px; white-space:nowrap;">
<span style="color:#172F7A;">S.P.</span>
<span style="color:#C51F2A;">YARNS</span>
</div>

<div style="color:#172F7A; font-size:16px; font-weight:600; font-style:italic; margin-top:8px;">
Fine Yarn... Finner Fabric ... Finest Clothing
</div>

<div style="color:#555555; font-size:13px; font-weight:600; margin-top:7px;">
EXPORTER OF RAW COTTON, YARNS AND FABRICS
</div>

</div>""", unsafe_allow_html=True)

# NAVIGATION MENU
with header_col3:
    st.markdown("""
    <div style="
        display:flex;
        justify-content:flex-end;
        align-items:center;
        flex-wrap:wrap;
        gap:17px;
        padding-top:39px;
    ">
        <a href="#home">HOME</a>
        <a href="#about">ABOUT US</a>
        <a href="#products">PRODUCTS</a>
        <a href="#quality">QUALITY</a>
        <a href="#leadership">LEADERSHIP</a>
        <a href="#contact">CONTACT</a>
    </div>
    """, unsafe_allow_html=True)

# =====================================================
# PREMIUM HERO BANNER - S.P. YARNS
# =====================================================

team_photo_path = BASE_DIR / "assets" / "team_photo.webp"

with open(team_photo_path, "rb") as image_file:
    team_photo_base64 = base64.b64encode(
        image_file.read()
    ).decode("utf-8")



hero_html = f"""
<!DOCTYPE html>
<html>
<head>

<style>

* {{
    box-sizing: border-box;
}}

html, body {{
    margin: 0;
    padding: 0;
    width: 100%;
    background: transparent;
    font-family: Arial, sans-serif;
}}

/* MAIN HERO */

.hero-premium {{
    position: relative;
    width: 100%;
    height: 620px;
    overflow: hidden;
    border-radius: 25px;
    background: #0B2340;
    box-shadow: 0 10px 30px rgba(0,0,0,0.12);
}}

/* TEAM PHOTO */

.hero-photo {{
    position: absolute;
    top: 0;
    right: 0;
    width: 62%;
    height: 100%;
    display: block;
    object-fit: cover;
    object-position: left center;
    z-index: 0;
    margin: 0;
    padding: 0;
}}

/* CURVED NAVY PANEL */

.hero-shape {{
    position: absolute;
    inset: 0;
    width: 100%;
    height: 100%;
    z-index: 1;
    pointer-events: none;
}}

.hero-content {{
    position: absolute;
    z-index: 3;
    top: 0;
    left: 0;
    width: 46%;
    height: 100%;
    padding: 45px 35px 45px 50px;
    display: flex;
    flex-direction: column;
    justify-content: center;
}}
/* HERO PARAGRAPH */

.hero-content p {{
    color: #FFFFFF;
    font-size: 16px;
    line-height: 1.9;
    max-width: 520px;
    margin: 0;
}}
/* BUTTONS */

.hero-buttons {{
    display: flex;
    gap: 18px;
    margin-top: 30px;
    flex-wrap: wrap;
}}

.hero-btn {{
    display: inline-flex;
    align-items: center;
    justify-content: center;
    gap: 10px;
    padding: 16px 23px;
    border-radius: 11px;
    text-decoration: none !important;
    font-size: 15px;
    font-weight: 700;
    transition: all 0.3s ease;
}}

.hero-btn-primary {{
    background: #F2C94C;
    color: #102B49 !important;
    border: 2px solid #F2C94C;
}}

.hero-btn-secondary {{
    background: transparent;
    color: #FFFFFF !important;
    border: 2px solid #FFFFFF;
}}

.hero-btn:hover {{
    transform: translateY(-3px);
    opacity: 0.9;
}}

/* DECORATIVE WAVES */

.hero-waves {{
    position: absolute;
    left: 0;
    bottom: 0;
    width: 39%;
    height: 125px;
    z-index: 2;
    opacity: 0.65;
    pointer-events: none;
}}

/* SLIDER DOTS */

.hero-dots {{
    position: absolute;
    bottom: 27px;
    left: 48%;
    z-index: 4;
    display: flex;
    gap: 12px;
}}

.hero-dot {{
    width: 19px;
    height: 19px;
    border-radius: 50%;
    background: #FFFFFF;
    border: 2px solid #FFFFFF;
}}

.hero-dot.active {{
    background: #F2C94C;
    border-color: #F2C94C;
}}
/* DESKTOP PARAGRAPH STYLING */

.hero-content p {{
    color: #FFFFFF;
    font-size: 16px;
    line-height: 1.9;
    max-width: 520px;
    margin: 0;
}}
/* HERO HEADING COLOURS */

.hero-content h1 {{
    color: #FFFFFF !important;
}}

.hero-content h3 {{
    color: #FFFFFF !important;
}}
/* TABLET */

@media (max-width: 900px) {{

    .hero-premium {{
        height: 560px;
    }}

    .hero-content {{
        width: 51%;
        padding: 30px 20px 40px 30px;
    }}

    .hero-content h1 {{
        font-size: 32px;
    }}

    .hero-content h3 {{
        font-size: 22px;
    }}

    .hero-content p {{
        font-size: 14px;
    }}

    .hero-btn {{
        padding: 12px 15px;
        font-size: 12px;
    }}
}}

/* MOBILE */

@media (max-width: 600px) {{

    .hero-premium {{
        height: auto;
        display: flex;
        flex-direction: column;
        border-radius: 15px;
    }}

    .hero-photo {{
        position: relative;
        width: 100%;
        height: 280px;
        object-fit: contain;
        order: 2;
    }}

    .hero-shape {{
        display: none;
    }}

    .hero-content {{
        position: relative;
        width: 100%;
        height: auto;
        padding: 35px 23px;
        background: #0B2340;
        order: 1;
    }}

    .hero-content h1 {{
        font-size: 28px;
    }}

    .hero-content h3 {{
        font-size: 21px;
    }}

    .hero-content p {{
        font-size: 14px;
    }}

    .hero-waves,
    .hero-dots {{
        display: none;
    }}

    .hero-buttons {{
        gap: 10px;
    }}

    .hero-btn {{
        padding: 12px 14px;
        font-size: 12px;
    }}
}}

</style>

</head>

<body>

<div class="hero-premium">

    <!-- TEAM PHOTO -->

    <img
        class="hero-photo"
        src="data:image/png;base64,{team_photo_base64}"
        alt="S.P. YARNS Team"
    >

    


<!-- PREMIUM SWEEPING GOLD CURVE -->

<svg
    class="hero-shape"
    viewBox="0 0 1500 620"
    preserveAspectRatio="none"
>

    <!-- NAVY PANEL -->
    <path
        d="
            M0 0
            H760
            C680 100 700 280 590 445
            C500 555 365 610 250 620
            H0 Z
        "
        fill="#0B2340"
    />

   <!-- OUTER GOLD CURVE -->
<path
    d="
        M760 0
        C700 110 710 280 600 445
        C510 555 390 610 280 620
    "
    fill="none"
    stroke="#D6A928"
    stroke-width="8"
    stroke-linecap="round"
/>

<!-- INNER GOLD HIGHLIGHT -->
<path
    d="
        M770 0
        C710 110 720 280 610 445
        C520 555 400 610 290 620
    "
    fill="none"
    stroke="#F2C94C"
    stroke-width="2"
    stroke-linecap="round"
/>

</svg>
    <!-- HERO CONTENT -->

    <div class="hero-content">

        <h1>
            QUALITY THREADS.<br>
            GLOBAL CONNECTIONS.
        </h1>

        <h3>Welcome to S.P. YARNS</h3>

        <p>
            Your trusted partner for cotton yarn and fabric exports.
            Building on the legacy of S.P. GROUP since 1991,
            we connect quality textile solutions with domestic
            and international buyers.
        </p>

        <!-- BUTTONS -->

        <div class="hero-buttons">

            <a
                href="https://wa.me/919903569627"
                target="_blank"
                class="hero-btn hero-btn-primary"
            >
                ✉ CONTACT US
            </a>

            <a
                href="mailto:spycott@gmail.com"
                class="hero-btn hero-btn-secondary"
            >
                ➤ SEND ENQUIRY
            </a>

        </div>

    </div>

    <!-- DECORATIVE WAVES -->

    <svg
        class="hero-waves"
        viewBox="0 0 600 150"
    >

        <path
            d="M0 90 C150 10 250 150 400 75 S550 30 600 70"
            fill="none"
            stroke="#1676A8"
            stroke-width="3"
        />

        <path
            d="M0 115 C150 35 250 175 400 100 S550 55 600 95"
            fill="none"
            stroke="#1676A8"
            stroke-width="2"
        />

        <path
            d="M0 135 C150 55 250 195 400 120 S550 75 600 115"
            fill="none"
            stroke="#1676A8"
            stroke-width="2"
        />

    </svg>

    <!-- CAROUSEL DOTS -->

    <div class="hero-dots">

        <span class="hero-dot active"></span>
        <span class="hero-dot"></span>
        <span class="hero-dot"></span>

    </div>

</div>

</body>
</html>
"""

# =====================================================
# DISPLAY HERO BANNER
# =====================================================

components.html(
    hero_html,
    height=640,
    scrolling=False
)





# ==========================================
# BUSINESS HIGHLIGHTS
# ==========================================

st.markdown("""
<div style="text-align:center; margin:45px 0 25px 0;">
    <h2 style="color:#102B4E;">S.P. YARNS AT A GLANCE</h2>
    <p style="color:#777;">Our journey, products and business reach.</p>
</div>
""", unsafe_allow_html=True)

col1, col2, col3, col4 = st.columns(4)

card_style = """
background:#FFFFFF;
border:1px solid #E1E4E8;
border-radius:12px;
padding:25px 15px;
height:245px;
box-sizing:border-box;
text-align:center;
display:flex;
flex-direction:column;
align-items:center;
justify-content:flex-start;
box-shadow:0 4px 12px rgba(0,0,0,0.05);
"""

with col1:
    st.markdown(f"""
    <div style="{card_style}">
        <h2 style="color:#C9A44C; margin:5px 0 18px;">1991</h2>
        <h4 style="color:#102B4E; min-height:35px; margin:0 0 12px;">
            GROUP LEGACY
        </h4>
        <p style="color:#777; margin:0;">
            Building on the legacy of S.P. GROUP.
        </p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown(f"""
    <div style="{card_style}">
        <h2 style="color:#C9A44C; margin:5px 0 18px;">03</h2>
        <h4 style="color:#102B4E; min-height:35px; margin:0 0 12px;">
            PRODUCT RANGE
        </h4>
        <p style="color:#777; margin:0;">
            Yarn, Fabrics and Garments.
        </p>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown(f"""
    <div style="{card_style}">
        <h2 style="color:#C9A44C; margin:5px 0 18px;">02</h2>
        <h4 style="color:#102B4E; min-height:35px; margin:0 0 12px;">
            MARKET REACH
        </h4>
        <p style="color:#777; margin:0;">
            Domestic and international buyers.
        </p>
    </div>
    """, unsafe_allow_html=True)

with col4:
    st.markdown(f"""
    <div style="{card_style}">
        <h2 style="color:#C9A44C; margin:5px 0 18px; font-size:27px;">
            YARN & FABRIC
        </h2>
        <h4 style="color:#102B4E; min-height:35px; margin:0 0 12px;">
            EXPORT FOCUS
        </h4>
        <p style="color:#777; margin:0;">
            Textile sourcing solutions.
        </p>
    </div>
    """, unsafe_allow_html=True)

st.markdown("---")

# ==========================================
# ABOUT S.P. YARNS
# ==========================================
st.markdown('<div id="about"></div>', unsafe_allow_html=True)
about_col1, about_col2 = st.columns([1, 1], gap="small")

with about_col1:

    journey_image = BASE_DIR / "sp_group_journey.webp"

    if journey_image.exists():
        with st.container(key="about_journey_image"):
            st.image(
                str(journey_image),
                width="stretch"
            )
    else:
        st.error("Company journey image not found.")

with about_col2:
    st.markdown("""
<div class="about-box">

<h2 style="color:#102B4E;">A LEGACY BUILT ON EXPERIENCE</h2>

<p>
S.P. YARNS is part of S.P. GROUP, whose journey began in 1991.
Building on this legacy, we focus on exporting quality cotton
yarn and fabrics to domestic and international buyers.
</p>

<p>
With a focus on product quality and business relationships,
we aim to connect textile requirements with dependable
sourcing solutions.
</p>

<h3 style="color:#C9A44C;">OUR PRODUCT & ENQUIRY RANGE</h3>

<p>✓ Cotton Knitting Yarns</p>
<p>✓ Knitted Fabrics</p>
<p>✓ Woven Fabrics</p>
<p>✓ Knitted Garment Requirements</p>
<p>✓ Woven Garment Requirements</p>

<h3 style="color:#C9A44C;">OUR MARKET REACH</h3>

<p>Serving both domestic and international buyers.</p>

</div>
""", unsafe_allow_html=True)
    st.markdown('<div id="products"></div>', unsafe_allow_html=True)
# ==========================================
# INTERACTIVE PRODUCT CATALOGUE
# ==========================================

product_options = {
    "YARN": ["KNITTING", "WEAVING"],
    "FABRICS": ["KNITTED FABRICS", "WOVEN FABRICS"],
    "GARMENTS": ["KNITTED GARMENTS", "WOVEN GARMENTS"]
}

# ==========================================
# SESSION STATE
# ==========================================

if "product_step" not in st.session_state:
    st.session_state.product_step = "category"

if "selected_category" not in st.session_state:
    st.session_state.selected_category = ""

if "selected_subcategory" not in st.session_state:
    st.session_state.selected_subcategory = ""


# ==========================================
# RESET FUNCTION
# ==========================================

def reset_product_selection():
    st.session_state.product_step = "category"
    st.session_state.selected_category = ""
    st.session_state.selected_subcategory = ""


# ==========================================
# STAGE 1 - MAIN CATEGORIES
# ==========================================

# ==========================================
# STAGE 1 - MAIN CATEGORIES WITH IMAGES
# ==========================================

if st.session_state.product_step == "category":

    category_cols = st.columns(3)

    categories = [
        ("YARN", "Premium Cotton Yarn Solutions", "yarn.png"),
        ("FABRICS", "Knitted and Woven Fabric Solutions", "fabric.png"),
        ("GARMENTS", "Garment Requirements and Solutions", "garment.png")
    ]

    for i, (name, description, image_file) in enumerate(categories):

        with category_cols[i]:

                    # PRODUCT IMAGE
            image_path = gallery_path / image_file

            if image_path.exists():

                category_image = Image.open(image_path).convert("RGB")

                category_image = ImageOps.fit(
                    category_image,
                    (900, 520),
                    method=Image.Resampling.LANCZOS
                )

                st.image(
                    category_image,
                    width="stretch"
                )

            else:
                st.warning(f"Image not found: {image_file}")

            # CATEGORY DETAILS

                                   # CATEGORY DETAILS
            st.markdown(f"""
<div style="
    background:white;
    border:1px solid #D9DDE5;
    border-radius:12px;
    padding:20px;
    text-align:center;
    min-height:170px;
    box-shadow:0 4px 12px rgba(0,0,0,0.06);
">
    <h2 style="
        color:#173653;
        font-size:25px;
        margin:5px 0 15px 0;
    ">
        {name}
    </h2>
    <p style="color:#777; font-size:15px;">
        {description}
    </p>
</div>
""", unsafe_allow_html=True)

            # EXPLORE BUTTON
            if st.button(
                f"EXPLORE {name}",
                key=f"category_{name}",
                use_container_width=True
            ):

                st.session_state.selected_category = name

                st.session_state.product_step = "subcategory"

                st.rerun()
# ==========================================
# STAGE 2 - SUBCATEGORY SELECTION
# ==========================================

elif st.session_state.product_step == "subcategory":

    st.markdown(
        f"### SELECT {st.session_state.selected_category} TYPE"
    )

    subcategories = product_options[
        st.session_state.selected_category
    ]

    sub_cols = st.columns(len(subcategories))

    for i, subcategory in enumerate(subcategories):

        with sub_cols[i]:

            st.markdown(f"""
            <div style="
                background:white;
                border:1px solid #D9DDE5;
                border-radius:12px;
                padding:25px;
                text-align:center;
            ">
                <h3 style="color:#173653;">
                    {subcategory}
                </h3>
            </div>
            """, unsafe_allow_html=True)

            if st.button(
                f"SELECT {subcategory}",
                key=f"sub_{subcategory}",
                width="stretch"
            ):

                st.session_state.selected_subcategory = subcategory
                st.session_state.product_step = "form"

                st.rerun()

    st.write("")

    if st.button("← BACK TO CATEGORIES"):
        reset_product_selection()
        st.rerun()


## ==========================================
# STAGE 3 - CUSTOMER REQUIREMENT FORM
# ==========================================

elif st.session_state.product_step == "form":

    st.markdown("""
    <div style="text-align:center; padding:15px;">
        <h2 style="color:#173653;">PRODUCT ENQUIRY</h2>
        <p style="color:#777;">
            Tell us your requirements. Our team will get in touch with you.
        </p>
    </div>
    """, unsafe_allow_html=True)

    selected_category = st.session_state.selected_category
    selected_subcategory = st.session_state.selected_subcategory

    st.info(
        f"Selected Category: {selected_category}"
        + (
            f" | Selected Type: {selected_subcategory}"
            if selected_subcategory else ""
        )
    )

    st.markdown("### SHARE YOUR REQUIREMENTS")

    with st.form("customer_product_enquiry"):

        col1, col2 = st.columns(2)

        with col1:
            customer_name = st.text_input(
                "Full Name *",
                placeholder="Enter your name"
            )

            company_name = st.text_input(
                "Company Name",
                placeholder="Enter your company name"
            )

            email = st.text_input(
                "Email Address",
                placeholder="Enter your email"
            )

        with col2:
            phone = st.text_input(
                "WhatsApp / Contact Number *",
                placeholder="Enter your contact number"
            )

            quantity = st.text_input(
                "Required Quantity",
                placeholder="Example: 5000 KG"
            )

            destination = st.text_input(
                "Destination Country",
                placeholder="Enter destination country"
            )

        requirements = st.text_area(
            "Product Specifications / Requirements *",
            placeholder="Describe your product requirements, specifications, quality, composition, count, application, etc.",
            height=150
        )

        additional_requirements = st.text_area(
            "Additional Requirements",
            placeholder="Enter any other information you would like to share.",
            height=100
        )

        submitted = st.form_submit_button(
            "SUBMIT ENQUIRY VIA WHATSAPP",
            use_container_width=True
        )

    if submitted:

        if not customer_name.strip() or not phone.strip() or not requirements.strip():

            st.error(
                "Please fill in your Name, Contact Number and Product Requirements."
            )

        else:

            whatsapp_message = f"""
Hello S.P. YARNS,

I would like to enquire about your products.

Category: {selected_category}
Product Type: {selected_subcategory if selected_subcategory else "Others"}

Customer Name: {customer_name}
Company Name: {company_name}
Email: {email}
Contact Number: {phone}

Required Quantity: {quantity}
Destination Country: {destination}

Product Requirements:
{requirements}

Additional Requirements:
{additional_requirements}

Please contact me with further details.

Thank you.
"""

            whatsapp_url = (
                "https://wa.me/919903569627?text="
                + quote(whatsapp_message)
            )

            st.success("Your enquiry details are ready!")

            st.markdown(
                f"""
                <a href="{whatsapp_url}"
                target="_blank"
                style="
                    display:block;
                    text-align:center;
                    background:#C9A64B;
                    color:#102B4E;
                    padding:15px;
                    border-radius:8px;
                    text-decoration:none;
                    font-weight:bold;
                    margin-top:15px;
                ">
                💬 CONTINUE TO WHATSAPP
                </a>
                """,
                unsafe_allow_html=True
            )

    st.write("")

    if st.button("← CHANGE PRODUCT SELECTION"):
        reset_product_selection()
        st.rerun()
# WHATSAPP BUSINESS INTEGRATION
# ==========================================

st.markdown("---")

st.markdown("""
<h2 style="text-align:center; color:#102B4E;">
GET IN TOUCH WITH S.P. YARNS
</h2>
<p style="text-align:center;">
For product enquiries, pricing and business opportunities.
</p>
""", unsafe_allow_html=True)

whatsapp_number = "919903569627"

message = "Hello S.P. YARNS, I am interested in your yarn and fabric products. Please share your product catalogue."

whatsapp_url = (
    f"https://wa.me/{whatsapp_number}?text="
    + message.replace(" ", "%20")
)

st.link_button(
    "💬 Chat with S.P. YARNS on WhatsApp",
    whatsapp_url,
    use_container_width=True
)

# ==========================================
# FLIPBOOK CATALOGUE FUNCTION
# ==========================================

@st.cache_data(show_spinner=False)
def convert_pdf_to_images(pdf_bytes):

    pdf_document = fitz.open(
        stream=pdf_bytes,
        filetype="pdf"
    )

    images = []

    for page in pdf_document:

        matrix = fitz.Matrix(1.1, 1.1)

        pix = page.get_pixmap(
            matrix=matrix,
            alpha=False
        )

        image_bytes = pix.tobytes("jpeg")

        image_base64 = base64.b64encode(
            image_bytes
        ).decode("utf-8")

        images.append(
            f"data:image/jpeg;base64,{image_base64}"
        )

    pdf_document.close()

    return images


def display_flipbook(pdf_bytes, book_id):

    images = convert_pdf_to_images(pdf_bytes)

    images_json = json.dumps(images)

    html_code = f"""
    <!DOCTYPE html>
    <html>
    <head>

    <script src="https://cdn.jsdelivr.net/npm/page-flip@2.0.7/dist/js/page-flip.browser.min.js"></script>

    <style>

    body {{
        margin: 0;
        padding: 15px;
        background: #F8F9FC;
        font-family: Arial, sans-serif;
    }}

    .book-container {{
        display: flex;
        justify-content: center;
        align-items: center;
        width: 100%;
        min-height: 650px;
    }}

    #book-{book_id} {{
        margin: auto;
    }}

    .controls {{
        display: flex;
        justify-content: center;
        align-items: center;
        gap: 15px;
        margin-top: 20px;
    }}

    .controls button {{
        background: #102B4E;
        color: white;
        border: none;
        padding: 11px 24px;
        border-radius: 5px;
        cursor: pointer;
        font-weight: bold;
    }}

    .controls button:hover {{
        background: #C9A44C;
    }}

    #page-number-{book_id} {{
        color: #102B4E;
        font-weight: bold;
    }}

    </style>
    </head>

    <body>

    <div class="book-container">
        <div id="book-{book_id}"></div>
    </div>

    <div class="controls">

        <button onclick="previousPage_{book_id}()">
            ❮ PREVIOUS
        </button>

        <span id="page-number-{book_id}">
            Page 1
        </span>

        <button onclick="nextPage_{book_id}()">
            NEXT ❯
        </button>

    </div>

    <script>

    const images = {images_json};

    let pageFlip_{book_id};

    function initializeBook_{book_id}() {{

        if (typeof St === "undefined") {{

            document.getElementById(
                "book-{book_id}"
            ).innerHTML =
            "Flipbook library could not load. Check your internet connection.";

            return;
        }}

        pageFlip_{book_id} = new St.PageFlip(

            document.getElementById("book-{book_id}"),

            {{

                width: 420,
                height: 590,

                size: "stretch",

                minWidth: 280,
                maxWidth: 840,

                minHeight: 390,
                maxHeight: 1180,

                showCover: true,
                mobileScrollSupport: false,
                drawShadow: true,
                flippingTime: 1000,
                maxShadowOpacity: 0.5

            }}

        );

        pageFlip_{book_id}.loadFromImages(images);

        pageFlip_{book_id}.on("flip", function(e) {{

            document.getElementById(
                "page-number-{book_id}"
            ).innerText = "Page " + (e.data + 1);

        }});

    }}

    function previousPage_{book_id}() {{

        if (pageFlip_{book_id}) {{
            pageFlip_{book_id}.flipPrev();
        }}

    }}

    function nextPage_{book_id}() {{

        if (pageFlip_{book_id}) {{
            pageFlip_{book_id}.flipNext();
        }}

    }}

    window.addEventListener(
        "load",
        initializeBook_{book_id}
    );

    </script>

    </body>
    </html>
    """

    components.html(
        html_code,
        height=740,
        scrolling=False
    )


# ==========================================
# CATALOGUE SECTION HEADING
# ==========================================

st.html("""
<div style="text-align:center; padding:15px 0 30px 0;">
    ...
</div>
""")

# ==========================================
# CATALOGUE SECTION HEADING
# ==========================================

st.html("""
<div style="text-align:center; padding:15px 0 30px 0;">

<div style="color:#C9A44C; font-size:13px; font-weight:700; letter-spacing:4px; margin-bottom:12px;">
EXPLORE OUR COLLECTION
</div>

<h2 style="color:#102B4E; font-size:34px; font-weight:800; letter-spacing:1px; margin:0;">
OUR PRODUCT CATALOGUES
</h2>

<div style="width:65px; height:3px; background:#C9A44C; margin:18px auto; border-radius:5px;"></div>

<p style="color:#64748B; font-size:15px; max-width:700px; margin:auto; line-height:1.8;">
Explore our knitted and woven fabric collections through
our detailed product catalogues, showcasing our range,
quality and capabilities.
</p>

</div>
""")

# ==========================================
# CATALOGUE FILE PATHS
# ==========================================

catalogues = {

    "KNITTED FABRICS": (
        BASE_DIR / "catalogue" / "SP Yarns-Knitted Fabrics.pdf",
        "SP Yarns-Knitted Fabrics.pdf"
    ),

    "WOVEN FABRICS": (
        BASE_DIR / "catalogue" / "SP Group Woven Fabrics (1).pdf",
        "SP Group Woven Fabrics (1).pdf"
    )

}



# ==========================================
# PROFESSIONAL CATALOGUE TAB STYLING
# ==========================================

st.markdown("""
<style>

/* Catalogue Tab Container */
.stTabs [data-baseweb="tab-list"] {
    gap: 25px;
    border-bottom: 1px solid #E2E8F0;
    padding-bottom: 8px;
}

/* Individual Tabs */
.stTabs button[role="tab"] {
    color: #102B4E !important;
    font-size: 15px !important;
    font-weight: 700 !important;
    letter-spacing: 0.5px;
    padding: 12px 18px !important;
    background: transparent !important;
    border-radius: 6px 6px 0 0 !important;
    transition: all 0.3s ease;
}

/* Selected Tab */
.stTabs button[role="tab"][aria-selected="true"] {
    color: #C9A44C !important;
    background: #F8F9FC !important;
}

/* Gold Underline */
.stTabs [data-baseweb="tab-highlight"] {
    background-color: #C9A44C !important;
    height: 3px !important;
}

/* Hover Effect */
.stTabs button[role="tab"]:hover {
    color: #C9A44C !important;
}

/* Remove Default Focus Outline */
.stTabs button[role="tab"]:focus {
    outline: none !important;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# CATALOGUE FILES
# ==========================================

catalogues = {
    "KNITTED FABRICS": (
        BASE_DIR / "catalogue" / "SP Yarns-Knitted Fabrics.pdf",
        "SP Yarns-Knitted Fabrics.pdf",
        "knitted"
    ),

    "WOVEN FABRICS": (
        BASE_DIR / "catalogue" / "SP Group Woven Fabrics (1).pdf",
        "SP Group Woven Fabrics (1).pdf",
        "woven"
    ),

    "YARN CATALOGUE": (
        BASE_DIR / "catalogue" / "SP Group_Yarns (3).pdf",
        "SP Group_Yarns (3)(1).pdf",
        "yarn"
    )
}


# ==========================================
# MAIN CATALOGUE OPTIONS
# ==========================================

main_option = st.radio(
    "SELECT CATALOGUE",
    ["🧶 YARN", "🧵 FABRICS", "👕 GARMENTS"],
    horizontal=True,
    label_visibility="collapsed",
    key="main_catalogue_option"
)

st.markdown("---")


# ==========================================
# YARN CATALOGUE
# ==========================================

if main_option == "🧶 YARN":

    yarn_path = (
        BASE_DIR / "catalogue" / "SP Group_Yarns (3).pdf"
    )

    st.markdown("""
    <h3 style="text-align:center; color:#102B4E;">
        YARN CATALOGUE
    </h3>
    """, unsafe_allow_html=True)

    if yarn_path.exists():

        with open(yarn_path, "rb") as file:
            yarn_bytes = file.read()

        display_flipbook(
            yarn_bytes,
            book_id="yarn"
        )

        st.download_button(
            label="📥 DOWNLOAD YARN CATALOGUE",
            data=yarn_bytes,
            file_name="SP Group_Yarns (3)(1).pdf",
            mime="application/pdf",
            width="stretch",
            key="download_yarn_catalogue"
        )

    else:
        st.error("Yarn catalogue not found.")


# ==========================================
# FABRICS SUB-OPTIONS
# ==========================================

elif main_option == "🧵 FABRICS":

    fabric_option = st.radio(
        "SELECT FABRIC CATEGORY",
        ["KNITTED FABRICS", "WOVEN FABRICS"],
        horizontal=True,
        key="fabric_catalogue_option"
    )

    st.markdown("---")

    fabric_catalogues = {
        "KNITTED FABRICS": (
            BASE_DIR / "catalogue" / "SP Yarns-Knitted Fabrics.pdf",
            "SP Yarns-Knitted Fabrics.pdf",
            "knitted"
        ),

        "WOVEN FABRICS": (
            BASE_DIR / "catalogue" / "SP Group Woven Fabrics (1).pdf",
            "SP Group Woven Fabrics (1).pdf",
            "woven"
        )
    }

    pdf_path, download_name, book_id = fabric_catalogues[
        fabric_option
    ]

    st.markdown(f"""
    <h3 style="text-align:center; color:#102B4E;">
        {fabric_option}
    </h3>
    """, unsafe_allow_html=True)

    if pdf_path.exists():

        with open(pdf_path, "rb") as file:
            pdf_bytes = file.read()

        display_flipbook(
            pdf_bytes,
            book_id=book_id
        )

        st.download_button(
            label=f"📥 DOWNLOAD {fabric_option} CATALOGUE",
            data=pdf_bytes,
            file_name=download_name,
            mime="application/pdf",
            width="stretch",
            key=f"download_{book_id}_catalogue"
        )

    else:
        st.error(f"{download_name} not found.")


# ==========================================
# GARMENTS CATALOGUE
# ==========================================

elif main_option == "👕 GARMENTS":

    st.markdown("""
    <h3 style="
        text-align:center;
        color:#102B4E;
        font-size:25px;
        font-weight:700;
        margin-top:20px;
    ">
        GARMENT COLLECTION
    </h3>

    <p style="
        text-align:center;
        color:#64748B;
        font-size:15px;
        margin-bottom:25px;
    ">
        Explore our future knitted and woven garment concepts.
    </p>
    """, unsafe_allow_html=True)

    garment_pdf_path = (
        BASE_DIR / "catalogue" /
        "SP_YARNS_Future_Garment_Concept_Catalogue.pdf"
    )

    if garment_pdf_path.exists():

        with open(garment_pdf_path, "rb") as file:
            garment_pdf_bytes = file.read()

        display_flipbook(
            garment_pdf_bytes,
            book_id="garments"
        )

        st.download_button(
            label="📥 DOWNLOAD GARMENT CATALOGUE",
            data=garment_pdf_bytes,
            file_name="SP_YARNS_Future_Garment_Concept_Catalogue.pdf",
            mime="application/pdf",
            width="stretch",
            key="download_garments"
        )

    else:
        st.error("Garment catalogue PDF not found.")


# ==========================================
# END OF CATALOGUE SECTION
# ==========================================

st.markdown("---")
# ==========================================
# WHY CHOOSE S.P. YARNS
# ==========================================
st.markdown('<div id="quality"></div>', unsafe_allow_html=True)

st.markdown("---")

st.markdown("""
<div class="section-title">
WHY CHOOSE S.P. YARNS?
</div>

<div class="section-subtitle">
Building textile connections through quality and commitment.
</div>
""", unsafe_allow_html=True)

# FOUR BUSINESS STRENGTH CARDS

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.markdown("""
    <div class="feature-card">
        <h2>🧶</h2>
        <h3>Quality Yarn Range</h3>
        <p>
        Explore our cotton carded, combed and
        combed compact knitting yarn products.
        </p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="feature-card">
        <h2>🧵</h2>
        <h3>Fabric Solutions</h3>
        <p>
        Explore our knitted and woven fabric
        solutions for diverse textile requirements.
        </p>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="feature-card">
        <h2>👕</h2>
        <h3>Garment Solutions</h3>
        <p>
        Support for knitted and woven garment
        requirements and sourcing solutions.
        </p>
    </div>
    """, unsafe_allow_html=True)

with col4:
    st.markdown("""
    <div class="feature-card">
        <h2>🌍</h2>
        <h3>Global Connections</h3>
        <p>
        Connecting with domestic and international
        buyers through textile export solutions.
        </p>
    </div>
    """, unsafe_allow_html=True)

st.markdown("---")
# ==========================================
# INTERACTIVE GLOBAL PRESENCE MAP
# ==========================================

st.markdown("---")

st.markdown("""
<div class="section-title">
OUR GLOBAL PRESENCE
</div>

<div class="section-subtitle">
Connecting textile businesses across established and emerging markets.
</div>
""", unsafe_allow_html=True)


# ==========================================
# MARKET DATA
# ==========================================

market_data = [
    # EXISTING INTERNATIONAL MARKETS
    {"country": "Bangladesh", "region": "Asia", "lat": 23.685, "lon": 90.356, "status": "International Presence"},
    {"country": "China", "region": "Asia", "lat": 35.862, "lon": 104.195, "status": "International Presence"},
    {"country": "Indonesia", "region": "Asia", "lat": -0.789, "lon": 113.921, "status": "International Presence"},
    {"country": "Vietnam", "region": "Asia", "lat": 14.058, "lon": 108.277, "status": "International Presence"},
    {"country": "Thailand", "region": "Asia", "lat": 15.870, "lon": 100.993, "status": "International Presence"},
    {"country": "South Korea", "region": "Asia", "lat": 35.907, "lon": 127.766, "status": "International Presence"},
    {"country": "Malaysia", "region": "Asia", "lat": 4.211, "lon": 101.976, "status": "International Presence"},

    {"country": "Portugal", "region": "Europe", "lat": 39.399, "lon": -8.224, "status": "International Presence"},
    {"country": "Turkey", "region": "Europe & West Asia", "lat": 38.964, "lon": 35.243, "status": "International Presence"},

    {"country": "Colombia", "region": "South America", "lat": 4.571, "lon": -74.297, "status": "International Presence"},
    {"country": "Peru", "region": "South America", "lat": -9.190, "lon": -75.015, "status": "International Presence"},

    {"country": "Egypt", "region": "Africa", "lat": 26.820, "lon": 30.802, "status": "International Presence"},

    # DOMESTIC MARKET
    {"country": "India", "region": "Domestic Market", "lat": 20.594, "lon": 78.963, "status": "Domestic Market"},

    # EXPANSION OPPORTUNITIES
    {"country": "Brazil", "region": "South America", "lat": -14.235, "lon": -51.925, "status": "Expansion Opportunity"},
    {"country": "Chile", "region": "South America", "lat": -35.675, "lon": -71.543, "status": "Expansion Opportunity"},
    {"country": "Argentina", "region": "South America", "lat": -38.416, "lon": -63.616, "status": "Expansion Opportunity"},
    {"country": "Ecuador", "region": "South America", "lat": -1.831, "lon": -78.183, "status": "Expansion Opportunity"}
]


# ==========================================
# GLOBAL PRESENCE INTRODUCTION
# ==========================================

st.markdown("""
<div style="background:linear-gradient(120deg,#102B4E,#1D4567); padding:38px 30px; border-radius:16px; text-align:center; margin-top:25px; margin-bottom:20px;">

<h1 style="color:#C9A44C; font-size:34px; letter-spacing:1px; margin-bottom:15px;">
OUR GLOBAL PRESENCE
</h1>

<h3 style="color:white; font-weight:500; margin-bottom:20px;">
Connecting Textile Businesses Across Borders
</h3>

<p style="color:#E5ECF3; font-size:16px; line-height:1.9; max-width:850px; margin:auto;">
With a growing international business network, S.P. YARNS connects with buyers across multiple countries and regions. Our international reach reflects our commitment to building lasting business relationships and delivering quality yarn, fabrics and garment solutions to diverse textile markets.
</p>

</div>
""", unsafe_allow_html=True)
# ==========================================
# GLOBAL MARKET HIGHLIGHTS
# ==========================================

market_col1, market_col2, market_col3 = st.columns(3, gap="medium")

with market_col1:
    st.markdown("""
<div style="background:#173653; padding:25px 15px; border-radius:12px; text-align:center; min-height:135px;">
<h1 style="color:#C9A44C; margin:0; font-size:38px;">12</h1>
<p style="color:white; margin-top:10px;">International Markets</p>
</div>
""", unsafe_allow_html=True)

with market_col2:
    st.markdown("""
<div style="background:#173653; padding:25px 15px; border-radius:12px; text-align:center; min-height:135px;">
<h1 style="color:#C9A44C; margin:0; font-size:38px;">04</h1>
<p style="color:white; margin-top:10px;">Expansion Opportunities</p>
</div>
""", unsafe_allow_html=True)

with market_col3:
    st.markdown("""
<div style="background:#173653; padding:25px 15px; border-radius:12px; text-align:center; min-height:135px;">
<h1 style="color:#C9A44C; margin:0; font-size:38px;">INDIA</h1>
<p style="color:white; margin-top:10px;">Domestic Market</p>
</div>
""", unsafe_allow_html=True)

st.write("")
# ==========================================
# CREATE WORLD MAP
# ==========================================

fig = go.Figure()

marker_groups = [
    {
        "status": "International Presence",
        "color": "#C9A44C",
        "symbol": "circle",
        "size": 13
    },
    {
        "status": "Domestic Market",
        "color": "#173653",
        "symbol": "diamond",
        "size": 17
    },
    {
        "status": "Expansion Opportunity",
        "color": "#E7D69C",
        "symbol": "star",
        "size": 15
    }
]

for group in marker_groups:

    group_data = [
        item for item in market_data
        if item["status"] == group["status"]
    ]

    fig.add_trace(go.Scattergeo(
        lon=[item["lon"] for item in group_data],
        lat=[item["lat"] for item in group_data],
        text=[item["country"] for item in group_data],
        customdata=[
            [item["region"], item["status"]]
            for item in group_data
        ],
        mode="markers",
        name=group["status"],
        marker=dict(
            size=group["size"],
            color=group["color"],
            symbol=group["symbol"],
            line=dict(
                width=1,
                color="white"
            )
        ),
        hovertemplate=(
            "<b>%{text}</b><br>"
            "Region: %{customdata[0]}<br>"
            "Market: %{customdata[1]}"
            "<extra></extra>"
        )
    ))


# ==========================================
# PREMIUM WORLD MAP DESIGN
# ==========================================

fig.update_geos(
    projection_type="natural earth",

    # Ocean
    showocean=True,
    oceancolor="#173653",

    # Countries
    showland=True,
    landcolor="#F4F1E8",

    # Country borders
    showcountries=True,
    countrycolor="#C9A44C",
    countrywidth=0.8,

    # Coastlines
    showcoastlines=True,
    coastlinecolor="#C9A44C",
    coastlinewidth=0.7,

    # Background
    bgcolor="#173653",

    showframe=False
)

fig.update_layout(
    height=620,

    paper_bgcolor="#FFFFFF",
    plot_bgcolor="#173653",

    font=dict(
        family="Arial",
        color="#FFFFFF",
        size=13
    ),

    legend=dict(
        orientation="h",
        yanchor="bottom",
        y=0.02,
        xanchor="center",
        x=0.5,
        bgcolor="#173653",
        bordercolor="#C9A44C",
        borderwidth=1,
        font=dict(color="white", size=12)
    ),

    margin=dict(
        l=10,
        r=10,
        t=20,
        b=35
    )
)


# ==========================================
# DISPLAY MAP
# ==========================================

map_event = st.plotly_chart(
    fig,
    use_container_width=True,
    key="spyarns_global_map",
    on_select="rerun",
    selection_mode="points"
)


# ==========================================
# SELECTED COUNTRY DETAILS
# ==========================================

selected_points = map_event.selection.points

if selected_points:

    point_index = selected_points[0]["point_index"]
    trace_index = selected_points[0]["curve_number"]

    selected_trace = fig.data[trace_index]

    country_name = selected_trace.text[point_index]
    region_name = selected_trace.customdata[point_index][0]
    market_status = selected_trace.customdata[point_index][1]

    st.markdown(f"""
    <div style="
        background:#F5F7FA;
        border-left:5px solid #C9A44C;
        padding:20px;
        border-radius:10px;
        margin-top:15px;
    ">
        <h3 style="color:#173653;">
            {country_name}
        </h3>
        <p><b>Region:</b> {region_name}</p>
        <p><b>Market Category:</b> {market_status}</p>
    </div>
    """, unsafe_allow_html=True)


# ==========================================
# MARKET SUMMARY
# ==========================================

st.markdown("<br>", unsafe_allow_html=True)

summary_col1, summary_col2, summary_col3 = st.columns(3)

with summary_col1:
    st.metric("International Markets", "12")

with summary_col2:
    st.metric("Domestic Market", "India")

with summary_col3:
    st.metric("Expansion Opportunities", "4")


st.markdown("---")
# ==========================================
# QUALITY COMMITMENT
# ==========================================

st.markdown('<div id="quality"></div>', unsafe_allow_html=True)

st.markdown("""
<div class="section-title">
OUR COMMITMENT TO QUALITY
</div>

<div class="section-subtitle">
Delivering dependable textile solutions through quality, consistency and lasting relationships.
</div>
""", unsafe_allow_html=True)

quality_col1, quality_col2, quality_col3, quality_col4 = st.columns(4, gap="medium")

with quality_col1:
    st.markdown("""
    <div class="feature-card">
        <h3>🧶 PRODUCT QUALITY</h3>
        <p>Offering a focused range of cotton yarn and fabric solutions aligned with buyer requirements.</p>
    </div>
    """, unsafe_allow_html=True)

with quality_col2:
    st.markdown("""
    <div class="feature-card">
        <h3>✓ QUALITY CONSISTENCY</h3>
        <p>Giving attention to product specifications and consistency across textile requirements.</p>
    </div>
    """, unsafe_allow_html=True)

with quality_col3:
    st.markdown("""
    <div class="feature-card">
        <h3>🤝 CUSTOMER CARE</h3>
        <p>Building long-term business relationships through clear communication and dependable service.</p>
    </div>
    """, unsafe_allow_html=True)

with quality_col4:
    st.markdown("""
    <div class="feature-card">
        <h3>🌍 GLOBAL CONNECTIVITY</h3>
        <p>Connecting domestic and international buyers with yarn and fabric sourcing solutions.</p>
    </div>
    """, unsafe_allow_html=True)

st.markdown("---")

# ==========================================
# LEADERSHIP & VISION
# ==========================================

st.markdown('<div id="leadership"></div>', unsafe_allow_html=True)

st.markdown("""
<div class="section-title">
LEADERSHIP & VISION
</div>

<div class="section-subtitle">
Leadership built on experience, commitment and relationships.
</div>
""", unsafe_allow_html=True)

director_image = BASE_DIR / "assets" / "speaking.webp"

if director_image.exists():

    director_col1, director_col2 = st.columns([1, 1.5], gap="medium")

    with director_col1:
        director_photo = Image.open(director_image).convert("RGB")

        director_photo = ImageOps.fit(
            director_photo,
            (700, 1000),
            method=Image.Resampling.LANCZOS
        )

        st.image(director_photo, width=420)

 

    with director_col2:
        st.markdown("""
<div style="
    background:#FFFFFF;
    padding:35px;
    border-radius:14px;
    border-left:5px solid #C9A44C;
    box-shadow:0 4px 18px rgba(16,43,78,0.08);
    height:600px;
    min-height:600px;
    max-height:600px;
    box-sizing:border-box;
    width:100%;
    display:flex;
    flex-direction:column;
    justify-content:center;
">

<p style="color:#C9A44C; font-size:13px; font-weight:700; letter-spacing:2px; margin-bottom:8px;">
LEADERSHIP PROFILE
</p>

<h2 style="color:#102B4E; font-size:30px; margin:0 0 8px 0;">
MR. SHARAD KHEMKA
</h2>

<h4 style="color:#C9A44C; font-size:16px; margin:0 0 20px 0; letter-spacing:1px;">
DIRECTOR | S.P. YARNS
</h4>

<hr style="border:0; border-top:1px solid #E5E5E5; margin:5px 0 20px 0;">

<p style="color:#555555; font-size:16px; line-height:1.9;">
Representing the leadership of S.P. YARNS, building on the legacy of S.P. GROUP since 1991.
</p>

<p style="color:#555555; font-size:16px; line-height:1.9;">
Focused on strengthening business relationships and connecting domestic and international buyers with yarn and fabric solutions.
</p>

<p style="color:#102B4E; font-size:15px; font-weight:600; margin-top:12px;">
QUALITY THREADS. GLOBAL CONNECTIONS.
</p>

</div>
""", unsafe_allow_html=True)

else:
    st.warning("Director photograph not found in the assets folder.")

st.markdown("---")
# ==========================================
# PRODUCT ENQUIRY FORM
# ==========================================
# ==========================================
# PRODUCT ENQUIRY FORM
# ==========================================

st.markdown('<div id="enquiry"></div>', unsafe_allow_html=True)

with st.form("product_enquiry_form"):

    st.markdown("""
    <div class="section-title">
    LET'S DISCUSS YOUR REQUIREMENTS
    </div>

    <div class="section-subtitle">
    Tell us what you're looking for. Share your requirements
    and our team will get in touch with you.
    </div>
    """, unsafe_allow_html=True)

    # ======================================
    # 1. PRODUCT CATEGORY
    # ======================================

    st.markdown("### SELECT PRODUCT CATEGORY")

    product_category = st.radio(
        "Choose your product category",
        ["🧶 YARN", "🧵 FABRICS", "👕 GARMENTS"],
        horizontal=True,
        label_visibility="collapsed"
    )

    st.markdown("---")

    # ======================================
    # 2. CUSTOMISE YOUR REQUIREMENTS
    # ======================================

    st.markdown("### CUSTOMISE YOUR REQUIREMENTS")

    enquiry_message = st.text_area(
        "Tell us what you are looking for",
        placeholder=(
            "Please describe your requirements, product specifications, "
            "composition, yarn count, GSM, quantity, colour, delivery "
            "expectations or any other details..."
        ),
        height=150
    )

    st.markdown("---")

    # ======================================
    # 3. BUYER INFORMATION
    # ======================================

    st.markdown("### YOUR CONTACT INFORMATION")

    col1, col2 = st.columns(2)

    with col1:

        customer_name = st.text_input(
            "Full Name *",
            placeholder="Enter your full name"
        )

        company_name = st.text_input(
            "Company Name",
            placeholder="Enter your company name"
        )

        customer_email = st.text_input(
            "Email Address *",
            placeholder="Enter your email address"
        )

    with col2:

        customer_phone = st.text_input(
            "WhatsApp / Phone Number *",
            placeholder="Enter your contact number"
        )

        customer_country = st.text_input(
            "Country *",
            placeholder="Enter your country"
        )

    st.markdown("<br>", unsafe_allow_html=True)



    # ======================================
    # 4. SUBMIT ENQUIRY
    # ======================================

    submitted = st.form_submit_button(
        "✉️  SUBMIT YOUR ENQUIRY",
        width="stretch",
        type="primary"
    )

    if submitted:

        if (
            not customer_name.strip()
            or not customer_phone.strip()
            or not customer_email.strip()
            or not customer_country.strip()
        ):

            st.warning(
                "Please complete all mandatory fields marked with *."
            )

        elif not enquiry_message.strip():

            st.warning(
                "Please describe your product requirements."
            )

        else:

            whatsapp_message = f"""
Hello S.P. YARNS,

I would like to submit a product enquiry.

PRODUCT CATEGORY:
{product_category}

CUSTOMISE YOUR REQUIREMENTS:
{enquiry_message}

BUYER INFORMATION:

Name: {customer_name}
Company: {company_name}
Email: {customer_email}
Phone: {customer_phone}
Country: {customer_country}

Please review my requirements and share the relevant details.

Thank you.
"""

            whatsapp_url = (
                "https://wa.me/919903569627?text="
                + quote(whatsapp_message)
            )

            st.markdown(
                f'''
                <a href="{whatsapp_url}" target="_blank"
                style="
                display:inline-block;
                background:#25D366;
                color:white;
                padding:14px 28px;
                border-radius:8px;
                text-decoration:none;
                font-weight:700;
                margin-top:10px;
                ">
                💬 CONTINUE TO WHATSAPP
                </a>
                ''',
                unsafe_allow_html=True
            )

st.markdown("---")
# ==========================================
# CONTACT US SECTION
# ==========================================

st.markdown('<div id="contact"></div>', unsafe_allow_html=True)

st.markdown("""
<div class="section-title">LET'S CONNECT</div>
<div class="section-subtitle">
Have a business enquiry? Let's build a lasting textile connection.
</div>

<div class="contact-container">

<div class="contact-card" style="min-height:340px; border-top:4px solid #C9A44C; display:flex; flex-direction:column; justify-content:center;">
<h3 style="color:#102B4E;">🏢 COMPANY</h3>
<h2 style="color:#102B4E; font-size:25px;">S.P. YARNS</h2>
<p>A part of S.P. GROUP</p>
<p>Established legacy since 1991</p>
<p style="color:#C9A44C; font-weight:600;">Quality Threads. Global Connections.</p>
</div>

<div class="contact-card" style="min-height:340px; border-top:4px solid #C9A44C; display:flex; flex-direction:column; justify-content:center;">
<h3 style="color:#102B4E;">📧 EMAIL ENQUIRIES</h3>

<p style="margin-top:18px;">
<a href="mailto:spycott@gmail.com" style="font-size:17px; font-weight:600; color:#102B4E; text-decoration:none;">
spycott@gmail.com
</a>
</p>

<p>
<a href="mailto:info@spyarns.in" style="font-size:17px; font-weight:600; color:#102B4E; text-decoration:none;">
info@spyarns.in
</a>
</p>

<p>We welcome your product enquiries.</p>
</div>

<div class="contact-card" style="min-height:340px; border-top:4px solid #C9A44C; display:flex; flex-direction:column; justify-content:center;">
<h3 style="color:#102B4E;">📱 WHATSAPP BUSINESS</h3>

<h2 style="color:#102B4E; font-size:24px; margin-top:18px;">
+91 99035 69627
</h2>

<p>Connect with us for product enquiries.</p>

<a href="https://wa.me/919903569627"
target="_blank"
style="display:inline-block; background:#25D366; color:white; padding:12px 25px; border-radius:30px; text-decoration:none; font-weight:600; margin-top:15px;">
CHAT WITH US →
</a>

</div>

</div>
""", unsafe_allow_html=True)

st.markdown("---")
# ==========================================
# FLOATING WHATSAPP BUTTON
# ==========================================

st.markdown("""
<a href="https://wa.me/919903569627?text=Hello%20S.P.%20YARNS%2C%20I%20would%20like%20to%20know%20more%20about%20your%20products."
   class="floating-whatsapp"
   target="_blank">
   💬 WhatsApp Us
</a>

<style>
.floating-whatsapp {
    position: fixed;
    bottom: 25px;
    right: 25px;
    background-color: #25D366;
    color: white !important;
    padding: 14px 22px;
    border-radius: 50px;
    font-size: 16px;
    font-weight: bold;
    text-decoration: none !important;
    box-shadow: 0 4px 12px rgba(0,0,0,0.25);
    z-index: 999999;
    transition: 0.3s ease;
}

.floating-whatsapp:hover {
    background-color: #128C7E;
    transform: scale(1.05);
}

@media only screen and (max-width: 768px) {
    .floating-whatsapp {
        bottom: 15px;
        right: 12px;
        padding: 12px 17px;
        font-size: 14px;
    }
}
</style>
""", unsafe_allow_html=True)
# ==========================================
# PROFESSIONAL FOOTER
# ==========================================

st.markdown("""
<div class="footer" style="background:#102B4E; padding:55px 35px 25px; border-radius:14px; color:white; margin-top:35px;">

<div class="footer-grid">

<div>
<h2 style="color:white; font-size:32px;">S.P. <span style="color:#C9A44C;">YARNS</span></h2>
<p style="color:#C9A44C; font-weight:600;">QUALITY THREADS. GLOBAL CONNECTIONS.</p>
<p style="color:#D5DCE5; line-height:1.8;">A part of S.P. GROUP, building on a legacy established in 1991. Connecting domestic and international buyers with yarn and fabric solutions.</p>
</div>

<div>
<h3 style="color:#C9A44C;">QUICK LINKS</h3>
<p><a href="#home">Home</a></p>
<p><a href="#about">About Us</a></p>
<p><a href="#products">Products</a></p>
<p><a href="#quality">Quality Commitment</a></p>
<p><a href="#leadership">Leadership</a></p>
<p><a href="#contact">Contact Us</a></p>
</div>

<div>
<h3 style="color:#C9A44C;">CONTACT INFORMATION</h3>
<p style="color:#D5DCE5;">📧 Email Enquiries</p>
<p><a href="mailto:spycott@gmail.com">spycott@gmail.com</a></p>
<p><a href="mailto:info@spyarns.in">info@spyarns.in</a></p>
<p style="color:#D5DCE5;">📱 WhatsApp Business</p>
<p><a href="https://wa.me/919903569627" target="_blank">+91 99035 69627</a></p>
</div>

</div>

<hr style="border:0; height:1px; background:#C9A44C; margin:40px 0 20px;">

<div style="text-align:center;">
<p style="color:#C9A44C; font-weight:600; letter-spacing:1px;">QUALITY THREADS. GLOBAL CONNECTIONS.</p>
<p style="color:#D5DCE5; font-size:13px;">A part of S.P. GROUP | Since 1991</p>
<p style="color:#AEBBCB; font-size:12px;">© 2026 S.P. YARNS. All Rights Reserved.</p>
</div>

</div>
""", unsafe_allow_html=True)
