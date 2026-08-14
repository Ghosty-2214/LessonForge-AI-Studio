import os

from google import genai
from google.genai import types

from huggingface_hub import InferenceClient

from config import API_KEY, HF_TOKEN


# =============================
# GEMINI
# =============================

gemini_client = genai.Client(
    api_key=API_KEY
)


# =============================
# HUGGING FACE
# =============================

hf_client = InferenceClient(
    api_key=HF_TOKEN
)


# =============================
# AVAILABLE MODELS
# =============================

HF_MODELS = {
    "Qwen Image": "Qwen/Qwen-Image",
    "FLUX Krea": "black-forest-labs/FLUX.1-Krea-dev",
    "Hyper-SD": "ByteDance/Hyper-SD"
}


# =============================
# IMAGE GENERATOR
# =============================

def generate_image(
    prompt,
    output_path,
    provider="huggingface",
    model="FLUX Krea",
    aspect_ratio="16:9",
    resolution="1K"
):

    try:

        folder = os.path.dirname(output_path)

        if folder:
            os.makedirs(
                folder,
                exist_ok=True
            )


        # =============================
        # HUGGING FACE
        # =============================

        if provider == "huggingface":

            if model not in HF_MODELS:

                return (
                    "[ERROR]\n"
                    f"Unknown Hugging Face model: {model}"
                )

            model_id = HF_MODELS[model]

            image = hf_client.text_to_image(
                prompt=prompt,
                model=model_id
            )

            image.save(
                output_path
            )

            return output_path


        # =============================
        # GEMINI
        # =============================

        elif provider == "gemini":

            response = gemini_client.models.generate_content(
                model="gemini-3.1-flash-image",
                contents=prompt,
                config=types.GenerateContentConfig(
                    response_modalities=[
                        "IMAGE"
                    ],
                    image_config=types.ImageConfig(
                        aspect_ratio=aspect_ratio,
                        image_size=resolution
                    )
                )
            )

            for part in response.parts:

                if part.inline_data is not None:

                    image = part.as_image()

                    image.save(
                        output_path
                    )

                    return output_path

            return (
                "[ERROR]\n"
                "No image was returned."
            )


        # =============================
        # UNKNOWN PROVIDER
        # =============================

        else:

            return (
                "[ERROR]\n"
                f"Unknown provider: {provider}"
            )


    except Exception as e:

        return (
            "[ERROR]\n"
            f"{str(e)}"
        )