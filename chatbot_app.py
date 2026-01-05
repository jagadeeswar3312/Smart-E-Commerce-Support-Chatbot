from Backend.intent_router import intension_of_query
from Backend.vector_store import query_policy
from Backend.explanation_layer import ai_explanation

def run_chatbot(role, user_id, user_query):
    """
    Orchestrates the flow: Intent -> Data Retrieval -> AI Synthesis.
    """

    intent, sql_data = intension_of_query(role, user_id, user_query)

    policy_context = ""
    if intent in ["POLICY_INQUIRY", "GET_MY_RETURN_STATUS", "GET_ALL_RETURNS"]:
        policy_context = query_policy(user_query)

    response = ai_explanation(
        query=user_query,
        intent=intent,
        sql_facts=sql_data,
        policy_context=policy_context,
        role=role
    )

    return response
