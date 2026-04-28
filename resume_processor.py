import os
import fitz  # PyMuPDF
from docx import Document
import keyword_extractor

def extract_text_from_pdf(pdf_path):
    text = ""
    try:
        doc = fitz.open(pdf_path)
        for page in doc:
            text += page.get_text()
    except Exception as e:
        print(f"Error reading PDF: {e}")
    return text

def extract_text_from_docx(docx_path):
    text = ""
    try:
        doc = Document(docx_path)
        for para in doc.paragraphs:
            text += para.text + "\n"
    except Exception as e:
        print(f"Error reading DOCX: {e}")
    return text

def process_resume(file_path, jd_text, company_name):
    # Parse resume
    ext = os.path.splitext(file_path)[1].lower()
    resume_text = ""
    if ext == ".pdf":
        resume_text = extract_text_from_pdf(file_path)
    elif ext == ".docx":
        resume_text = extract_text_from_docx(file_path)
    
    # Extract keywords from JD
    jd_keywords = keyword_extractor.extract_keywords(jd_text)
    
    # Analyze resume against JD keywords
    missing_skills = []
    resume_text_lower = resume_text.lower()
    for skill in jd_keywords["technical_skills"] + jd_keywords["soft_skills"]:
        if skill.lower() not in resume_text_lower:
            missing_skills.append(skill)
            
    # Create folder
    output_dir = company_name.replace(" ", "_")
    os.makedirs(output_dir, exist_ok=True)
    
    # Generate updated resume (DOCX)
    new_resume_path = os.path.join(output_dir, f"resume_{company_name}.docx")
    
    doc = Document()
    doc.add_heading('Tailored Resume', 0)
    
    if ext == ".docx":
        # Copy content from original
        old_doc = Document(file_path)
        for para in old_doc.paragraphs:
            doc.add_paragraph(para.text)
    else:
        # Just dump the text for PDF
        doc.add_paragraph(resume_text)
        
    if missing_skills:
        doc.add_heading('Keywords to Add (Suggested by AI)', level=1)
        doc.add_paragraph(", ".join(missing_skills))
    
    doc.save(new_resume_path)
    
    return new_resume_path, missing_skills
