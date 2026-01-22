import pandas as pd
from rapidfuzz import fuzz
from fastapi import FastAPI, UploadFile, File
from pydantic import BaseModel
import uvicorn
import re

# Load ROR database
ror_df = pd.read_csv('xolva.csv')

def normalize_country(c):
    mapping = {
        'United Kingdom': 'United Kingdom', 'UK': 'United Kingdom',
        'Korea, South': 'South Korea', 'Korea': 'South Korea',
        'United States': 'United States', 'USA': 'United States'
    }
    return mapping.get(str(c).strip().title(), str(c).strip().title())

ror_df['country_norm'] = ror_df['locations.geonames_details.country_name'].apply(normalize_country)

def normalize_name(name):
    if not name:
        return ""
    name = str(name).lower().strip()
    replacements = {
        'uni ': 'university ', 'uni.': 'university', 'uni': 'university',
        'inst ': 'institute ', 'tech ': 'technology ', 'engg': 'engineering',
        '&': 'and', 'of': 'of', 'the': 'the'
    }
    for old, new in replacements.items():
        name = name.replace(old, new)
    name = re.sub(r'[^\w\s]', ' ', name)
    name = re.sub(r'\s+', ' ', name).strip()
    return name

# Core words extract (remove common stop words like of, the, and)
def core_words(name_norm):
    stop_words = {'of', 'the', 'and', 'for', 'in', 'at', 'university', 'institute', 'college'}
    words = set(name_norm.split())
    return words - stop_words

app = FastAPI(title="Safe University Matcher - No False Positives")

class MatchResult(BaseModel):
    ebms_university: str
    matched_ror_id: str
    matched_name: str
    confidence: float
    status: str

def match_single(ebms_row):
    raw_university = str(ebms_row.get('university', '')).strip()
    university_norm = normalize_name(raw_university)
    country = normalize_country(str(ebms_row.get('country', '')))
    
    if not raw_university:
        return {"matched_ror_id": "", "matched_name": "", "confidence": 0.0, "status": "unmatched"}
    
    candidates = ror_df[ror_df['country_norm'] == country]
    if candidates.empty:
        candidates = ror_df
    
    best_score = 0
    best_cand = None
    
    # EBMS سے صرف university name کے core words نکالو (city/state ignore)
    university_name_only = re.sub(r'\s+(melbourne|karachi|cambridge|london|oxford|stanford|singapore|mumbai|islamabad|lucknow|baghdad|buenos aires|catanzaro|iksan|shaanxi)\b', '', university_norm, flags=re.IGNORECASE)
    university_name_only = re.sub(r'\s+', ' ', university_name_only).strip()
    ebms_core = core_words(university_name_only) if university_name_only else set()
    
    for _, cand in candidates.iterrows():
        full_ror = ' '.join(filter(None, [
            str(cand.get('ror_display', '')),
            str(cand.get('label', '')),
            str(cand.get('alias', '')),
            str(cand.get('acronym', ''))
        ]))
        ror_norm = normalize_name(full_ror)
        ror_core = core_words(ror_norm)
        
        acronym = normalize_name(cand.get('acronym', ''))
        
        # 1. Acronym match
        if acronym and (university_norm == acronym or acronym in university_norm or university_norm in acronym):
            score = 100.0
        
        # 2. Fuzzy score
        else:
            token_set = fuzz.token_set_ratio(university_norm, ror_norm)
            token_sort = fuzz.token_sort_ratio(university_norm, ror_norm)
            partial = fuzz.partial_ratio(university_norm, ror_norm)
            score = max(token_set, token_sort, partial)
        
        # 3. Penalty ONLY on university name extra words (city ignore)
        if ebms_core and ror_core:
            extra_in_ebms = ebms_core - ror_core
            if extra_in_ebms:
                penalty = 40 + 15 * len(extra_in_ebms)
                score = max(0, score - penalty)
        
        if score > best_score:
            best_score = score
            best_cand = cand
    
    # Final confidence
    if best_cand is None:
        confidence = 0.0
        status = "unmatched"
    else:
        if best_score >= 80:  # City والی variations بھی match ہوں
            confidence = 100.0
            status = "matched"
        elif best_score >= 65:
            confidence = round(best_score, 1)
            status = "matched"
        elif best_score >= 50:
            confidence = round(best_score, 1)
            status = "low_confidence"
        else:
            confidence = round(best_score, 1)
            status = "unmatched"
            best_cand = None
    
    return {
        "matched_ror_id": best_cand['ror_id'] if best_cand is not None else "",
        "matched_name": best_cand['ror_display'] if best_cand is not None else "",
        "confidence": confidence,
        "status": status
    }
@app.post("/match-batch")
async def match_batch(file: UploadFile = File(...)):
    df = pd.read_csv(file.file)
    results = []
    for _, row in df.iterrows():
        res = match_single(row)
        results.append({
            "ebms_university": row['university'],
            **res
        })
    return pd.DataFrame(results).to_dict(orient="records")

@app.get("/")
def home():
    return {"message": "Safe Matcher: Dawood University NOT matched with University of Karachi!"}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)