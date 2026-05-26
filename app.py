import streamlit as st
from PIL import Image

st.title("Colour Image to Black & White / Gray Converter")

uploaded_file = st.file_uploader(
    "Upload your image",
    type=["jpg", "jpeg", "png"]
)

if uploaded_file is not None:
    img = Image.open(uploaded_file)

    st.image(img, caption="Original Image", use_container_width=True)

    gray = img.convert("L")

    st.image(gray, caption="Gray Image", use_container_width=True)

    gray.save("gray_image.jpg")

    with open("gray_image.jpg", "rb") as file:
        st.download_button(
            label="Download Gray Image",
            data=file,
            file_name="gray_image.jpg",
            mime="image/jpg"
        )
