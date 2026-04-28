import streamlit as st
import os
import tempfile
import keyword_extractor
import resume_processor
import interview_generator

st.set_page_config(page_title="Job Application Agent", layout="wide")
st.title("🚀 AI Job Application Agent")

st.sidebar.header("Inputs")
company_name = st.sidebar.text_input("Company Name", "Tech_Corp")
jd_text = st.sidebar.text_area("Job Description (Text)", height=200)

uploaded_resume = st.sidebar.file_uploader("Upload your Resume", type=["pdf", "docx"])

if "jd_keywords" not in st.session_state:
    st.session_state.jd_keywords = None
if "resume_path" not in st.session_state:
    st.session_state.resume_path = None
if "missing_skills" not in st.session_state:
    st.session_state.missing_skills = None
if "interview_path" not in st.session_state:
    st.session_state.interview_path = None

col1, col2, col3 = st.columns(3)

with col1:
    if st.button("Extract Keywords"):
        if jd_text:
            with st.spinner("Extracting keywords using NLP..."):
                keywords = keyword_extractor.extract_keywords(jd_text)
                st.session_state.jd_keywords = keywords
                st.success("Keywords extracted!")
        else:
            st.warning("Please provide a Job Description.")

with col2:
    if st.button("Update Resume"):
        if uploaded_resume and jd_text and company_name:
            with st.spinner("Processing resume and matching..."):
                # Save uploaded file temporarily
                ext = os.path.splitext(uploaded_resume.name)[1]
                with tempfile.NamedTemporaryFile(delete=False, suffix=ext) as tmp:
                    tmp.write(uploaded_resume.getvalue())
                    tmp_path = tmp.name
                
                new_resume_path, missing_skills = resume_processor.process_resume(tmp_path, jd_text, company_name)
                st.session_state.resume_path = new_resume_path
                st.session_state.missing_skills = missing_skills
                st.success("Resume updated!")
        else:
            st.warning("Please provide Resume, Job Description, and Company Name.")

with col3:
    if st.button("Generate Interview Q&A"):
        if jd_text and company_name:
            with st.spinner("Generating interview Q&A with Hugging Face..."):
                interview_path = interview_generator.generate_questions(jd_text, company_name)
                st.session_state.interview_path = interview_path
                st.success("Interview Q&A generated!")
        else:
            st.warning("Please provide Job Description and Company Name.")

st.divider()

if st.session_state.jd_keywords:
    st.subheader("🔑 Extracted Keywords")
    st.write("**Technical Skills:**", ", ".join(st.session_state.jd_keywords.get("technical_skills", [])))
    st.write("**Soft Skills:**", ", ".join(st.session_state.jd_keywords.get("soft_skills", [])))

if st.session_state.resume_path and os.path.exists(st.session_state.resume_path):
    st.subheader("📄 Tailored Resume")
    st.write("Identified missing skills to add:", ", ".join(st.session_state.missing_skills))
    with open(st.session_state.resume_path, "rb") as f:
        st.download_button(
            label="Download Tailored Resume (DOCX)",
            data=f,
            file_name=os.path.basename(st.session_state.resume_path),
            mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document"
        )

if st.session_state.interview_path and os.path.exists(st.session_state.interview_path):
    st.subheader("🎯 Interview Prep")
    with open(st.session_state.interview_path, "r", encoding="utf-8") as f:
        content = f.read()
        st.text_area("Generated Q&A", content, height=300)
    
    with open(st.session_state.interview_path, "rb") as f:
        st.download_button(
            label="Download Interview Q&A (TXT)",
            data=f,
            file_name=os.path.basename(st.session_state.interview_path),
            mime="text/plain"
        )
