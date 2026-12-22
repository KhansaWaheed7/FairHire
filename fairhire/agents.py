from crewai import Agent, Task, Crew, Process, LLM
from .config import GEMINI_API_KEY, GEMINI_MODEL, validate_api_key
from .schemas import CandidateProfile, ScreeningExplanation, FairnessExplanation, ScheduleExplanation

def get_llm():
    validate_api_key()
    return LLM(model=GEMINI_MODEL, api_key=GEMINI_API_KEY, temperature=0.1)

def run_extraction(anonymized_text):
    llm = get_llm()
    agent = Agent(
        role="CV Information Extraction Specialist",
        goal="Extract only factual, job-relevant information from an anonymized CV.",
        backstory="You are careful, accurate and never invent missing qualifications.",
        llm=llm, verbose=False
    )
    task = Task(
        description=(
            "Extract the CV into the required structured schema. "
            "Do not infer age, gender, race, religion, disability or other protected traits. "
            "Do not guess missing experience. Use zero if years are not stated. "
            "CV TEXT:\n{cv_text}"
        ),
        expected_output="A validated structured candidate profile.",
        agent=agent,
        output_pydantic=CandidateProfile
    )
    result = Crew(agents=[agent], tasks=[task], process=Process.sequential, verbose=False).kickoff(
        inputs={"cv_text": anonymized_text}
    )
    if result.pydantic:
        return result.pydantic.model_dump()
    raise RuntimeError("The extraction agent did not return valid structured output.")

def run_screening_explanation(profile, job_title, required_skills, min_experience, score):
    llm = get_llm()
    agent = Agent(
        role="Job-Relevance Screening Analyst",
        goal="Explain how documented job-related qualifications match the job criteria.",
        backstory="You assess evidence consistently and never use protected or proxy attributes.",
        llm=llm, verbose=False
    )
    task = Task(
        description=(
            "Explain this already-calculated score. Do not change the score. "
            "Use only skills and experience. Do not consider names, gender, age, contact details, "
            "university/institution prestige, photographs or other protected/proxy attributes. "
            "Job: {job_title}. Required skills: {skills}. Minimum experience: {minimum} years. "
            "Candidate profile: {profile}. Score: {score}/100. "
            "Return strengths, gaps and a concise evidence-based explanation."
        ),
        expected_output="Structured strengths, gaps and explanation.",
        agent=agent,
        output_pydantic=ScreeningExplanation
    )
    result = Crew(agents=[agent], tasks=[task], process=Process.sequential, verbose=False).kickoff(
        inputs={
            "job_title": job_title, "skills": ", ".join(required_skills),
            "minimum": min_experience, "profile": str(profile), "score": score
        }
    )
    if result.pydantic:
        return result.pydantic.model_dump()
    return {"strengths": [], "gaps": [], "explanation": str(result.raw)}

def run_fairness_audit(test_results):
    llm = get_llm()
    agent = Agent(
        role="Fairness Audit Analyst",
        goal="Interpret controlled counterfactual test results honestly and identify limitations.",
        backstory="You never claim that a small test proves a system is unbiased.",
        llm=llm, verbose=False
    )
    task = Task(
        description=(
            "Review these counterfactual test results: {results}. "
            "Explain what score changes were observed, what they may indicate, and limitations. "
            "Do not claim proof of fairness. Return findings, limitations and conclusion."
        ),
        expected_output="A structured fairness audit summary.",
        agent=agent,
        output_pydantic=FairnessExplanation
    )
    result = Crew(agents=[agent], tasks=[task], process=Process.sequential, verbose=False).kickoff(
        inputs={"results": str(test_results)}
    )
    if result.pydantic:
        return result.pydantic.model_dump()
    return {"findings": [], "limitations": ["Could not generate narrative."], "conclusion": str(result.raw)}

def run_scheduler_explanation(candidate_code, available_slots):
    llm = get_llm()
    agent = Agent(
        role="Interview Scheduling Assistant",
        goal="Recommend an available interview slot without inventing availability.",
        backstory="You only select from the exact slots supplied by the recruiter.",
        llm=llm, verbose=False
    )
    task = Task(
        description=(
            "Candidate {candidate_code}. Available slots: {slots}. "
            "Recommend one exact slot from the list and explain briefly. "
            "If the list is empty, say no slot is available."
        ),
        expected_output="A scheduling recommendation.",
        agent=agent,
        output_pydantic=ScheduleExplanation
    )
    result = Crew(agents=[agent], tasks=[task], process=Process.sequential, verbose=False).kickoff(
        inputs={"candidate_code": candidate_code, "slots": ", ".join(available_slots)}
    )
    if result.pydantic:
        return result.pydantic.model_dump()
    return {"recommendation": "", "reason": str(result.raw)}
