import json
import uuid
import streamlit as st
from fairhire import ui
from fairhire.database import (
    init_db, save_job, get_jobs, save_candidate, get_candidates,
    get_candidate, save_interview, get_interviews, approve_interview,
    mark_email_sent, delete_candidate
)
from fairhire.cv_parser import extract_pdf_text, extract_contact_details, anonymize_cv_text
from fairhire.agents import (
    run_extraction, run_screening_explanation, run_fairness_audit,
    run_scheduler_explanation
)
from fairhire.scoring import calculate_score
from fairhire.fairness import run_counterfactual_tests
from fairhire.gmail_service import send_interview_email

st.set_page_config(page_title="FairHire", page_icon="⚖️", layout="wide")
init_db()
ui.inject_theme()
ui.hero()
ui.notice(
    "FairHire supports your decisions; it doesn't make them. "
    "Review the evidence for each candidate and approve every interview email yourself.",
    "lock",
)

tabs = st.tabs([
    ":material/dashboard: Dashboard",
    ":material/work: Create job",
    ":material/upload_file: Screen CVs",
    ":material/verified_user: Candidates & fairness",
    ":material/event: Scheduling",
    ":material/mark_email_read: Approvals",
])


# ── Dashboard ───────────────────────────────────────────────────────────────────
with tabs[0]:
    jobs = get_jobs()
    candidates = get_candidates()
    interviews = get_interviews()
    job_titles = {j["id"]: j["title"] for j in jobs}
    pending = [i for i in interviews if not i["approved"]]

    ui.section("Dashboard", "Where your hiring pipeline stands right now.", "dashboard")
    ui.stats([
        ("Open jobs", len(jobs), "briefcase"),
        ("CVs processed", len(candidates), "file"),
        ("Interview requests", len(interviews), "calendar"),
        ("Awaiting your approval", len(pending), "user-check"),
    ])

    left, right = st.columns([3, 2], gap="large")
    with left:
        ui.h3("Recent candidates", "users")
        if candidates:
            ui.render("".join(
                ui.candidate_row(
                    c["candidate_code"], c["candidate_name"],
                    job_titles.get(c["job_id"], "Unknown job"), c["score"], c["status"]
                ) for c in candidates[:8]
            ))
            if len(candidates) > 8:
                st.caption(f"Showing 8 of {len(candidates)}. Open Candidates & fairness to see everyone.")
        else:
            ui.empty("inbox", "No candidates yet", "Create a job, then upload CVs in Screen CVs.")
    with right:
        ui.h3("Needs your approval", "clock")
        if pending:
            ui.render("".join(
                f'<div class="fh-row"><div class="fh-score lo">{ui.icon("calendar", 22)}</div>'
                f'<div class="who"><b>{ui.e(i["candidate_code"])}</b>'
                f'<span>{ui.e(i["proposed_slot"])}</span></div></div>'
                for i in pending[:6]
            ))
            st.caption("Review and send these in the Approvals tab.")
        else:
            ui.empty("check", "All caught up", "No interview invitations are waiting for approval.")

# ── Create job ──────────────────────────────────────────────────────────────────
with tabs[1]:
    ui.section("Create a job", "Describe the role and the skills it needs. Candidates are scored against this.", "briefcase")
    with st.form("job_form"):
        c1, c2 = st.columns([3, 1])
        title = c1.text_input("Job title", placeholder="Backend Developer")
        min_exp = c2.number_input("Minimum experience (years)", min_value=0.0, max_value=50.0, value=1.0, step=0.5)
        description = st.text_area("Job description", height=150, placeholder="What will this person work on, and what should they already know?")
        skills_text = st.text_input("Required skills (comma-separated)", placeholder="Python, Django, PostgreSQL")
        submitted = st.form_submit_button("Save job", type="primary", icon=":material/check:")
        if submitted:
            if not title.strip() or not description.strip():
                st.error("Enter both a job title and a job description.")
            else:
                skills = [x.strip() for x in skills_text.split(",") if x.strip()]
                job_id = save_job(title.strip(), description.strip(), skills, min_exp)
                st.success(f"Job saved. Job ID: {job_id}")
                if skills:
                    ui.render(ui.plain_chips(skills, "solid"))

