def enforce_security_policy(
    assessment
):

    if assessment.risk_level in [
        "high",
        "critical"
    ]:

        return False

    return True