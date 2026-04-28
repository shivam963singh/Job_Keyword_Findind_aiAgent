import spacy

try:
    nlp = spacy.load("en_core_web_sm")
except OSError:
    import spacy.cli
    spacy.cli.download("en_core_web_sm")
    nlp = spacy.load("en_core_web_sm")

def extract_keywords(text):
    """
    Extract keywords, skills, and qualifications from a given text (like a JD).
    Uses spaCy for NER and POS tagging.
    """
    doc = nlp(text)
    
    keywords = {
        "technical_skills": set(),
        "soft_skills": set(),
        "roles": set()
    }
    
    # Very basic lists to categorize some common terms for demonstration
    common_soft_skills = {"leadership", "communication", "teamwork", "problem solving", "time management", "adaptability", "critical thinking", "collaboration", "management", "analytical"}
    
    # Noun phrases are good candidates for skills/qualifications
    for chunk in doc.noun_chunks:
        phrase = chunk.text.lower().strip()
        # Filter out common stop words and pronouns
        if chunk.root.pos_ not in ["PRON", "DET"] and len(phrase) > 2:
            if any(soft_skill in phrase for soft_skill in common_soft_skills):
                keywords["soft_skills"].add(phrase.title())
            else:
                keywords["technical_skills"].add(phrase.title())
                
    # Look at entities
    for ent in doc.ents:
        if ent.label_ in ["ORG", "PRODUCT", "WORK_OF_ART", "GPE"]:
            keywords["technical_skills"].add(ent.text)
            
    return {k: list(v)[:20] for k, v in keywords.items()} # Limit to top 20 for simplicity
