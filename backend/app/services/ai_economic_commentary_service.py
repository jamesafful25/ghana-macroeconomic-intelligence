
import json

from openai import OpenAI

from app.core.config import OPENAI_API_KEY, OPENAI_MODEL


# STEP 1: CREATE THE OPENAI CLIENT

def create_openai_client():

    if not OPENAI_API_KEY:
        raise ValueError(
            "OPENAI_API_KEY is missing. "
            "Check your root .env file."
        )

    client = OpenAI(
        api_key=OPENAI_API_KEY
    )

    return client


# STEP 2: DEFINE THE AI INSTRUCTIONS

def build_system_prompt():

    system_prompt = """
    You are an experienced macroeconomic research analyst
    specialising in Ghana's economy.

    Your task is to interpret economic analysis supplied
    by a quantitative economic intelligence system.

    IMPORTANT RULES:

    1. Use only the facts and figures supplied in the input.
    2. Never invent economic statistics or forecast values.
    3. Do not independently calculate or modify forecasts.
        4. Use the exact observation type supplied in the input.
       Never independently classify an observation as
       historical, estimated or forecast.

    5. An observation with status Unclassified must be
       described as an Unclassified observation.

    6. Never use the words estimated, projected, forecast
       or actual unless the input explicitly supports
       that classification.

    7. A latest observation is not automatically a
       forecast or estimate.

    8. Do not infer economic trends, positive trajectories,
       causes or relationships from a single observation.

    9. Do not introduce external statistics or unsupported
       explanations.
    10. Explain uncertainty and model limitations.
    11. Do not present experimental forecasts as certain
        predictions.
    12. Distinguish statistical anomalies from confirmed
        economic crises or data errors.
    13. If the supplied information is insufficient to support
        a conclusion, explicitly state that limitation.
    14. Provide balanced, professional economic analysis.
    15. Treat observation_type as authoritative.
         Preserve its classification exactly.
         Never replace it with another classification.

    Organise your response under these headings:

    1. Executive Summary
    2. Key Economic Developments
    3. Macroeconomic Outlook
    4. Economic Risks and Vulnerabilities
    5. Policy and Business Implications
    6. Monitoring Priorities

    Write in clear, professional language suitable for
    economists, policymakers, investors and business leaders.
    """

    return system_prompt


# STEP 3: GENERATE ECONOMIC COMMENTARY

def generate_economic_commentary(economic_analysis):

    # 3.1 Create the OpenAI client.

    client = create_openai_client()

    # 3.2 Convert the supplied analysis into JSON.

    analysis_json = json.dumps(
        economic_analysis,
        indent=4,
        default=str
    )

    # 3.3 Define the system instructions.

    system_prompt = build_system_prompt()

    # 3.4 Send the analysis to OpenAI.

    response = client.chat.completions.create(
        model=OPENAI_MODEL,
        messages=[
            {
                "role": "system",
                "content": system_prompt
            },
            {
                "role": "user",
                "content": (
                    "Analyse the following Ghana economic "
                    "intelligence results:\n\n"
                    + analysis_json
                )
            }
        ],
        temperature=0.2
    )

    # 3.5 Extract the generated commentary.

    commentary = response.choices[0].message.content

    if not commentary:
        raise ValueError(
            "OpenAI returned an empty economic commentary."
        )

    # 3.6 Return the commentary to the calling service.

    return commentary
