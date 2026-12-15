
import streamlit as st

# Page configuration
st.set_page_config(
    page_title="CampusBot",
    page_icon="🎓"
)

# Chatbot heading
st.title("🎓 CampusBot - College Assistant")
st.write("Welcome! I am your college assistant.")

# Chatbot response function
def get_response(user_input):

    message = user_input.lower()

    if "hello" in message or "hi" in message:
        return "Hello! Welcome to CampusBot. How can I help you?"

    elif "admission" in message:
        return "For admission details, contact your college admission office."

    elif "course" in message or "branch" in message:
        return "Please check your college prospectus for available courses."

    elif "library" in message:
        return "The college library provides books and study resources."

    elif "exam" in message or "result" in message:
        return "Check your university examination portal for exam schedules and results."

    elif "contact" in message or "office" in message:
        return "Contact your college administrative office for assistance."

    elif "thank" in message:
        return "You're welcome! Happy to help."

    else:
        return "Sorry, I didn't understand. Please ask about admissions, courses, library, exams or contact details."


# Store chat history
if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "assistant", "content": "Hello! How can I help you today?"}
    ]

# Display chat history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

# Get user input
user_input = st.chat_input("Type your question here...")

if user_input:

    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })

    response = get_response(user_input)

    st.session_state.messages.append({
        "role": "assistant",
        "content": response
    })

    st.rerun()
