from dotenv import load_dotenv
from agno.agent import Agent
from agno.models.groq import Groq
from agno.tools.youtube import YouTubeTools

load_dotenv()


def build_youtube_agent():
    return Agent(
        name="YouTube Agent",

        model=Groq(
            id="qwen/qwen3.6-27b",
            max_tokens=500,
        ),

        tools=[YouTubeTools()],

        instructions=[
            "You are a YouTube content analyst.",
            "Use the YouTube tools to retrieve the video's available information.",
            "Analyze the retrieved video information, transcript, or captions.",
            "Do not claim that you cannot access the video when YouTube tool data is available.",
            "Give a concise summary of the actual retrieved content.",
            "Include the main topics and key points.",
        ],

        markdown=True,
    )


youtube_agent = build_youtube_agent()

youtube_agent.print_response(
    "Analyze this YouTube video: "
    "https://www.youtube.com/watch?v=zjkBMFhNj_g",
    stream=True,
)