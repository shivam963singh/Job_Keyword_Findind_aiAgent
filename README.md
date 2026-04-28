# AI Job Application Agent

This agent automates the job application pipeline, allowing you to:
1. Extract keywords from Job Descriptions using NLP (spaCy).
2. Tailor your resume based on extracted keywords and missing skills.
3. Generate specific interview questions based on the job description using a local LLM (`google/flan-t5-small`).

## Setup

1. Run `install.bat` to set up the virtual environment, install the requirements, and download the NLP models.
2. Run `start_agent.bat` to launch the Streamlit interface.

## Features

- **Keyword Extraction**: Uses `spacy` to identify technical and soft skills.
- **Resume Tailoring**: Parses `.docx` and `.pdf` files and suggests skills to add. Outputs an ATS-friendly tailored `.docx`.
- **Interview Generation**: Uses Hugging Face's `transformers` library to predict Technical, Behavioral, and Situational interview questions.

## Notes
- Ensure your environment has a stable internet connection on first run to download the `flan-t5-small` model and `spacy` core module.
- All dependencies are free and open-source models, running locally for data privacy.
