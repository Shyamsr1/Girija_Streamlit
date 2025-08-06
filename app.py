
import streamlit as st
from PIL import Image
import os

# Setting the page configuration title icon
st.set_page_config(page_title="Girija Website",
                   page_icon="assets/favicon.png", 
                   layout="wide",
                   initial_sidebar_state="expanded")


# HIDE DEPLOY BUTTON AND FOOTER
st.markdown("""
    <style>
        [data-testid="stDeployButton"] { display: none; }
        footer {visibility: hidden;}
    </style>
""", unsafe_allow_html=True)



# Site contents
st.image("assets/banner.png", use_container_width=True)
st.title("Welcome to Smt. Girija's Website")

# Home page content regarding achievements and highlights
st.markdown("""
---
#### 🪔 Highlights & Achievements
---

- Began performing **Harikatha** from age 7. 
- Awarded **"Kalarathnam"** by Pudukotai Sri Santhanandha Swamigal.
- **"A" Grade artist** in All India Radio & Doordarshan.
- Acted and sung in the Tamil film **"Arangetram"** by K. Balachander.
- Winner of multiple awards and honored by many VIPs like - **C.N. Annadurai**, **Sri Kamaraj**, **Indira Gandhi**, and **Late President Neelam Sanjeeva Reddy**.
- Awarded **Kalaimamani** in 2000.
- A Senior Vocal support for top Bharatanatyam dancers including **Vaijayanthi Mala Bali**, **Actor Shobana**, **Kavita Ramu IAS** and many more..
- Initially Taught Music, Veda and Sanskrit at **Padma Seshadri School** and later joined the TN Govt. Music College, Chennai.
- Trained many students (school and college) to participate in many events for **TV, AIR, Chennai Sangamam**, and other prestigious competitions.
- “Harikatha Shikhamani” award in 2007 by His Holiness Pujya Shri Kanchi Jayendra Saraswathi Swamigal.
- “Madhura Gaana Manonmani” Award was given Senkundra Mahajana Kalvi Sangam on 03.10.2009.
- Received “Madura Murali Puraskar” Award from Padmabushan Dr. M. Balamuralikrishna on the occasion of his 82nd Birth anniversary celebration held during the month of July 2012.
- Received “Sudharani Ragupathi Endowment” award from Naradha Gaana Sabha trust for Bharatanatyam vocal held during the month of August 2012.
- Award announced as “Ganakala Sironmani” by “Mannargudi Sambasivayar Trust” for Hairkatha performance, held during the month of December on 9th 2012.
- “Dharmaathma” award from Vaithyasubramani Iyer trust, Mandavali, Chennai in the year 2013 for Harikatha kalakshepam.

---
""")

# IMAGES SECTION
st.markdown("### 📸 Glimpses of Smt. Girija's Musical Journey")
st.markdown("""
---
""")
image_folder = "assets/main"
images = [img for img in os.listdir(image_folder) if img.lower().endswith(('jpg', 'jpeg', 'png'))]

cols = st.columns(3)
for idx, img_file in enumerate(images):
    with cols[idx % 3]:
        st.image(f"{image_folder}/{img_file}", use_container_width=True)



# Continuation regarding achievements and highlights
st.markdown("""
---            
#### 🪔 Achievements & Honors Continuation..
---

- “Dharmaathma” award from Vaithyasubramani Iyer trust, Mandavali, Chennai in the year 2013 for Harikatha kalakshepam.
- "Dharma Kesari Solar K.S. Subramanya Iyer Trust awarded “Samskritha Rathna” on 23.November.2013.
- “Best Teacher Award” from Inner Wheel Club of Madras South in the year 2014.
- “Vidhwan Madurai Krishna Iyengar Award” from Krishna Gana Sabha for vocal in the field of Bharathanatyam in the year 2014.
- “Smt. K.J. Sarasa Memorial Award” for vocal support for bharathnatyam in the year 2015 (Feb).
- “Sathya Sangeetha Sundaram” Award was awarded to her by Bharathaanjali Trust on 15.11.2015.
- “Harikatha Choodamani" given by Poojyasri Jayendra Saraswathi Swamigal and Vijayendra Saraswathi Swamigal at Krishna Gana Sabha on 09.09.2017.
- "Sri krishna sweets has recognized her contribution in Music with “NALLOR VIRUDU” award in OCT 2018.
- “GEETHA KALA NIPUNA” award in the year 2019 by “Kala pradarshini”.
- “THIRUMURAI VITHTHAGAR” award given by “Veda Aagama Deiva Thamizh Isai Mandram” and “SPSKC Trust” in the year 2019 March.
- “Gaandharva Nipuna” award by “ABHAY” from Hon. Governor of Tamil Nadu Shri. Rosaiyah Reddy in the year 2019 APRIL.
- “Harikatha Vithagar” award given by “Thyaga Brahma Gana Sabha” and  “SPSKC charitable Trust” in MAR 2023.
- “Sakala Devatha Anugraha Gaana Praveena” award by “Siva Anugraha Trust” by Hon. Ex. Governor of West Bengal Shri. Gopal Krishna Gandhi in the year JUNE 2023.
- “Women Leadership Award” for Harikatha by “Mayuri Academy” in the MAR 2023.
- Jai Hind Bharath academy has conferred upon her the prestigious “MS Subbulakshmi” award in SEP 2024.
- The same “Jai Hind Bharath Academy” has conferred upon her the prestigious “Chiranda Pudumai Penmani - Mahakavi Bharatiyar” award in Year DEC 2024.
- Was conferred with the honorary “SANGITA VACHASPATI” award given by “SASTRA SATSANGH” on Feb 2025 for her excellence in Harikatha.

---
""")

# Closing note 
st.markdown("""
            #### 🪔 Explore More...
            
A personal showcase of artistic and cultural accomplishments. Use the sidebar to navigate through:
- 📸 Gallery
- 🎥 Videos
- 📬 Contact

""")
