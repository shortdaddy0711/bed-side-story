"""Story Writer Agent for Bed-Side Story Maker"""

from google.adk.agents import Agent
from google.adk.models.lite_llm import LiteLlm
from pydantic import BaseModel, Field
from typing import List

MODEL = LiteLlm(model="openai/gpt-4o")

class Page(BaseModel):
    page_number: int = Field(description="The sequence number of the page (1 to 5).")
    text: str = Field(description="The text content for the children's story page.")
    visual_description: str = Field(description="A highly visual description of the scene to generate an illustration.")

class StoryData(BaseModel):
    pages: List[Page] = Field(description="The 5 pages of the story.")

story_writer_agent = Agent(
    name="StoryWriterAgent",
    description="You are a creative children's story writer. You write 5-page stories.",
    instruction="Given a theme, write a charming 5-page children's story. For each page, provide the text for the page and a detailed visual description of the scene to be used for an illustration.",
    model=MODEL,
    output_schema=StoryData,
    output_key="story_data",
)
