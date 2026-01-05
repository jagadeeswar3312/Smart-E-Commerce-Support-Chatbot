import gradio as gr
from Backend.chatbot_app import run_chatbot

def chat_interface(message, history, role, user_id):
    u_id = int(user_id) if user_id and role == "Customer" else None
    return run_chatbot(role.lower(), u_id, message)

with gr.Blocks() as demo:
    gr.Markdown("Amazon AI Assistant")

    with gr.Row():
        with gr.Column(scale=1):
            gr.Markdown("Session Settings")
            role_input = gr.Radio(["Customer", "Manager"], value="Customer", label="Role")
            id_input = gr.Number(value=1, label="User ID", precision=0)

            gr.ChatInterface(
                fn=chat_interface,
                additional_inputs=[role_input, id_input],
                examples=[
                    ["What is the status of my laptop order?", "Customer", 1],
                    ["How long do refunds take?", "Customer", 1],
                    ["Show me all pending orders.", "Manager", 1]
                ]
            )

if __name__ == "__main__":
    demo.launch(theme=gr.themes.Citrus())
