import os
import json

from groq import Groq
from dotenv import load_dotenv


# ==========================================
# LOAD ENVIRONMENT VARIABLES
# ==========================================

# Load variables from backend/.env
load_dotenv()


# ==========================================
# GET GROQ API KEY
# ==========================================

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

if not GROQ_API_KEY:
    raise ValueError(
        "GROQ_API_KEY not found. Please check backend/.env"
    )


# ==========================================
# CREATE GROQ CLIENT
# ==========================================

client = Groq(
    api_key=GROQ_API_KEY
)


# ==========================================
# INCIDENT ANALYSIS FUNCTION
# ==========================================

def analyze_incident(issue):

    try:

        # --------------------------------------
        # Validate user input
        # --------------------------------------

        if not issue or not issue.strip():

            return {
                "error": "Incident description cannot be empty."
            }


        # --------------------------------------
        # Call Groq LLM
        # --------------------------------------

        response = client.chat.completions.create(

            # Updated supported Groq model
            model="openai/gpt-oss-20b",

            messages=[
                {
                    "role": "system",

                    "content": """
You are an IT Service Desk Incident Analysis Agent.

Analyze the user's IT issue and return ONLY valid JSON.

Required fields:

category
device
urgency
summary

Category examples:
VPN
Password
Email
Printer
WiFi
Software
Hardware
Server
Database
Cloud
Security

Device examples:
Laptop
Desktop
Mobile
VPN Client
Email Client
Printer
Server

Urgency must be exactly one of:

Low
Medium
High
Critical

Return the result in this exact JSON structure:

{
    "category": "VPN",
    "device": "VPN Client",
    "urgency": "Medium",
    "summary": "VPN connection failed after password reset."
}

Rules:

1. Return ONLY JSON.
2. Do not include markdown.
3. Do not include explanations.
4. Do not include extra fields.
5. category must describe the type of IT incident.
6. device must identify the affected device or service.
7. urgency must be Low, Medium, High, or Critical.
8. summary must be a short and clear description of the incident.
"""
                },

                {
                    "role": "user",
                    "content": issue.strip()
                }
            ],

            temperature=0,

            response_format={
                "type": "json_object"
            }
        )


        # ======================================
        # GET AI RESPONSE
        # ======================================

        content = response.choices[0].message.content.strip()


        print("\n==============================")
        print("INCIDENT AGENT RESPONSE")
        print("==============================")
        print(content)


        # ======================================
        # CONVERT JSON TO PYTHON DICTIONARY
        # ======================================

        result = json.loads(content)


        # ======================================
        # VALIDATE REQUIRED FIELDS
        # ======================================

        required_fields = [
            "category",
            "device",
            "urgency",
            "summary"
        ]


        for field in required_fields:

            if field not in result:

                return {
                    "error": f"Missing required field: {field}"
                }


        # ======================================
        # VALIDATE URGENCY
        # ======================================

        valid_urgencies = [
            "Low",
            "Medium",
            "High",
            "Critical"
        ]


        if result["urgency"] not in valid_urgencies:

            return {
                "error": (
                    f"Invalid urgency: {result['urgency']}. "
                    f"Expected one of: {valid_urgencies}"
                )
            }


        # ======================================
        # RETURN INCIDENT RESULT
        # ======================================

        return {
            "category": result["category"],
            "device": result["device"],
            "urgency": result["urgency"],
            "summary": result["summary"]
        }


    # ==========================================
    # ERROR HANDLING
    # ==========================================

    except json.JSONDecodeError as e:

        print("\n==============================")
        print("INCIDENT AGENT JSON ERROR")
        print("==============================")
        print(str(e))


        return {
            "error": f"Invalid JSON response from AI: {str(e)}"
        }


    except Exception as e:

        print("\n==============================")
        print("INCIDENT AGENT ERROR")
        print("==============================")
        print(str(e))


        return {
            "error": str(e)
        }
