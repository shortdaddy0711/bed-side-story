import base64
from google.genai import types
from openai import OpenAI
from google.adk.tools.tool_context import ToolContext

# Client initialized inside the function to avoid import errors
# client = OpenAI()

async def generate_illustrations(tool_context: ToolContext):
    client = OpenAI()
    """Reads the story_data array from the Agent State and generates an image for each page"""
    
    # In ADK, state variables are stored here.
    story_data = tool_context.state.get("story_data")
    if not story_data:
        return {"status": "error", "message": "No story data found in state."}
    
    # If using Pydantic output_schema, the object might be a dict or a BaseModel instance.
    # Handling both cases:
    if hasattr(story_data, "model_dump"):
        story_data = story_data.model_dump()
        
    pages = story_data.get("pages", [])
    if not pages:
        return {"status": "error", "message": "No pages found in story schema."}
        
    existing_artifacts = await tool_context.list_artifacts()
    generated_images = []
    
    print(f"🎨 ILLUSTRATOR: Starting generation for {len(pages)} pages")
    
    for page in pages:
        page_num = page.get("page_number", "unknown")
        visual_desc = page.get("visual_description", "")
        filename = f"page_{page_num}_image.jpeg"
        
        if filename in existing_artifacts:
            print(f"Skipping page {page_num}, artifact already exists.")
            generated_images.append(filename)
            continue
            
        print(f"🖌️ Generating image for page {page_num}...")
        try:
            image = client.images.generate(
                model="dall-e-3",
                prompt=f"A vibrant, colorful, and engaging children's book illustration. {visual_desc}",
                n=1,
                quality="standard",
                response_format="b64_json",
                size="1024x1024",
            )
            
            image_bytes = base64.b64decode(image.data[0].b64_json)
            
            artifact = types.Part(
                inline_data=types.Blob(
                    mime_type="image/jpeg",
                    data=image_bytes,
                )
            )
            
            await tool_context.save_artifact(
                filename=filename,
                artifact=artifact,
            )
            
            print(f"✅ Saved {filename} as an artifact.")
            generated_images.append(filename)
            
        except Exception as e:
            print(f"❌ Failed to generate image for page {page_num}: {e}")
            return {"status": "error", "message": f"Failed to generate image for page {page_num}: {str(e)}"}
            
    return {
        "status": "complete",
        "generated_images": generated_images
    }
