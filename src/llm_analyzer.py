
# ==========================================================
# PROJECT: AI LOG ANALYZER
# FILE: llm_analyzer.py
#
# PURPOSE:
# Send detected application errors and warnings to Gemini
# and receive an AI-assisted technical investigation.
#
# CONCEPTS:
# 1. Environment variables
# 2. LangChain LLM integration
# 3. Functions and parameters
# 4. Prompt engineering
# 5. Exception handling
# ==========================================================

import os

# Loads API credentials from our .env file
from dotenv import load_dotenv

# LangChain integration for Google's Gemini model
from langchain_google_genai import ChatGoogleGenerativeAI


# STEP 1: Load environment variables
load_dotenv()

# STEP 2: Retrieve API key securely
api_key = os.getenv("GOOGLE_API_KEY")

if not api_key:
    raise ValueError("Google API key not found. Check your .env file.")


# STEP 3: Initialize the LLM
# We initialize the model once and reuse it.
llm = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite",
    api_key=api_key
)


def analyze_with_llm(errors, warnings, historical_incidents):
    """
    PURPOSE:
    Accept detected errors and warnings and ask Gemini
    to investigate them.

    PARAMETERS:
    errors -> List containing ERROR log entries.
    warnings -> List containing WARN log entries.
    historical_incidents -> Similar incidents retrieved from ChromaDB.

    RETURN:
    AI-generated investigation as text.
    """

    # STEP 4: Build the prompt using the supplied log data
    prompt = f"""
    You are an experienced application support engineer.

    Analyze the following application logs.

    ERRORS:
    {errors}

    WARNINGS:
    {warnings}
    
    HISTORICAL INCIDENTS:
    {historical_incidents}

    Provide your investigation using these sections:

    1. Incident Summary
    2. Possible Root Cause
    3. Evidence from Logs
    4. Recommended Troubleshooting Steps
    5. Severity (Low, Medium, High)

    Important:
    - Do not invent facts.
    - Separate confirmed evidence from possible causes.
    - Compare current logs with historical incidents.
    - Identify which historical incidents are relevant.
    - Do not assume historical causes are confirmed for the current incident.
    - Clearly distinguish historical resolutions from recommended checks.
    - If the logs are insufficient, clearly mention it.
    - Assign severity based on evidence of business impact.
    - If impact cannot be established from the logs,
    label severity as provisional and explain why.
    - Do not assume a system-wide outage from an individual failure.
    """

    # STEP 5: Send prompt to Gemini
    try:
        response = llm.invoke(prompt)

        # Return the generated analysis to the calling program
        return response.content

    except Exception as error:
        return f"AI analysis failed: {error}"
