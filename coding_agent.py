from dotenv import load_dotenv
load_dotenv()

from agno.agent import Agent
from agno.models.groq import Groq
from agno.team import Team


# -------------------------
# Coding Agent
# -------------------------
coding_agent = Agent(
    name="Coding Agent",
    role="Expert programming assistant",
    instructions=[
        "Answer programming and coding questions.",
        "Support Python, Java, C, C++, JavaScript and general programming.",
        "When asked for code, provide complete runnable code.",
        "Explain the code briefly.",
        "Keep answers concise.",
    ],
)


# -------------------------
# Health Agent
# -------------------------
health_agent = Agent(
    name="Health Agent",
    role="General health information assistant",
    instructions=[
        "Answer general health and wellness questions.",
        "Give general educational information, not diagnosis.",
        "For serious symptoms or emergencies, recommend consulting a qualified healthcare professional.",
        "Keep answers clear and concise.",
    ],
)


# -------------------------
# Education Agent
# -------------------------
education_agent = Agent(
    name="Education Agent",
    role="Expert education and learning assistant",
    instructions=[
        "Answer education and study-related questions.",
        "Explain difficult concepts in simple language.",
        "Help with mathematics, science, programming and general subjects.",
        "Use examples when useful.",
        "Keep answers easy to understand.",
    ],
)


# -------------------------
# Team Leader
# -------------------------
team = Team(
    name="General Knowledge Team",

    members=[
        coding_agent,
        health_agent,
        education_agent,
    ],

    model=Groq(
        id="qwen/qwen3.6-27b",
        max_tokens=500,
    ),

    markdown=True,

    show_members_responses=True,

    instructions=[
        "Understand the user's question.",
        "Delegate the question to the most appropriate member.",
        "Use Coding Agent for programming questions.",
        "Use Health Agent for general health and wellness questions.",
        "Use Education Agent for education and learning questions.",
        "Keep responses concise and useful.",
    ],
)


# -------------------------
# Test
# -------------------------

team.print_response(
    "give the polymorphism code "
)