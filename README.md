# Bed-Side Story Maker

Bed-Side Story Maker is an AI-powered children's storybook generator built using the **Google AI Development Kit (ADK)**. 

It orchestrates two specialized agents in an automated pipeline:
1. **Story Writer Agent**: Takes a simple theme as input and writes a 5-page children's story. It outputs highly structured data (Pydantic model) containing the text and visual description for each page.
2. **Illustrator Agent**: Reads the generated story from the shared Agent State and uses **OpenAI DALL-E 3** to automatically generate vibrant, children's-book style illustrations for every page.

## Project Architecture
- **Framework**: [Google ADK](https://github.com/google/ai-development-kit)
- **Dependency Management**: [uv](https://github.com/astral-sh/uv)
- **Language Models**: `gpt-4o` (Text Generation), `dall-e-3` (Image Generation)
- **Orchestration**: `SequentialAgent` passing context via `ToolContext` state.

## Setup Instructions

### 1. Prerequisites
- Python >= 3.13
- [`uv`](https://docs.astral.sh/uv/) installed

### 2. Installation
Clone the repository and install the dependencies using `uv`:

```bash
git clone https://github.com/shortdaddy0711/bed-side-story.git
cd bed-side-story
uv sync
```

### 3. Environment Variables
To run the agents, you must provide your OpenAI API key. Create a `.env` file in the root directory:

```env
OPENAI_API_KEY=your_openai_api_key_here
```

## Running the Application

The project utilizes `adk web` to expose a local web UI for interacting with the agent pipeline.

```bash
uv run adk web ./bed_side_story
```

1. Open the provided `localhost` URL in your browser (usually `http://127.0.0.1:8000`).
2. Type a prompt like: *"Write a story about Benny the little white bunny exploring a magic mushroom forest."*
3. Watch as the Story Writer structures the pages, and the Illustrator Agent dynamically saves the generated images to the **Artifacts** tab!
