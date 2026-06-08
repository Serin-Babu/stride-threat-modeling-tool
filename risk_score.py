def calculate_risk_score(findings):
    """
    Calculate overall risk score based on findings.
    """

    score = 0

    high_count = 0
    medium_count = 0
    low_count = 0

    for finding in findings:

        severity = finding["severity"]

        if severity == "High":
            score += 5
            high_count += 1

        elif severity == "Medium":
            score += 3
            medium_count += 1

        elif severity == "Low":
            score += 1
            low_count += 1

    if score >= 40:
        risk_level = "High"

    elif score >= 20:
        risk_level = "Medium"

    else:
        risk_level = "Low"

    return {
        "total_score": score,
        "risk_level": risk_level,
        "high_findings": high_count,
        "medium_findings": medium_count,
        "low_findings": low_count
    }