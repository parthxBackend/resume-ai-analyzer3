
def build_complete_report(result):
    jm = result["job_matching"]
    gaps = result.get("skill_gap_analysis", {})

    # Support both matching-engine output structures.
    sections = jm.get("sections", jm)

    required = sections.get("required", {})
    preferred = sections.get("preferred", {})
    soft = sections.get("soft", {})

    def get_missing(category):
        return gaps.get(category, {}).get(
            "missing_skills",
            [
                item["skill"]
                for item in sections.get(category, {}).get("skills", [])
                if item.get("status") == "MISSING"
            ]
        )

    def get_verification(category):
        return gaps.get(category, {}).get(
            "skills_needing_verification",
            [
                item["skill"]
                for item in sections.get(category, {}).get("skills", [])
                if item.get("status") == "NEEDS VERIFICATION"
            ]
        )

    report = {
        "report_id": result.get("report_id", "pending"),
        "ai_detection": result.get("ai_detection", {}),

        "job_description_analysis": {
            "total_skills": len(jm.get("job_skills", [])),
            "required": required.get("total", 0),
            "preferred": preferred.get("total", 0),
            "soft": soft.get("total", 0)
        },

        "skill_matching": {
            "overall_match_percentage": jm.get("overall_match", 0),
            "required_match_percentage": required.get("coverage", 0),
            "preferred_match_percentage": preferred.get("coverage", 0),
            "soft_match_percentage": soft.get("coverage", 0)
        },

        "matched_skills": jm.get("matched_skills", []),

        "missing_skills": {
            category: get_missing(category)
            for category in ["required", "preferred", "soft"]
        },

        "skills_needing_verification": {
            category: get_verification(category)
            for category in ["required", "preferred", "soft"]
        },

        "additional_resume_skills": jm.get("additional_skills", []),

        "skill_evidence": {
            category: sections.get(category, {}).get("skills", [])
            for category in ["required", "preferred", "soft"]
        },

        "candidate_suitability": result.get("candidate_suitability", {}),
        "disclaimer": result.get("disclaimer")
    }

    return report
