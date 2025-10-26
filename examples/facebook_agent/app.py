import gradio as gr
import requests
import json
import os
import random
from datetime import datetime
from dotenv import load_dotenv
from PIL import Image
from io import BytesIO

load_dotenv()

# --------------------------------------------------------------------------
# 1. Core Components
# --------------------------------------------------------------------------

class ContentStrategy:
    """Data class for a content strategy."""
    def __init__(self, name, landmarks, themes, hashtags):
        self.name = name
        self.landmarks = landmarks
        self.themes = themes
        self.hashtags = hashtags

    def to_dict(self):
        return {
            "name": self.name,
            "landmarks": self.landmarks,
            "themes": self.themes,
            "hashtags": self.hashtags,
        }

class ContentEngine:
    """Generates creative prompts and captions."""
    def __init__(self):
        self.strategies = {
            'luxury': ContentStrategy(
                name='luxury',
                landmarks=['Burj Khalifa', 'Palm Jumeirah', 'Dubai Marina', 'Emirates Palace'],
                themes=['opulence', 'modern architecture', 'city lights', 'exclusive lifestyle'],
                hashtags='#Luxury #Dubai #UAE #Architecture #Cityscape'
            ),
            'tech': ContentStrategy(
                name='tech',
                landmarks=['Museum of the Future', 'Masdar City', 'Dubai Silicon Oasis'],
                themes=['innovation', 'sustainability', 'smart city', 'future technology'],
                hashtags='#Tech #Innovation #Future #SmartCity #UAE'
            ),
            'cultural': ContentStrategy(
                name='cultural',
                landmarks=['Sheikh Zayed Grand Mosque', 'Al Fahidi Historical Neighbourhood', 'Louvre Abu Dhabi'],
                themes=['heritage', 'tradition', 'Islamic architecture', 'art and history'],
                hashtags='#Culture #Heritage #Art #History #UAE'
            ),
            'nature': ContentStrategy(
                name='nature',
                landmarks=['Jebel Jais', 'Mangrove National Park', 'Al Ain Oasis', 'Hatta Dam'],
                themes=['natural beauty', 'adventure', 'serenity', 'desert landscapes'],
                hashtags='#Nature #Adventure #Outdoors #UAE #Scenery'
            )
        }

    def generate_prompt(self, strategy_name):
        """Generates a prompt for image generation."""
        strategy = self.strategies[strategy_name]
        landmark = random.choice(strategy.landmarks)
        theme = random.choice(strategy.themes)
        return f"A stunning photograph of {landmark}, capturing the essence of {theme} in the UAE.", landmark

    def generate_caption(self, strategy_name, landmark):
        """Generates a caption for the post."""
        strategy = self.strategies[strategy_name]
        return (
            f"Exploring the {strategy_name} side of the UAE with this amazing view of {landmark}! 🇦🇪✨\n\n"
            f"What's your favorite landmark in the UAE? Let us know in the comments! 👇\n\n"
            f"{strategy.hashtags}"
        )

class FreeImageGenerator:
    """Generates images using a free Hugging Face Stable Diffusion model."""
    FREE_MODELS = [
        "runwayml/stable-diffusion-v1-5",
        "stabilityai/stable-diffusion-2-1",
    ]

    def __init__(self, hf_token=None):
        self.hf_token = hf_token or os.getenv("HF_TOKEN")

    def generate_image(self, prompt, model_id=None):
        """Generates an image from a prompt using the Hugging Face Inference API."""
        model_id = model_id or random.choice(self.FREE_MODELS)
        api_url = f"https://api-inference.huggingface.co/models/{model_id}"
        headers = {"Authorization": f"Bearer {self.hf_token}"} if self.hf_token else {}

        payload = {"inputs": prompt}

        response = requests.post(api_url, headers=headers, json=payload)

        if response.status_code == 200 and response.headers.get("Content-Type") == "image/jpeg":
            return Image.open(BytesIO(response.content))
        else:
            raise Exception(f"Error generating image: {response.text}")

class FacebookAutomation:
    """Handles posting to the Facebook Graph API."""
    API_VERSION = "v21.0"

    def __init__(self, page_id, access_token):
        self.page_id = page_id
        self.access_token = access_token
        self.base_url = f"https://graph.facebook.com/{self.API_VERSION}"

    def post_photo(self, image, caption):
        """Uploads a photo with a caption to the Facebook page."""
        url = f"{self.base_url}/{self.page_id}/photos"

        img_byte_arr = BytesIO()
        image.save(img_byte_arr, format='JPEG')
        img_byte_arr = img_byte_arr.getvalue()

        files = {'source': ('image.jpg', img_byte_arr, 'image/jpeg')}
        params = {
            'caption': caption,
            'access_token': self.access_token
        }

        response = requests.post(url, files=files, params=params)
        return response.json()

