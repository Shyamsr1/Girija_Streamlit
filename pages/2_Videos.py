
import streamlit as st

st.title("Videos")

st.markdown("Girija Ma'am's videos :")

videos = [
"https://www.youtube.com/watch?v=DSOBzN4tfIw",
"https://www.youtube.com/watch?v=EhmfmRJRN0c",
"https://www.youtube.com/watch?v=GvHz5BWP2Y8",
"https://www.youtube.com/watch?v=LimWZURVHug",
"https://www.youtube.com/watch?v=YRWRrYaBh-k",
"https://www.youtube.com/watch?v=5nLOnH0ZzVw",
"https://www.youtube.com/watch?v=nKOyi2avhVk",
"https://www.youtube.com/shorts/4KhKKPb5D7w",
"https://www.youtube.com/watch?v=a2MyRDtAcGk",
"https://www.youtube.com/watch?v=TPkZhVFTpVU",
"https://www.youtube.com/watch?v=3QEEMviSfgw",
"https://www.youtube.com/watch?v=CNZOAn4ksWw",
"https://www.youtube.com/watch?v=tVVAoeGAEC8",
"https://www.youtube.com/watch?v=050nJxYTcXw",
"https://www.youtube.com/shorts/8kiIYdwNboE",
"https://www.youtube.com/watch?v=zI04WuxRZCE",
"https://www.youtube.com/watch?v=cVPbolVwb9Y",
"https://www.youtube.com/watch?v=AVQSyVJOfh8",
"https://www.youtube.com/watch?v=aVkosFcATyk",
"https://www.youtube.com/watch?v=v61kovOBoCk",
"https://www.youtube.com/watch?v=goFiTdr09qI",
"https://www.youtube.com/watch?v=vshXjjAlJE8",
"https://www.youtube.com/watch?v=ydPrS3Z_erU",
"https://www.youtube.com/watch?v=4VpVaw68I4s",
"https://www.youtube.com/watch?v=n6_GZhRodHw",
"https://www.youtube.com/watch?v=8PCnKdXJFaE"
]

# Display videos in a grid layout
for i in range(0, len(videos), 3):
    cols = st.columns(3)
    for j in range(3):
        if i + j < len(videos):
            with cols[j]:
                st.video(videos[i + j])