import requests
import streamlit as st

API_URL = "https://api-inference.huggingface.co/models/Salesforce/blip-image-captioning-base"

HEADERS = {
    "Authorization": f"Bearer {st.secrets['HF_API_KEY']}",
    "Content-Type": "application/octet-stream"
}

def detect_plant_image(image_bytes):
    response = requests.post(
        API_URL,
        headers=HEADERS,
        data=image_bytes,
        params={"wait_for_model": "true"},
        timeout=90
    )

    if response.status_code != 200:
        return "Unable to read image. Please try again."

    try:
        result = response.json()
    except Exception:
        return "Invalid response from vision model."

    if isinstance(result, list) and "generated_text" in result[0]:
        return result[0]["generated_text"]

    return "Could not understand the plant image."
