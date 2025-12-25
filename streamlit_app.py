import streamlit as st
from PIL import Image
from vision_hf import detect_plant_image
from backend import analyze_disease

st.set_page_config(
    page_title="🌾 AI Plant Disease Detection",
    page_icon="🌱",
    layout="wide"
)

st.title("🌾 AI Plant Disease Detection (FREE)")
st.write("Upload a plant leaf image to detect disease and treatment")

uploaded = st.file_uploader(
    "📸 Upload plant leaf image",
    type=["jpg", "jpeg", "png"]
)

if uploaded:
    image = Image.open(uploaded)
    st.image(image, use_container_width=True)

    if st.button("🔍 Detect Disease"):
        with st.spinner("Analyzing image..."):
            img_bytes = uploaded.getvalue()
            description = detect_plant_image(img_bytes)

        st.info(f"🖼️ Image Description:\n\n{description}")

        with st.spinner("Identifying disease & treatment..."):
            result = analyze_disease(description)

        st.success("🦠 Disease Analysis Result")
        st.markdown(result)
