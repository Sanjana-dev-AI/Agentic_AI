from dotenv import load_dotenv

# Load API keys from .env
load_dotenv()

from agno.agent import Agent
from agno.models.groq import Groq

from agno.db.sqlite import SqliteDb
db=SqliteDb(db_file="agno.db")
db.clear_memories()

def build_agent():
    return Agent(
        db=db,
        model=Groq(id="qwen/qwen3.6-27b"),
        markdown=True,
        add_history_to_context=True,
       
        
    )


# Create agent
groq_agent = build_agent()

# Ask the agent a question
groq_agent.print_response(
    "what is captal of india"
)
groq_agent.print_response(
    "what is the best time to visit it"
)