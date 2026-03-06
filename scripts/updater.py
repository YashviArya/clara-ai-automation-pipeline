def update_memo(memo, text):

    text = text.lower()

    if "mon-sat" in text:
        memo["business_hours"] = "Mon-Sat"

    if "technician" in text:
        memo["emergency_routing_rules"] = "direct technician transfer"

    if "servicetrade" in text:
        memo["integration_constraints"].append(
            "never create sprinkler jobs in ServiceTrade"
        )

    return memo