class AnalyticsLogger:
    """Logs post data to a JSON file."""
    def __init__(self, filepath="analytics.json"):
        self.filepath = filepath

    def log_post(self, post_data):
        """Logs a successful post."""
        try:
            with open(self.filepath, 'r+') as f:
                logs = json.load(f)
        except (FileNotFoundError, json.JSONDecodeError):
            logs = []

        logs.append(post_data)

        with open(self.filepath, 'w') as f:
            json.dump(logs, f, indent=4)

    def get_analytics(self):
        """Retrieves and summarizes analytics."""
        try:
            with open(self.filepath, 'r') as f:
                logs = json.load(f)
            return {"total_posts": len(logs), "last_post": logs[-1] if logs else None}
        except (FileNotFoundError, json.JSONDecodeError):
            return {"total_posts": 0, "last_post": None}

# --------------------------------------------------------------------------
# 2. Gradio User Interface
# --------------------------------------------------------------------------

class GradioApp:
    """Builds the Gradio web UI for the Facebook Automation Agent."""
    def __init__(self):
        self.content_engine = ContentEngine()
        self.image_generator = FreeImageGenerator()
        self.analytics_logger = AnalyticsLogger()
        self.fb_automation = None
        self.generated_image = None
        self.generated_caption = ""
        self.selected_strategy_name = "luxury"

    def connect_facebook(self, page_id, access_token):
        """Connects to Facebook and returns a status message."""
        if not page_id or not access_token:
            return "Please enter both Page ID and Access Token.", gr.update(visible=False)
        self.fb_automation = FacebookAutomation(page_id, access_token)
        return "Successfully connected to Facebook!", gr.update(visible=True)

    def generate_post(self, strategy_name):
        """Generates an image and caption based on the selected strategy."""
        self.selected_strategy_name = strategy_name
        prompt, landmark = self.content_engine.generate_prompt(strategy_name)
        caption = self.content_engine.generate_caption(strategy_name, landmark)

        try:
            image = self.image_generator.generate_image(prompt)
            self.generated_image = image
            self.generated_caption = caption
            return image, caption
        except Exception as e:
            return None, f"Error: {e}"

    def post_to_facebook(self):
        """Posts the generated content to Facebook."""
        if self.fb_automation and self.generated_image:
            try:
                result = self.fb_automation.post_photo(self.generated_image, self.generated_caption)
                if 'id' in result:
                    strategy_object = self.content_engine.strategies[self.selected_strategy_name]
                    post_data = {
                        "timestamp": datetime.now().isoformat(),
                        "strategy": strategy_object.to_dict(),
                        "post_id": result['id'],
                        "caption": self.generated_caption,
                    }
                    self.analytics_logger.log_post(post_data)
                    return f"Successfully posted to Facebook! Post ID: {result['id']}"
                else:
                    return f"Error posting to Facebook: {result.get('error', {}).get('message', 'Unknown error')}"
            except Exception as e:
                return f"An unexpected error occurred: {e}"
        return "Please generate content first."

    def refresh_analytics(self):
        """Refreshes and displays the analytics."""
        analytics = self.analytics_logger.get_analytics()
        return f"Total Posts: {analytics['total_posts']}"

    def launch(self):
        """Launches the Gradio application."""
        with gr.Blocks(theme=gr.themes.Soft()) as demo:
            gr.Markdown("# 🚀 Facebook Page Automation Agent")

            with gr.Tabs():
                with gr.TabItem("Connect & Post"):
                    with gr.Row():
                        page_id_input = gr.Textbox(label="Facebook Page ID", value=os.getenv("FACEBOOK_PAGE_ID", ""))
                        access_token_input = gr.Textbox(label="Facebook Access Token", type="password", value=os.getenv("FACEBOOK_ACCESS_TOKEN", ""))
                    connect_button = gr.Button("Connect")
                    connection_status = gr.Label()

                    with gr.Group(visible=False) as post_generation_box:
                        strategy_dropdown = gr.Dropdown(
                            choices=list(self.content_engine.strategies.keys()),
                            label="Content Strategy",
                            value="luxury"
                        )
                        generate_button = gr.Button("Generate Post")

                        with gr.Row():
                            image_preview = gr.Image(label="Image Preview")
                            caption_preview = gr.Textbox(label="Caption Preview", lines=10)

                        post_button = gr.Button("Post to Facebook")
                        post_status = gr.Label()

                with gr.TabItem("Analytics"):
                    analytics_display = gr.Textbox(label="Analytics Summary", interactive=False)
                    refresh_button = gr.Button("Refresh Analytics")

            connect_button.click(
                self.connect_facebook,
                inputs=[page_id_input, access_token_input],
                outputs=[connection_status, post_generation_box]
            )
            generate_button.click(
                self.generate_post,
                inputs=[strategy_dropdown],
                outputs=[image_preview, caption_preview]
            )
            post_button.click(self.post_to_facebook, outputs=[post_status])
            refresh_button.click(self.refresh_analytics, outputs=[analytics_display])

        demo.launch()

if __name__ == "__main__":
    app = GradioApp()
    app.launch()