# ── Upload & screen ─────────────────────────────────────────────────────────────
with tabs[2]:
    ui.section("Screen CVs", "Upload CVs and let the agents extract, score and audit each one.", "upload")
    jobs = get_jobs()
    if not jobs:
        ui.empty("briefcase", "Create a job first", "Add a job in the Create job tab so CVs have something to be scored against.")
    else:
        job_options = {f'{j["title"]} (ID {j["id"]})': j for j in jobs}
        selected_label = st.selectbox("Job to screen for", list(job_options.keys()))
        selected_job = job_options[selected_label]
        _req = json.loads(selected_job["required_skills"])
        ui.render(
            f'<div class="fh-card tight" style="margin:6px 0 16px"><div class="fh-chips" style="align-items:center">'
            f'<span class="fh-pill solid">{ui.icon("clock", 13, 2.2)}{selected_job["min_experience"]:g}+ years</span>'
            + "".join(f'<span class="fh-pill line">{ui.e(s)}</span>' for s in _req)
            + "</div></div>"
        )
        uploads = st.file_uploader("Drop text-based PDF CVs here, or browse", type=["pdf"], accept_multiple_files=True)
        if st.button("Process uploaded CVs", type="primary", disabled=not uploads, icon=":material/play_arrow:"):
            for upload in uploads:
                try:
                    with st.status(f"Processing {upload.name}...", expanded=True) as status:
                        raw_text = extract_pdf_text(upload)
                        candidate_name, candidate_email = extract_contact_details(raw_text)
                        safe_text = anonymize_cv_text(raw_text)
                        st.write("1. Personal identifiers removed before AI extraction and scoring.")
                        profile = run_extraction(safe_text)
                        st.write("2. CV Extraction Agent completed structured extraction.")
                        required_skills = json.loads(selected_job["required_skills"])
                        score, score_details = calculate_score(
                            profile, required_skills, selected_job["min_experience"]
                        )
                        explanation = run_screening_explanation(
                            profile, selected_job["title"], required_skills,
                            selected_job["min_experience"], score
                        )
                        st.write("3. Screening Agent completed evidence-based explanation.")
                        fairness = run_counterfactual_tests(
                            raw_text, profile, required_skills, selected_job["min_experience"]
                        )
                        fairness["agent_review"] = run_fairness_audit(fairness)
                        st.write("4. Fairness Agent reviewed counterfactual results.")
                        code = "FH-" + uuid.uuid4().hex[:8].upper()
                        candidate_id = save_candidate({
                            "candidate_code": code, "job_id": selected_job["id"],
                            "original_filename": upload.name, "candidate_name": candidate_name,
                            "candidate_email": candidate_email, "profile": profile,
                            "score": score, "explanation": {
                                **explanation, "score_details": score_details
                            }, "fairness": fairness
                        })
                        status.update(label=f"{upload.name} processed successfully", state="complete")
                        st.success(f"Saved candidate {code} (record {candidate_id}).")
                except Exception as exc:
                    st.error(f"Could not process {upload.name}: {exc}")

