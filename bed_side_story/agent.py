import os
from dotenv import load_dotenv

# Load environment variables from .env file before initializing any agents
load_dotenv()

from google.adk.agents import SequentialAgent
from bed_side_story.story_writer.agent import story_writer_agent
from bed_side_story.illustrator.agent import illustrator_agent

root_agent = SequentialAgent(
    name="StoryBookMaker",
    sub_agents=[
        story_writer_agent,
        illustrator_agent,
    ],
)
