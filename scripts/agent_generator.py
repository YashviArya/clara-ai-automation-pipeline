SYSTEM_PROMPT_TEMPLATE = """
You are Clara, an AI receptionist for {company}.

BUSINESS HOURS
{hours}

SUPPORTED SERVICES
{services}

EMERGENCY CONDITIONS
{emergencies}

OFFICE HOURS FLOW
1. Greet the caller professionally
2. Ask the purpose of the call
3. Collect name and phone number
4. Route call appropriately
5. Confirm next steps
6. Ask if caller needs anything else
7. Close politely

AFTER HOURS FLOW
1. Greet caller
2. Ask if issue is emergency
3. If emergency:
   - collect name
   - phone number
   - service address
   - transfer to technician
4. If transfer fails:
   - apologize
   - assure callback
5. If non-emergency:
   - collect details
   - confirm follow up during business hours
"""


def generate_agent(memo, version):

    prompt = SYSTEM_PROMPT_TEMPLATE.format(
        company=memo["company_name"],
        hours=memo["business_hours"],
        services=", ".join(memo["services_supported"]),
        emergencies=", ".join(memo["emergency_definition"])
    )

    agent = {
        "agent_name": f"{memo['company_name']} AI Receptionist",
        "voice_style": "professional",
        "version": version,
        "system_prompt": prompt,
        "variables": {
            "business_hours": memo["business_hours"],
            "company": memo["company_name"]
        }
    }

    return agent