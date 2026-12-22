import json
import streamlit as st

# Read the questions and answers from faq.json.
with open("faq.json", "r", encoding="utf-8") as file:
    faqs = json.load(file)

# Show the title and welcome message on the web page.
st.title("FAQ Chatbot!")
st.write("Welcome! Ask me a question, or type 'exit' to end the chat.")

# Remember the conversation while this browser session is open.
if "messages" not in st.session_state:
    st.session_state.messages = []

if "chat_active" not in st.session_state:
    st.session_state.chat_active = True

# Show the messages already exchanged.
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

# Show a box where the user can type a question.
if st.session_state.chat_active:
    question = st.chat_input("Enter your question")

    if question:
        st.session_state.messages.append(
            {"role": "user", "content": question}
        )
        clean_question = question.lower().strip()

        if clean_question == "exit":
            answer = "Goodbye!"
            st.session_state.chat_active = False
        elif clean_question in faqs:
            answer = faqs[clean_question]
        else:
            answer = "Sorry, I don't know the answer to that."

        st.session_state.messages.append(
            {"role": "assistant", "content": answer}
        )

        # Refresh the page so the new messages appear in the conversation.
        st.rerun()
else:
    st.info("The chat has ended. Refresh the page to start again.")
