from google.adk.agents import Agent
from google.adk.models.lite_llm import LiteLlm
from .tools import generate_illustrations

MODEL = LiteLlm(model="openai/gpt-4o")

illustrator_agent = Agent(
    name="IllustratorAgent",
    description="You read the story from state and generate illustrations for each page.",
    instruction="Call the generate_illustrations tool to create images for all the pages in the story. You don't need to ask for input, just run the tool.",
    model=MODEL,
    tools=[generate_illustrations],
)
