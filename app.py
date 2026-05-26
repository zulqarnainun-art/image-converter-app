import streamlit as st
from PIL import Image

st.set_page_config(page_title="AI Image Tool", layout="wide")

st.title("Colour Image to Black & White / Gray Converter")
st.write("Created by Zulqarnain")

uploaded_file = st.file_uploader(
    "Upload your image",
    type=["jpg", "jpeg", "png"]
)

if uploaded_file is not None:
    img = Image.open(uploaded_file)

    gray = img.convert("L")

    col1, col2 = st.columns(2)

    with col1:
        st.image(img, caption="Original Image", use_container_width=True)

    with col2:
        st.image(gray, caption="Gray Image", use_container_width=True)

    gray.save("gray_image.jpg")

    with open("gray_image.jpg", "rb") as file:
        st.download_button(
            label="Download Gray Image",
            data=file,
            file_name="gray_image.jpg",
            mime="image/jpg"
        )

