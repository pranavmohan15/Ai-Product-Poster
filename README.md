# AI Product Poster Studio

AI Product Poster Studio is a Streamlit-based web application that generates marketing branding ideas and AI-generated product posters using OpenAI models.

The app allows users to input a product name and description, generate branding suggestions such as taglines and color palettes, and create a professional promotional poster automatically.

---

# Features

- Generate branding ideas using AI
- Create marketing taglines for products
- Suggest color palettes for branding
- Generate AI-powered product posters
- Download generated posters as images
- Clean modern UI built with Streamlit

---

# Tech Stack

Frontend / UI
- Streamlit

AI Models
- OpenAI API
- GPT-4o mini for branding generation
- GPT Image model for poster generation

Backend
- Python

Libraries
- openai
- python-dotenv
- base64

---

# Project Structure

AI-Product-Poster
│
├── app.py
├── .env
├── requirements.txt
└── README.md

---

# Installation

Clone the repository

git clone https://github.com/yourusername/ai-product-poster.git

cd ai-product-poster

Create virtual environment

python -m venv venv

Activate environment

Windows:

venv\Scripts\activate

Linux / Mac:

source venv/bin/activate

Install dependencies

pip install streamlit openai python-dotenv

---

# Environment Variables

Create a `.env` file in the project root.

OPENAI_API_KEY=your_openai_api_key

---

# Running the Application

Start the Streamlit server:

streamlit run app.py

The app will open in your browser at:

http://localhost:8501

---

# How It Works

1. User enters product name and description.
2. The app sends a prompt to the OpenAI model.
3. AI generates branding suggestions including:
   - Tagline
   - Color palette
4. The user can generate an AI marketing poster.
5. The image is created using OpenAI image generation.
6. Poster can be downloaded directly.

---

# Example Use Cases

- Startup product marketing
- AI assisted branding
- Social media poster creation
- Product promotion concepts

---

# Future Improvements

- Add logo generation
- Add multiple poster templates
- Allow custom color palettes
- Add social media export formats
- Deploy on cloud platforms

---

# License

This project is open source and available under the MIT License.
