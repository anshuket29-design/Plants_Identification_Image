from groq import Groq
import streamlit as st

client = Groq(api_key=st.secrets["GROQ_API_KEY"])

def analyze_disease(image_description):
    prompt = f"""
    The following text describes a plant leaf image:

    "{image_description}"

    Identify:
    - Plant name
    - Disease name (or Healthy)
    - Symptoms
    - Organic treatment
    - Chemical treatment
    - Prevention tips

    Use simple farmer-friendly language.
    """

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.3,
        max_tokens=600
    )

    return response.choices[0].message.content
