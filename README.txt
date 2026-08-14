============================================================
                    EDUAI STUDIO
                 Beta 1.0 Prototype
============================================================

An AI-powered educational content assistant designed to help
students and teachers create study material and educational
video-generation resources.

------------------------------------------------------------
1. FEATURES
------------------------------------------------------------

EduAI Studio currently provides three main generation modes:

[1] NORMAL GENERATION
    Generates:
    - Concept explanation
    - Revision notes
    - Important concept questions with answers

[2] SCENE BLUEPRINT
    Creates a detailed educational video blueprint containing:
    - Scene-by-scene structure
    - Visual descriptions
    - Narration
    - On-screen text
    - Camera directions
    - Visual generation prompts
    - Animation directions
    - Thumbnail prompt

[3] AI VIDEO PROMPT
    Creates ready-to-use prompts for external AI video tools.

    It provides:
    - Approximately 10-second scenes
    - Reference-image prompts
    - Image-to-video prompts
    - Scene narration
    - On-screen text
    - Scene continuity instructions
    - A beginner-friendly video creation guide

------------------------------------------------------------
2. REQUIREMENTS
------------------------------------------------------------

Python 3.10 or newer is recommended.

Required Python packages are listed in:

    requirements.txt

------------------------------------------------------------
3. INSTALLATION
------------------------------------------------------------

STEP 1:
Install Python if it is not already installed.

STEP 2:
Open Command Prompt / Terminal inside the EduAI Studio folder.

STEP 3:
Install the required packages:

    pip install -r requirements.txt

STEP 4:
Configure your Gemini API key according to the API
configuration used by the project.

STEP 5:
Run the application:

    python gui.py

------------------------------------------------------------
4. BASIC USAGE
------------------------------------------------------------

STEP 1:
Enter the topic you want to study.

Example:

    Electromagnetic Induction

STEP 2:
Select the required subject and grade/class.

STEP 3:
Choose the required generation mode.

Normal:
    Creates study material.

Scene Blueprint:
    Creates a detailed educational video plan.

AI Video Prompt:
    Creates prompts that can be copied into an external
    AI video-generation service.

STEP 4:
Press the appropriate Generate button.

STEP 5:
The generated result will appear in the output area.

Generated content can also be saved in the project history.

------------------------------------------------------------
5. CREATING A VIDEO USING AI VIDEO PROMPT
------------------------------------------------------------

The AI Video Prompt mode is designed for external
image/video-generation tools.

Recommended workflow:

STEP 1:
Generate the AI Video Prompt in EduAI Studio.

STEP 2:
Copy the prompt for Scene 1.

STEP 3:
Paste it into a suitable AI video-generation service.

STEP 4:
Generate the scene and download it.

STEP 5:
Repeat for every scene.

STEP 6:
Open a video editor such as:

    - Filmora
    - CapCut
    - DaVinci Resolve
    - Adobe Premiere Pro

STEP 7:
Place the generated scenes in order:

    Scene 01
    Scene 02
    Scene 03
    Scene 04
    ...

STEP 8:
Add the provided narration, captions, and other optional
elements.

STEP 9:
Export the completed educational video.

------------------------------------------------------------
6. PROJECT STRUCTURE
------------------------------------------------------------

EduAI Studio/
│
├── gui.py
├── gemini_client.py
├── image_generator.py
├── requirements.txt
├── README.txt
│
├── prompts/
│   ├── master_prompt.txt
│   ├── video_prompt.txt
│   └── ai_video_prompt.txt
│
├── outputs/
│
└── history/
    └── Generated project files

------------------------------------------------------------
7. PROMPT FILES
------------------------------------------------------------

master_prompt.txt
    Used for normal educational content generation.

video_prompt.txt
    Used for detailed scene/video blueprint generation.

ai_video_prompt.txt
    Used for ready-to-copy AI video-generation instructions.

------------------------------------------------------------
8. API / INTERNET REQUIREMENT
------------------------------------------------------------

EduAI Studio uses cloud-based AI services for generation.

An active internet connection is required for AI generation.

A valid API key and an account with the required service
may be necessary.

API usage limits and billing/quota restrictions depend on
the service and account being used.

------------------------------------------------------------
9. IMAGE GENERATION
------------------------------------------------------------

The project may contain image-generation functionality.

Availability depends on the configured image-generation
provider and its current API access, credits, and quotas.

If an image-generation provider is unavailable, the rest of
EduAI Studio can still be used for educational content and
video prompts where supported.

------------------------------------------------------------
10. TROUBLESHOOTING
------------------------------------------------------------

If you see:

"ModuleNotFoundError"

Run:

    pip install -r requirements.txt


If the application does not start:

    1. Check that Python is installed.
    2. Check that you are inside the EduAI Studio folder.
    3. Install the requirements again.
    4. Check the API configuration.


If AI generation returns a quota or billing error:

    The API provider has reached its current usage limit.
    Check the provider's account, quota, or billing status.

------------------------------------------------------------
11. BETA 1.0 STATUS
------------------------------------------------------------

EduAI Studio Beta 1.0 is a prototype.

Current focus:

    - Educational explanation generation
    - Revision notes
    - Concept questions
    - Video scene blueprints
    - AI video-generation prompts
    - Project history
    - Basic content management

Future versions may include:

    - Test/question-paper generation
    - More educational tools
    - Improved image generation
    - Video generation
    - Automated video stitching
    - Editing features
    - Additional AI providers/models

------------------------------------------------------------
12. IMPORTANT
------------------------------------------------------------

This project is a prototype intended for educational
experimentation and demonstration.

AI-generated content should be reviewed for accuracy before
being used as official teaching material.

============================================================
                    END OF README
============================================================