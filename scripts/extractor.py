import re

def extract_company(text):

    match = re.search(r"(.*?) (fire protection|hvac|electrical)", text.lower())
    if match:
        return match.group(0).title()

    return None


def extract_services(text):

    services = []

    keywords = [
        "sprinkler",
        "inspection",
        "fire alarm",
        "extinguisher",
        "hvac"
    ]

    for k in keywords:
        if k in text.lower():
            services.append(k)

    return list(set(services))


def extract_emergencies(text):

    emergencies = []

    patterns = [
        "sprinkler leak",
        "fire alarm",
        "water leak",
        "alarm triggered"
    ]

    for p in patterns:
        if p in text.lower():
            emergencies.append(p)

    return emergencies


def extract_business_hours(text):

    if re.search(r"(mon|monday).*(fri|friday)", text.lower()):
        return "Mon-Fri"

    if re.search(r"(mon|monday).*(sat|saturday)", text.lower()):
        return "Mon-Sat"

    return None


def extract_account_info(text):

    memo = {
        "account_id": "",
        "company_name": extract_company(text),
        "business_hours": extract_business_hours(text),
        "office_address": None,
        "services_supported": extract_services(text),
        "emergency_definition": extract_emergencies(text),
        "emergency_routing_rules": None,
        "non_emergency_routing_rules": None,
        "call_transfer_rules": None,
        "integration_constraints": [],
        "after_hours_flow_summary": None,
        "office_hours_flow_summary": None,
        "questions_or_unknowns": [],
        "notes": ""
    }

    memo["office_hours_flow_summary"] = "Collect caller info and route to technician"
    memo["after_hours_flow_summary"] = "Confirm emergency and attempt technician transfer"

    return memo