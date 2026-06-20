"""
ATS Resume Expert
Streamlit + Gemini 1.5 Flash
"""

import os
import base64
import fitz
import streamlit as st
import google.generativeai as genai
from dotenv import load_dotenv
from mindmap import create_mindmap

# ==========================================
# Load Environment Variables
# ==========================================

load_dotenv()

genai.configure(
    api_key=os.getenv("GOOGLE_API_KEY")
)


# ==========================================
# Gemini Response Function
# ==========================================

def get_gemini_response(prompt, pdf_content, job_description):

    model = genai.GenerativeModel("gemini-2.5-flash")

    response = model.generate_content(
        [
            prompt,
            pdf_content[0],
            f"Job Description:\n{job_description}"
        ]
    )

    return response.text


# ==========================================
# Convert PDF to Image using PyMuPDF
# ==========================================

def input_setup(uploaded_file):

    if uploaded_file is None:
        raise FileNotFoundError("No file uploaded")

    pdf_document = fitz.open(
        stream=uploaded_file.read(),
        filetype="pdf"
    )

    first_page = pdf_document[0]

    pix = first_page.get_pixmap()

    image_bytes = pix.tobytes("jpeg")

    pdf_parts = [
        {
            "mime_type": "image/jpeg",
            "data": base64.b64encode(image_bytes).decode()
        }
    ]

    return pdf_parts


# ==========================================
# Streamlit UI
# ==========================================

st.set_page_config(
    page_title="ATS Resume Expert"
)

st.header("📄 ATS Resume Tracking System")

job_description = st.text_area(
    "Enter Job Description"
)

uploaded_file = st.file_uploader(
    "Upload Your Resume (PDF)",
    type=["pdf"]
)

if uploaded_file is not None:
    st.success("Resume Uploaded Successfully")


# ==========================================
# Buttons
# ==========================================

submit1 = st.button(
    "Tell Me About The Resume"
)

submit2 = st.button(
    "How Can I Improve My Skills"
)

submit3 = st.button(
    "ATS Percentage Score"
)
submit4 = st.button(
    "Generate Mind Map")


# ==========================================
# Prompt 1
# ==========================================

input_prompt1 = """
You are an experienced Technical Human Resource Manager.

Review the resume against the provided Job Description.

Provide:
1. Overall Evaluation
2. Strengths
3. Weaknesses
4. Missing Requirements
5. Hiring Recommendation
"""


# ==========================================
# Prompt 2
# ==========================================

input_prompt2 = """
You are a Career Coach and ATS Expert.

Analyze the resume and provide:

1. Missing Technical Skills
2. Missing Projects
3. Missing Certifications
4. Missing Keywords
5. Learning Roadmap
6. Resume Improvement Suggestions
7. Interview Preparation Advice
"""


# ==========================================
# Prompt 3
# ==========================================

input_prompt3 = """
You are an ATS Scanner.

Analyze the resume against the Job Description.

Provide:

1. ATS Match Percentage
2. Missing Keywords
3. Skills Match Analysis
4. Strength Areas
5. Weak Areas
6. Final Suggestions

Display ATS Percentage at the top.
"""
input_prompt4 = """
You are an AI Resume Analyzer.

Return ONLY valid JSON. No explanation.

{
 "Strengths": [],
 "Weaknesses": [],
 "Missing Skills": [],
 "Missing Projects": [],
 "Missing Certifications": [],
 "ATS Keywords": [],
 "Improvement Plan": []
}
"""

# ==========================================
# Resume Analysis
# ==========================================

if submit1:

    if uploaded_file is not None:

        pdf_content = input_setup(uploaded_file)

        response = get_gemini_response(
            input_prompt1,
            pdf_content,
            job_description
        )

        st.subheader("Resume Analysis")

        st.write(response)
        
    else:

        st.warning(
            "Please upload a resume."
        )


# ==========================================
# Skill Suggestions
# ==========================================

elif submit2:

    if uploaded_file is not None:

        pdf_content = input_setup(uploaded_file)

        response = get_gemini_response(
            input_prompt2,
            pdf_content,
            job_description
        )

        st.subheader(
            "Skill Improvement Suggestions"
        )

        st.write(response)

    else:

        st.warning(
            "Please upload a resume."
        )


# ==========================================
# ATS Score
# ==========================================

elif submit3:

    if uploaded_file is not None:

        pdf_content = input_setup(uploaded_file)

        response = get_gemini_response(
            input_prompt3,
            pdf_content,
            job_description
        )

        st.subheader(
            "ATS Score Analysis"
        )

        st.write(response)

    else:

        st.warning(
            "Please upload a resume."
        )
        
elif submit4:

    if uploaded_file is not None:

        with st.spinner("Generating Mind Map... Please wait ⏳"):

            pdf_content = input_setup(uploaded_file)

            # Gemini call
            response = get_gemini_response(
                input_prompt4,
                pdf_content,
                job_description
            )

            import json

            try:
                clean_response = response.strip()

                if clean_response.startswith("```"):
                    clean_response = clean_response.split("```")[1]
                    clean_response = clean_response.replace("json", "").strip()

                data = json.loads(clean_response)

            except Exception as e:
                st.error("AI did not return proper JSON")
                st.write(response)
                st.stop()

            st.subheader(" Resume Mind Map")

            # Generate mindmap
            create_mindmap(data)
            import os
            import streamlit.components.v1 as components
            
            if os.path.exists("mindmap.html"):
                
               with open("mindmap.html", "r", encoding="utf-8") as f:
                   components.html(f.read(), height=600)
                
               st.success("Mind Map Generated Successfully ✅")
            else:
                 st.error("Mindmap file not generated properly ❌")
                   

        


   

       
