import json
import os
import openai
from dotenv import load_dotenv
from database import queries

load_dotenv()
openai.api_key = os.getenv("OPENAI_API_KEY")


def intension_of_query(role, user_id, user_query):
    """
    Uses OpenAI to detect user intent and map it to backend actions.
    """

    system_prompt = f"""
    You are an Intent Router for an e-commerce platform.
    The user is a {role} with ID {user_id}.

    Select ONE intent:
    1. GET_MY_ORDERS
    2. GET_MY_RETURN_STATUS
    3. GET_PENDING_ORDERS
    4. GET_ALL_RETURNS
    5. POLICY_INQUIRY
    6. UNKNOWN

    Respond ONLY in JSON:
    {{"intent": "INTENT_NAME"}}
    """

    try:
        response = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_query}
            ],
            temperature=0
        )

        ai_data = json.loads(response.choices[0].message.content)
        intent = ai_data.get("intent")

        if intent == "GET_MY_ORDERS":
            return intent, queries.get_orders_by_user(user_id)

        elif intent == "GET_MY_RETURN_STATUS":
            return intent, queries.get_returned_orders_by_user(user_id)

        elif intent == "GET_PENDING_ORDERS" and role == "manager":
            return intent, queries.get_pending_orders()

        elif intent == "GET_ALL_RETURNS" and role == "manager":
            return intent, queries.get_all_returned_orders()

        elif intent == "POLICY_INQUIRY":
            return "POLICY_INQUIRY", None

        else:
            return "UNKNOWN", None

    except Exception as e:
        print(f"Error in Intent Routing: {e}")
        return "ERROR", None
