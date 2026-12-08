
# ==========================================================
# PROJECT: AI LOG ANALYZER
# FILE: llm_test.py
#
# PURPOSE:
# Test the connection between Python, LangChain and Gemini.
#
# CONCEPTS:
# 1. Environment variables
# 2. API integration
# 3. LLM (Large Language Model)
# 4. Prompt and model invocation
# 5. Exception handling
# ==========================================================

# CONCEPT: os
# The os module helps Python interact with environment settings.

import os

# CONCEPT: load_dotenv()
# Loads variables stored in our .env file into the environment.

from dotenv import load_dotenv

# CONCEPT: ChatGoogleGenerativeAI
# LangChain's integration for communicating with Gemini models.

from langchain_google_genai import ChatGoogleGenerativeAI


# STEP 1: Load our environment variables
load_dotenv()

# STEP 2: Retrieve the API key securely
api_key = os.getenv("GOOGLE_API_KEY")

if not api_key:
    raise ValueError("Google API key not found. Check your .env file.")



# Initialize Gemini through LangChain
# Using the currently recommended Gemini model.
# Flash-Lite is suitable for fast AI analysis tasks.

llm = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite",
    api_key=api_key
)

# STEP 4: Create a prompt
prompt = """
You are an application support engineer.

Explain what a database connection timeout means
in simple technical language.
Suggest three troubleshooting steps.
"""


# STEP 5: Send the prompt to Gemini
# invoke() sends the input to the model and receives a response.

try:
    response = llm.invoke(prompt)

    # STEP 6: Display the model response
    print("\n===== GEMINI RESPONSE =====\n")
    print(response.content)

except Exception as error:
    print("LLM connection failed:", error)
