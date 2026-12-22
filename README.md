# FairHire – AI Recruitment Decision-Support Prototype

FairHire demonstrates a multi-agent recruitment workflow:
1. CV Extraction Agent – extracts structured, job-related information.
2. Screening Agent – explains a transparent skills/experience score.
3. Fairness Agent – reviews controlled counterfactual invariance tests.
4. Scheduling Agent – proposes only recruiter-provided interview slots.
5. Human-in-the-loop – recruiter approval is required before Gmail sends an invitation.

**Important:** This is an educational prototype, not a validated hiring assessment tool. It must not make autonomous hiring/rejection decisions. Human review is mandatory. The fairness checks create synthetic name, gender-indicator and university variations, run them through the anonymization step, and compare the resulting model inputs. They are limited pipeline tests and do not prove absence of bias.

## 1. Requirements
- Windows 10/11
- Python 3.12
- VS Code
- Gemini API key
- Google Cloud OAuth Desktop App credentials for real Gmail sending

## 2. Open the project
Extract the ZIP. In VS Code choose File > Open Folder and select `FairHire`.

Open Terminal in VS Code and run:

```powershell
py -3.12 -m venv .venv
.venv\Scripts\activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```

If `py -3.12` is not found, install Python 3.12 from python.org and enable the Python Launcher.

## 3. Configure Gemini
1. Copy `.env.example` and rename the copy to `.env`.
2. Open `.env`.
3. Replace the placeholder with your Gemini API key:

```env
GEMINI_API_KEY=your_real_key
GEMINI_MODEL=gemini/gemini-2.5-flash
```

Keep `.env` private. Never upload it to GitHub or share it.

## 4. Configure Gmail API (real sending)
1. Open https://console.cloud.google.com/ and sign in with the Gmail account that will send invitations.
2. Create a Google Cloud project.
3. Open APIs & Services > Library and enable **Gmail API**.
4. Open Google Auth Platform / OAuth consent screen and configure the app. For a personal test project, choose External if required and add your Gmail account as a test user while the app is in Testing.
5. Open APIs & Services > Credentials > Create Credentials > OAuth client ID.
6. Choose **Desktop app**.
7. Download the JSON file.
8. Rename it to `credentials.json` and put it in the FairHire project root, beside `app.py`.
9. Do not share or commit `credentials.json` or `token.json`.

The first time you send an approved email, a browser window will open. Sign in to the sending Gmail account and grant the Gmail send permission. FairHire stores the local token in `token.json` for later runs.

Google may show an unverified-app warning while your OAuth app is in testing. Only authorize your own test account. Do not publish this prototype for public use without completing Google's applicable verification and security requirements.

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

## 8. Interface and theme
The UI is styled in `fairhire/ui.py` (colour tokens, fonts, icons and reusable components) and `.streamlit/config.toml` (base theme).
- **Palette:** one slate-blue hue at different lightness levels (ink, deep, slate, steel, mist, fog, haze). Edit the `:root` variables at the top of `CSS` in `ui.py` to re-theme the whole app.
- **Fonts:** Bricolage Grotesque (headings) and Instrument Sans (body), loaded from Google Fonts. They fall back to system fonts when offline.
- **Icons:** inline SVG for custom components and Streamlit's built-in Material icons for tabs and buttons.
- Status is always shown with an icon and a label as well as tone, so it stays readable without colour.
