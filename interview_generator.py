import os
from transformers import pipeline

# We initialize this lazily to avoid loading at import time if not needed
generator = None

def get_generator():
    global generator
    if generator is None:
        try:
            generator = pipeline("text2text-generation", model="google/flan-t5-small", max_length=150)
        except Exception as e:
            print(f"Error loading model: {e}")
    return generator

def generate_questions(jd_text, company_name):
    output_dir = company_name.replace(" ", "_")
    os.makedirs(output_dir, exist_ok=True)
    out_file = os.path.join(output_dir, f"interview_{company_name}.txt")
    
    categories = ["Technical", "Behavioral", "Situational"]
    interview_doc = f"Interview Preparation for {company_name}\n"
    interview_doc += "="*40 + "\n\n"
    
    short_jd = jd_text[:300] 
    gen = get_generator()
    
    for cat in categories:
        interview_doc += f"--- {cat} Questions ---\n"
        
        prompt = f"Generate a {cat.lower()} interview question for a job with this description: {short_jd}"
        if gen:
            try:
                res = gen(prompt)
                question = res[0]["generated_text"]
                
                ans_prompt = f"Provide a brief suggested answer for this interview question: {question}"
                ans_res = gen(ans_prompt)
                answer = ans_res[0]["generated_text"]
            except Exception as e:
                question = f"What is your experience relevant to {cat} scenarios?"
                answer = "Focus on the STAR method to provide a clear, concise answer."
        else:
             question = f"What is your experience relevant to {cat} scenarios?"
             answer = "Focus on the STAR method to provide a clear, concise answer."
             
        interview_doc += f"Q: {question}\n"
        interview_doc += f"Suggested Answer: {answer}\n\n"
        
    with open(out_file, "w", encoding="utf-8") as f:
        f.write(interview_doc)
        
    return out_file
