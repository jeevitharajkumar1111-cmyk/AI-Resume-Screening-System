
import streamlit as st
import re
from pypdf import PdfReader

# Page settings
st.set_page_config(
    page_title="AI Resume Screening",
    page_icon="📄"
)

st.title("AI Resume Screening System")
st.write("Upload a resume and compare it with a job description.")

# Skill list
skills = [
    "python", "java", "sql", "machine learning",
    "deep learning", "html", "css", "javascript",
    "pandas", "numpy", "data analysis",
    "communication", "power bi", "excel",
    "streamlit", "artificial intelligence"
]

# Upload resume
uploaded_file = st.file_uploader(
    "Upload Resume (PDF)",
    type=["pdf"]
)

# Enter job description
job_description = st.text_area(
    "Enter Job Description"
)

if st.button("Analyze Resume"):

    if uploaded_file is not None and job_description.strip():

        # Read PDF
        reader = PdfReader(uploaded_file)

        resume_text = ""

        for page in reader.pages:
            resume_text += page.extract_text() or ""

        # Convert text to lowercase
        resume_text = resume_text.lower()
        job_description = job_description.lower()

        # Find skills
        resume_skills = [
            skill for skill in skills
            if re.search(r"\b" + re.escape(skill) + r"\b", resume_text)
        ]

        required_skills = [
            skill for skill in skills
            if re.search(r"\b" + re.escape(skill) + r"\b", job_description)
        ]

        # Calculate matching score
        if required_skills:
            matched_skills = [
                skill for skill in required_skills
                if skill in resume_skills
            ]

            score = (
                len(matched_skills) / len(required_skills)
            ) * 100

            st.subheader("Resume Analysis Results")

            st.metric("Skill Match Score", f"{score:.2f}%")

            st.write("### Matched Skills")
            st.write(matched_skills if matched_skills else "No matched skills")

            st.write("### Missing Skills")
            missing_skills = [
                skill for skill in required_skills
                if skill not in resume_skills
            ]
            st.write(missing_skills if missing_skills else "No missing skills")

            st.success("Resume analysis completed!")

            st.info(
                "This score measures keyword overlap only. "
                "It is not a measure of overall candidate suitability."
            )

        else:
            st.warning("No supported skills found in the job description.")

    else:
        st.warning("Please upload a resume and enter a job description.")
