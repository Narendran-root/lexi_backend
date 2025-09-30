# Lexi : Backend Engineer Assessment

## 📌 Introduction
This project implements a backend service that replicates the **Advanced Case Search** functionality from the [Jagriti portal](https://e-jagriti.gov.in/advance-case-search).  
It allows users (lawyers, paralegals, or legal tech apps) to query **District Consumer Courts (DCDRC)** case information through clean REST APIs.

The backend supports **two categories of search**:
- **Normal Search** → Case number, complainant, respondent  
- **Advanced Search** → Complainant advocate, respondent advocate, industry type, judge 

This mirrors the Jagriti portal’s **basic vs. advanced search flow**, but exposes it via structured JSON APIs.

---

## 🚀 Features
- **Search Endpoints**
  - `/cases/by-case-number`
  - `/cases/by-complainant`
  - `/cases/by-respondent`
  - `/cases/by-complainant-advocate`
  - `/cases/by-respondent-advocate`
  - `/cases/by-industry-type`
  - `/cases/by-judge`
  - 
- **Supporting Endpoints**
  - `/states` → List available states with IDs
  - `/commissions/{state_id}` → List commissions for the state
- **Outputs** → Each case returns:
  ```json
  {
    "case_number": "123/2025",
    "case_stage": "Hearing",
    "filing_date": "2025-02-01",
    "complainant": "John Doe",
    "complainant_advocate": "Adv. Reddy",
    "respondent": "XYZ Ltd.",
    "respondent_advocate": "Adv. Mehta",
    "document_link": "https://e-jagriti.gov.in/.../case123"
  }
⚙️ Tech Stack
FastAPI (Python 3.10+)

httpx for network requests

pydantic for request/response models

🛠️ Setup Instructions
Local Setup
bash
Copy code
git clone https://github.com/YOUR_USERNAME/lexi-dcdrc-search.git
cd lexi-dcdrc-search
python -m venv venv
source venv/bin/activate  # On Windows use venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
