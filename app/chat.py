import gradio as gr
from answer import answer_question


def respond(message, chat_history):
    """
    Handle a user message and return the bot response.
    
    Args:
        message: The user's current message
        chat_history: List of message dicts with 'role' and 'content' keys (Gradio 6.0 format)
    
    Returns:
        Updated chat history with the new response
    """
    # Gradio 6.0 uses the same format as LLMs: [{"role": "user", "content": ...}, ...]
    # So we can pass chat_history directly to answer_question
    
    # Get the answer from our RAG system
    answer, chunks = answer_question(message, chat_history)
    
    # Add the new exchange to chat history (Gradio 6.0 message format)
    chat_history.append({"role": "user", "content": message})
    chat_history.append({"role": "assistant", "content": answer})
    
    return "", chat_history


def clear_history():
    """Clear the chat history"""
    return "", []


# Create the Gradio interface
with gr.Blocks(title="Insurellm Assistant") as demo:
    gr.Markdown(
        """
        # 🏢 Insurellm Assistant
        
        Welcome! I'm your AI assistant for Insurellm. Ask me anything about our company, 
        products, policies, or employees.
        
        **Examples:**
        - "What insurance products does Insurellm offer?"
        - "Tell me about the HomeGuard policy"
        - "Who is the CEO of Insurellm?"
        """
    )
    
    chatbot = gr.Chatbot(
        label="Chat",
        height=450,
    )
    
    with gr.Row():
        msg = gr.Textbox(
            label="Your Question",
            placeholder="Type your question here and press Enter...",
            scale=9,
            show_label=False,
        )
        submit_btn = gr.Button("Send", scale=1, variant="primary")
    
    clear_btn = gr.Button("🗑️ Clear Chat", variant="secondary")
    
    # Event handlers
    msg.submit(respond, inputs=[msg, chatbot], outputs=[msg, chatbot])
    submit_btn.click(respond, inputs=[msg, chatbot], outputs=[msg, chatbot])
    clear_btn.click(clear_history, outputs=[msg, chatbot])

    gr.Markdown(
        """
        ---
        *Powered by RAG (Retrieval-Augmented Generation)*
        """
    )


if __name__ == "__main__":
    demo.launch(theme=gr.themes.Soft())
