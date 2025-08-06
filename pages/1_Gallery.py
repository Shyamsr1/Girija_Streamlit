
import streamlit as st
import os

st.title("Gallery")
gallery_path = "assets/gallery"

images = [f for f in os.listdir(gallery_path) if f.lower().endswith(('.png', '.jpg', '.jpeg'))]

cols = st.columns(3)
for idx, image in enumerate(images):
    with cols[idx % 3]:
        st.image(f"{gallery_path}/{image}", use_container_width=True)
