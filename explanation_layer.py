import openai

def ai_explanation(query, intent, sql_facts, policy_context, role):
    """
    Combines SQL facts and Policy documents into a natural language response.
    """

    system_prompt = f"""
    You are a professional e-commerce assistant.
    Your goal is to answer the user's question accurately using ONLY the provided context.

    RULES:
    1. If SQL_FACTS are provided, use them as the primary truth.
    2. If POLICY_CONTEXT is provided, use it to explain rules.
    3. If information is missing, say you don't have it.
    4. Never mention SQL or Database.
    5. Role: {role}
    """

    user_context = f"""
    USER QUESTION: {query}
    INTENT: {intent}

    SQL FACTS:
    {sql_facts if sql_facts else "No data"}

    POLICY CONTEXT:
    {policy_context if policy_context else "No policy"}
    """

    try:
        response = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_context}
            ],
            temperature=0.7
        )
        return response.choices[0].message.content

    except Exception as e:
        return f"I'm having trouble formulating a response. (Error: {e})"