# ── Candidates & fairness ───────────────────────────────────────────────────────
with tabs[3]:
    ui.section("Candidates & fairness", "Evidence behind each score, and how it held up under bias checks.", "shield")
    candidates = get_candidates()
    jobs_by_id = {j["id"]: j for j in get_jobs()}
    if not candidates:
        ui.empty("users", "No candidates available", "Process some CVs in Screen CVs and they will appear here.")
    else:
        candidate_map = {f'{c["candidate_code"]} – {c["candidate_name"]} – {c["score"]}/100': c for c in candidates}
        selected = st.selectbox("Choose a candidate", list(candidate_map.keys()))
        c = candidate_map[selected]
        profile = json.loads(c["profile_json"])
        explanation = json.loads(c["explanation_json"])
        fairness = json.loads(c["fairness_json"] or "{}")
        job = jobs_by_id.get(c["job_id"])
        job_title = job["title"] if job else "Unknown job"
        required = json.loads(job["required_skills"]) if job else []
        details = explanation.get("score_details", {})
        weights = details.get("weights", {"skills": 70, "experience": 30})
        score = float(c["score"])

        # ── Delete candidate (with confirmation) ────────────────────────────
        with st.expander("Danger zone: delete this candidate"):
            st.caption(
                "This permanently removes the candidate record, their screening "
                "explanation, fairness report, and any interview proposals."
            )
            confirm_delete = st.checkbox(
                "I understand this action cannot be undone.",
                key=f"confirm_delete_{c['id']}"
            )
            if st.button(
                "Delete Candidate",
                key=f"delete_{c['id']}",
                disabled=not confirm_delete,
                icon=":material/delete:",
            ):
                deleted = delete_candidate(c["id"])
                if deleted:
                    st.success("Candidate deleted successfully.")
                    st.rerun()
                else:
                    st.error("Candidate not found.")

        # Summary card: score ring + rubric meters
        ui.render(
            f'<div class="fh-card"><div class="fh-detail">{ui.ring(score)}<div>'
            f'<div class="fh-meta"><span class="fh-pill solid">{ui.e(ui.band_label(score))}</span>'
            f'<span class="fh-pill line">{ui.e(c["candidate_code"])}</span>'
            f'<span class="fh-pill soft">{ui.icon("briefcase", 13, 2.2)}{ui.e(job_title)}</span></div>'
            + ui.meter("Required skills", details.get("skill_match_percent", 0), weights.get("skills", 70), "#101820")
            + ui.meter("Experience", details.get("experience_match_percent", 0), weights.get("experience", 30), "#6C7F92")
            + "</div></div></div>"
        )

        left, right = st.columns(2, gap="large")
        with left:
            exp_years = profile.get("experience_years", 0)
            ui.h3("Extracted profile", "file")
            ui.render(
                '<div class="fh-card">'
                '<div class="fh-sub" style="margin-top:0">Skills against the job</div>'
                + ui.skill_chips(profile.get("skills", []), required)
                + '<div class="fh-facts">'
                + ui.fact("Experience", f"{exp_years:g} year" + ("" if exp_years == 1 else "s"))
                + ui.fact("Education", profile.get("education_level", "Not stated"))
                + ui.fact("Degree field", profile.get("degree_field", "Not stated"))
                + "</div>"
                + '<div class="fh-sub" style="margin-top:4px">Projects</div>'
                + ui.bullet_list(profile.get("projects", []), "dot")
                + ("" if not profile.get("certifications") else
                   '<div class="fh-sub">Certifications</div>' + ui.plain_chips(profile.get("certifications"), "soft"))
                + "</div>"
            )
        with right:
            ui.h3("Screening explanation", "bars")
            ui.render(
                '<div class="fh-card">'
                f'<div class="fh-prose">{ui.e(explanation.get("explanation", "No explanation available."))}</div>'
                '<div class="fh-sub">Strengths</div>' + ui.bullet_list(explanation.get("strengths", []), "ok")
                + '<div class="fh-sub">Gaps</div>' + ui.bullet_list(explanation.get("gaps", []), "gap")
                + "</div>"
            )

        ui.h3("Fairness test results", "shield")
        if fairness.get("tests"):
            ui.render('<div class="fh-fair">' + "".join(ui.fairness_card(t) for t in fairness["tests"]) + "</div>")
            audit = fairness.get("agent_review", {})
            if audit.get("conclusion"):
                ui.render(
                    f'<div class="fh-verdict">{ui.icon("shield", 22)}<div><b>Fairness agent conclusion</b>'
                    f'<p>{ui.e(audit["conclusion"])}</p></div></div>'
                )
            f_col, l_col = st.columns(2, gap="large")
            with f_col:
                ui.render('<div class="fh-card tight"><div class="fh-sub" style="margin-top:0">Findings</div>'
                          + ui.bullet_list(audit.get("findings", []), "dot") + "</div>")
            with l_col:
                ui.render('<div class="fh-card tight"><div class="fh-sub" style="margin-top:0">Limitations</div>'
                          + ui.bullet_list(audit.get("limitations", []), "gap") + "</div>")
            if fairness.get("note"):
                ui.render(f'<div class="fh-note">{ui.e(fairness["note"])}</div>')
        else:
            ui.empty("shield", "No fairness report", "This candidate was processed without a fairness report.")

