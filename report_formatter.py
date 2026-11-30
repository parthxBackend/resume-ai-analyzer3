
def build_complete_report(result):
    jm = result["job_matching"]
    sections = jm["sections"]
    gaps = result["skill_gap_analysis"]

    report = {
        "report_id": result["report_id"],

        "ai_detection": result.get("ai_detection", {}),

        "job_description_analysis": {
            "total_skills": len(jm.get("job_skills", [])),
            "required": sections["required"]["total"],
            "preferred": sections["preferred"]["total"],
            "soft": sections["soft"]["total"]
        },

        "skill_matching": {
            "overall_match_percentage": jm["overall_match"],
            "required_match_percentage": sections["required"]["coverage"],
            "preferred_match_percentage": sections["preferred"]["coverage"],
            "soft_match_percentage": sections["soft"]["coverage"]
        },

        "matched_skills": jm.get("matched_skills", []),

        "missing_skills": {
            category: details["missing_skills"]
            for category, details in gaps.items()
        },

        "skills_needing_verification": {
            category: details["skills_needing_verification"]
            for category, details in gaps.items()
        },

        "additional_resume_skills": jm.get("additional_skills", []),

        "skill_evidence": {
            category: sections[category]["skills"]
            for category in ["required", "preferred", "soft"]
        },

        "candidate_suitability": result["candidate_suitability"],

        "disclaimer": result.get("disclaimer")
    }

    return report
