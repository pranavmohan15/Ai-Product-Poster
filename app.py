import streamlit as st
import openai
import os
import base64
from dotenv import load_dotenv


# -------------------------
# Load API Key
# -------------------------

load_dotenv()
openai.api_key = os.getenv("OPENAI_API_KEY")

# -------------------------
# Page Setup
# -------------------------

st.set_page_config(
    page_title="AI Product Poster Studio",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# -------------------------
# CSS Styling
# -------------------------

st.markdown("""
<style>

html, body, [class*="css"] {
    background: radial-gradient(circle at top,#1e293b,#020617);
    color: white;
}

/* Glass Card */

.glass-card {
    backdrop-filter: blur(18px);
    background: rgba(255,255,255,0.05);
    border-radius: 16px;
    padding: 28px;
    border: 1px solid rgba(255,255,255,0.1);
    margin-bottom: 25px;
}

/* Buttons */

.stButton>button {
    background: linear-gradient(135deg,#6366f1,#8b5cf6);
    color: white;
    border-radius: 10px;
    border: none;
    padding: 10px 22px;
    font-weight: 600;
    transition: all 0.25s ease;
}

.stButton>button:hover {
    transform: scale(1.05);
    box-shadow: 0px 8px 20px rgba(99,102,241,0.45);
}

/* Input fields */

input, textarea {
    color: #ffffff !important;
    background: rgba(30,41,59,0.9) !important;
}

/* Streamlit input */

div[data-baseweb="input"] input {
    color: #ffffff !important;
}

/* Textarea */

textarea {
    color: #ffffff !important;
}

/* Selectbox */

div[data-baseweb="select"] span {
    color: #ffffff !important;
}

/* Placeholder */

::placeholder {
    color: #9ca3af !important;
    opacity: 1 !important;
}

</style>
""", unsafe_allow_html=True)

# -------------------------
# Header
# -------------------------

st.markdown(
"<h1 style='text-align:center;'>AI Product Poster Studio</h1>",
unsafe_allow_html=True
)

st.markdown(
"<p style='text-align:center;'>Generate marketing posters using AI</p>",
unsafe_allow_html=True
)

# -------------------------
# Product Input
# -------------------------

st.markdown("<div class='glass-card'>", unsafe_allow_html=True)

product_name = st.text_input(
    "Product Name",
    placeholder="Example: Organic Coffee"
)

product_desc = st.text_area(
    "Product Description",
    placeholder="Example: premium organic coffee for busy professionals"
)

poster_style = st.selectbox(
    "Poster Style",
    [
        "Minimal modern advertising",
        "Luxury premium branding",
        "Startup tech product",
        "Vintage retro poster",
        "Futuristic cyberpunk style"
    ]
)

if st.button("Generate Branding Ideas") and product_name:

    with st.spinner("Generating ideas..."):

        prompt = f"""
You are a marketing expert.

Generate:
1 short tagline
3 brand colors
for this product.

Product:
{product_name}

Description:
{product_desc}

Return format:

Tagline:
Color Palette:
"""

        response = openai.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role":"system","content":"You are a branding expert"},
                {"role":"user","content":prompt}
            ]
        )

        st.session_state.branding = response.choices[0].message.content

st.markdown("</div>", unsafe_allow_html=True)

# -------------------------
# Branding Result here
# -------------------------

if "branding" in st.session_state:

    st.markdown("<div class='glass-card'>", unsafe_allow_html=True)

    st.subheader("Branding Suggestions")

    st.success(st.session_state.branding)

    st.markdown("</div>", unsafe_allow_html=True)

# -------------------------
# Poster Generator
# -------------------------

if product_name:

    st.markdown("<div class='glass-card'>", unsafe_allow_html=True)

    st.subheader("Generate Poster")

    if st.button("Create AI Poster"):

        with st.spinner("Generating poster..."):

            image_prompt = f"""
Clean modern product advertising poster.

Product: {product_name}

Style: {poster_style}

Design rules:
- Everything must be fully visible inside the image, nothing cropped
- Product name at the top with large padding from the top edge
- Product image centered in the middle of the poster
- One short tagline at the very bottom with large padding from bottom edge
- All text must be at least 100px away from any edge
- Wide empty margins on all 4 sides
- Square composition  all elements fit comfortably inside
- Minimal modern advertisement layout
- Professional studio lighting
- Do not place any element touching or near the border
"""

            result = openai.images.generate(
                model="gpt-image-1",
                prompt=image_prompt,
                size="1024x1024"
            )

            img = result.data[0]

            if img.b64_json:

                image_bytes = base64.b64decode(img.b64_json)

                
               

                col1, col2, col3 = st.columns([1, 2, 1])
                with col2:
                    st.image(image_bytes, width=450)

                st.download_button(
                    label="Download Poster",
                    data=image_bytes,
                    file_name="poster.png",
                    mime="image/png"
                )

    st.markdown("</div>", unsafe_allow_html=True)

# -------------------------
# Footer
# -------------------------

st.markdown(
"<p style='text-align:center;opacity:0.6;'>Built with OpenAI and Streamlit</p>",
unsafe_allow_html=True
)