# ── Interview scheduling ────────────────────────────────────────────────────────
with tabs[4]:
    ui.section("Interview scheduling", "Give the agent your open slots. It will only pick from those.", "calendar")
    candidates = get_candidates()
    if not candidates:
        ui.empty("users", "No candidates to schedule", "Process candidates first, then come back to propose a slot.")
    else:
        candidate_map = {f'{c["candidate_code"]} – {c["candidate_name"]}': c for c in candidates}
        chosen = st.selectbox("Candidate", list(candidate_map.keys()))
        chosen_candidate = candidate_map[chosen]
        slots_text = st.text_area(
            "Your available slots (one per line)",
            placeholder="Monday 15 December, 10:00 AM\nMonday 15 December, 2:00 PM"
        )
        if st.button("Ask the Scheduling Agent to propose a slot", icon=":material/event_available:"):
            slots = [x.strip() for x in slots_text.splitlines() if x.strip()]
            if not slots:
                st.error("Enter at least one available slot.")
            else:
                try:
                    suggestion = run_scheduler_explanation(chosen_candidate["candidate_code"], slots)
                    recommended = suggestion.get("recommendation", "").strip()
                    if recommended not in slots:
                        recommended = slots[0]
                        st.warning("The agent did not return an exact supplied slot. The first supplied slot is shown as a fallback.")
                    st.session_state["fairhire_recommendation"] = {
                        "candidate_id": chosen_candidate["id"],
                        "candidate_code": chosen_candidate["candidate_code"],
                        "slot": recommended,
                        "reason": suggestion.get("reason", "")
                    }
                except Exception as exc:
                    st.error(f"Scheduling agent error: {exc}")
        recommendation = st.session_state.get("fairhire_recommendation")
        if recommendation:
            ui.render(
                f'<div class="fh-slot"><div class="badge">{ui.icon("calendar", 22)}</div><div>'
                f'<small>Proposed for {ui.e(recommendation["candidate_code"])}</small>'
                f'<b>{ui.e(recommendation["slot"])}</b>'
                f'<p>{ui.e(recommendation.get("reason", ""))}</p></div></div>'
            )
            if st.button("Save this slot for approval", key="save_slot", type="primary", icon=":material/bookmark_added:"):
                save_interview(recommendation["candidate_id"], recommendation["slot"])
                st.session_state.pop("fairhire_recommendation", None)
                st.success("Slot saved. You can approve it in the Approvals tab.")
                st.rerun()
    st.caption("Slots are suggestions only. Confirm availability with the candidate before treating an interview as booked.")

# ── Email approvals ─────────────────────────────────────────────────────────────
with tabs[5]:
    ui.section("Approvals", "Review each invitation. Nothing is emailed until you approve and confirm.", "mail")
    st.warning("Only click Send after reviewing the candidate, recipient address and proposed slot.")
    interviews = get_interviews()
    if not interviews:
        ui.empty("mail", "No interview proposals yet", "Propose a slot in the Scheduling tab and it will appear here.")
    else:
        for interview in interviews:
            with st.container(border=True):
                recipient = interview["candidate_email"] or "Missing email"
                ui.render(
                    f'<div class="fh-iv-head"><div><b>{ui.e(interview["candidate_code"])} · {ui.e(interview["candidate_name"] or "Name not found")}</b>'
                    f'<span>{ui.e(interview["job_title"])}</span></div>'
                    f'{ui.steps(bool(interview["approved"]), bool(interview["email_sent"]))}</div>'
                    '<div class="fh-kv">'
                    + ui.fact("Recipient", recipient)
                    + ui.fact("Proposed slot", interview["proposed_slot"])
                    + ui.fact("Status", "Sent" if interview["email_sent"] else "Approved, not sent" if interview["approved"] else "Pending approval")
                    + "</div>"
                )
                if not interview["approved"]:
                    if st.button("Approve invitation", key=f'approve_{interview["id"]}', type="primary", icon=":material/task_alt:"):
                        approve_interview(interview["id"])
                        st.success("Approval recorded. You may now send the invitation.")
                        st.rerun()
                elif not interview["email_sent"]:
                    confirm = st.checkbox(
                        "I reviewed this invitation and authorize sending this email.",
                        key=f'confirm_{interview["id"]}'
                    )
                    if st.button("Send approved invitation via Gmail", key=f'send_{interview["id"]}', disabled=not confirm, type="primary", icon=":material/send:"):
                        try:
                            gmail_result = send_interview_email(
                                interview["candidate_email"], interview["candidate_name"],
                                interview["job_title"], interview["proposed_slot"]
                            )
                            mark_email_sent(interview["id"])
                            st.success(f"Email sent. Gmail message ID: {gmail_result.get('id', 'sent')}")
                            st.rerun()
                        except Exception as exc:
                            st.error(f"Email could not be sent: {exc}")