# FairHire – AI Recruitment Decision-Support Prototype

FairHire demonstrates a multi-agent recruitment workflow:
1. CV Extraction Agent – extracts structured, job-related information.
2. Screening Agent – explains a transparent skills/experience score.
3. Fairness Agent – reviews controlled counterfactual invariance tests.
4. Scheduling Agent – proposes only recruiter-provided interview slots.
5. Human-in-the-loop – recruiter approval is required before Gmail sends an invitation.

**Important:** This is an educational prototype, not a validated hiring assessment tool. It must not make autonomous hiring/rejection decisions. Human review is mandatory. The fairness checks create synthetic name, gender-indicator and university variations, run them through the anonymization step, and compare the resulting model inputs. They are limited pipeline tests and do not prove absence of bias.

## 5. Run
```powershell
streamlit run app.py
```
The application opens in your browser, normally at http://localhost:8501.

## 6. Suggested test
1. Create a sample job, e.g. Junior Python Developer.
2. Required skills: Python, SQL, Django.
3. Minimum experience: 1.
4. Upload a text-based PDF CV.
5. Inspect extracted profile, score, explanation and fairness report.
6. Add recruiter-available interview slots.
7. Review and approve the proposed invitation.
8. Confirm the recipient and click Send approved invitation via Gmail.

## 7. Notes and known limitations
- Scanned/image-only PDFs need OCR; this starter project reports when no selectable text exists.
- Name and email are retained for recruiter communication but are not passed to the AI scoring agent.
- The anonymizer uses simple pattern-based cleaning. It is not a guaranteed de-identification system; review and improve it before using real CVs.
- University/institution names are removed from the AI input. The fairness test verifies that the scoring function is invariant to identity changes because it receives the same anonymized profile.
- The score is a transparent demonstration rubric (70% required-skill match, 30% experience match), not a scientifically validated predictor of job performance.
- The Gmail integration sends a basic invitation. Configure a real job title and customize the invitation template before any real use.
- Do not use real candidate data without appropriate notice, consent, access controls, retention rules and organizational/legal review.

