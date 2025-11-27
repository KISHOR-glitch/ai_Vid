import os
import fitz
from django.conf import settings
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Resume
from django.conf import settings
from openai import OpenAI

import re

def clean_text(text):
    # Remove bullet points
    text = re.sub(r"[•●▪■□◆◇○]", " ", text)

    # Remove multiple spaces and newlines
    text = re.sub(r"\s+", " ", text)

    # Remove weird unicode characters
    text = text.encode("ascii", "ignore").decode()

    # Trim spaces
    text = text.strip()

    return text

@api_view(['GET'])
def test(request):
    return Response({"message": "Backend is working!"})

@api_view(['POST'])
def upload_resume(request):
    if 'resume' not in request.FILES:
        return Response({'error': 'No file uploaded'}, status=400)

    uploaded_file = request.FILES['resume']

    # Save directly into uploads/
    resume = Resume()
    resume.file.save(uploaded_file.name, uploaded_file)

    saved_path = resume.file.path

    # Extract text
    doc = fitz.open(saved_path)
    extracted_text = ""
    for page in doc:
        extracted_text += page.get_text()

    cleaned = clean_text(extracted_text)
    resume.extracted_text = cleaned

    resume.save()
    return Response({
    "message": "Uploaded & cleaned",
    "text": cleaned,
    "path": resume.file.path,
    "url": resume.file.url,
})


client = OpenAI(api_key=settings.OPENAI_API_KEY)

@api_view(['POST'])
def generate_script_api(request):
    resume_text = request.data.get("text")

    if not resume_text:
        return Response({"error": "No resume text provided"}, status=400)

    prompt = f"""
    Turn this resume into a short 20–25 second Video CV script.
    Make it friendly, confident, and professional.

    Resume Text:
    {resume_text}

    Script:
    """

    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": prompt}],
            max_tokens=200
        )
        script = response.choices[0].message.content

        return Response({
            "message": "Script generated successfully",
            "script": script
        })

    except Exception as e:
        return Response({"error": str(e)}, status=500)
