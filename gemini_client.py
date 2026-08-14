from google import genai
from config import API_KEY, MODEL_NAME

client = genai.Client(api_key=API_KEY)


def generate_lesson(
    topic,
    subject,
    grade,
    duration
):

    try:

        with open(
            "prompts/master_prompt.txt",
            "r",
            encoding="utf-8"
        ) as file:

            prompt = file.read()

        prompt = (
            prompt
            .replace("{topic}", topic)
            .replace("{subject}", subject)
            .replace("{grade}", grade)
            .replace("{duration}", duration)
        )

        response = client.models.generate_content(
            model=MODEL_NAME,
            contents=prompt
        )

        return response.text

    except Exception as e:

        return f"\n[ERROR]\n{str(e)}"

def generate_video_blueprint(
    topic,
    subject,
    grade,
    duration
):

    try:

        with open(
            "prompts/video_prompt.txt",
            "r",
            encoding="utf-8"
        ) as file:

            prompt = file.read()

        prompt = prompt.replace(
            "{topic}",
            topic
        )

        prompt = prompt.replace(
            "{subject}",
            subject
        )

        prompt = prompt.replace(
            "{grade}",
            grade
        )

        prompt = prompt.replace(
            "{duration}",
            duration
        )

        response = client.models.generate_content(
            model=MODEL_NAME,
            contents=prompt
        )

        return response.text

    except Exception as e:

        return f"\n[ERROR]\n{str(e)}"

def generate_ai_video_prompt(
    topic,
    subject,
    grade,
    duration
):

    try:

        with open(
            "prompts/ai_video_prompt.txt",
            "r",
            encoding="utf-8"
        ) as file:

            prompt = file.read()

        prompt = prompt.replace(
            "{topic}",
            topic
        )

        prompt = prompt.replace(
            "{subject}",
            subject
        )

        prompt = prompt.replace(
            "{grade}",
            grade
        )

        prompt = prompt.replace(
            "{duration}",
            duration
        )

        response = client.models.generate_content(
            model=MODEL_NAME,
            contents=prompt
        )

        return response.text

    except Exception as e:

        return f"[ERROR]\n{str(e)}"