import streamlit as st
from youtube_analyzer import build_youtube_agent

st.set_page_config(
    page_title="YouTube Video Analyzer",
    page_icon="🤖",
    layout="centered",
    initial_sidebar_state="expanded",
)

st.title("🤖 AI Video Analyzer")

@st.cache_resource
def get_agent():
    return build_youtube_agent()

agent = get_agent()

video = st.text_input("Enter the YouTube video link")

if st.button("Analyze") and video:

    with st.spinner("Analyzing..."):

        response = agent.run(
            f"Analyze this YouTube video: {video}"
        )

    st.success("Analysis complete!")

    st.markdown(response.content)