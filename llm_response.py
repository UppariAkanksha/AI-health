import google.generativeai as genai
from transformers import pipeline

genai.configure(api_key="AIzaSyClyYntHHECdHkZ0grHPbJVFl4bdR0vbrQ")
model=genai.GenerativeModel("gemini-2.0-flash")

sen_model=pipeline("sentiment-analysis")

def generate_health_info(patient_info:dict):
    prompt=f"""
    Now you are my health assistant
    Analysis following patient info:

    
    Name:{patient_info["name"]},
    Age:{patient_info["age"]},
    Weight:{patient_info["weight"]},
    Medical History:{patient_info["history"]},
    Symptoms:{patient_info["symptoms"]}
    
    provide:
    1.A detail analysis of health pattern,
    2.potential risk
    3.Best drug to cure this which is risk free
    4.what are precautions need to take
    
    """
    
    response=model.generate_content(prompt)
    
    return response
def analyse_sentiment(text):
    sentiment=sen_model(text)
    return sentiment