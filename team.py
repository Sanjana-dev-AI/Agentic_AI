# from dotenv import load_dotenv
# load_dotenv()

# from agno.agent import Agent
# from agno.models.groq import Groq
# from agno.team import Team


# # English Agent
# eng_agent = Agent(
#     name="English Agent",
#     role="You answer questions in English",
# )


# # Chinese Agent
# chi_agent = Agent(
#     name="Chinese Agent",
#     role="You answer questions in Chinese",
# )


# # Hindi Agent
# hindi_agent = Agent(
#     name="Hindi Agent",
#     role="You answer questions in Hindi",
# )


# # Team Leader
# team_leader = Team(
#     name="Translator Team",
#     members=[eng_agent, chi_agent, hindi_agent],
#     model=Groq(id="qwen/qwen3.6-27b"),
#     markdown=True,
#     show_members_responses=True,
#     instructions="all memebes give response",
# )


# # Ask the team
# team_leader.print_response(
#     "What is the capital of India?"
# )


# from dotenv import load_dotenv
# load_dotenv()

# from agno.agent import Agent
# from agno.models.groq import Groq
# from agno.team import Team


# eng_agent = Agent(
#     name="English Agent",
#     role="English language expert",
#     instructions=[
#         "Always answer ONLY in English.",
#         "Keep the answer concise.",
#     ],
# )


# chi_agent = Agent(
#     name="Chinese Agent",
#     role="Chinese language expert",
#     instructions=[
#         "Always answer ONLY in Chinese.",
#         "Keep the answer concise.",
#     ],
# )


# hindi_agent = Agent(
#     name="Hindi Agent",
#     role="Hindi language expert",
#     instructions=[
#         "Always answer ONLY in Hindi.",
#         "Keep the answer concise.",
#     ],
# )


# team_leader = Team(
#     name="Translator Team",

#     members=[
#         eng_agent,
#         chi_agent,
#         hindi_agent,
#     ],

#     model=Groq(
#         id="qwen/qwen3.6-27b",
#         max_tokens=500,
#     ),

#     delegate_to_all_members=True,

#     markdown=True,

#     show_members_responses=True,

#     instructions=[
#         "Send the user's question to ALL members.",
#         "Each member must answer in its assigned language.",
#         "English Agent: English only.",
#         "Chinese Agent: Chinese only.",
#         "Hindi Agent: Hindi only.",
#         "Keep all answers concise.",
#     ],
# )


# team_leader.print_response(
#     "What is the capital of India?"
# )


