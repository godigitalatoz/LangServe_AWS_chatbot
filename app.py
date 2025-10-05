import streamlit as st
import requests

st.set_page_config(page_title="LangServe+Bedrock Chatbot")
st.title("LangServe & Bedrock Chatbot")

if "messages" not in st.session_state:
    st.session_state["messages"] = []

# Display chat history
for msg in st.session_state["messages"]:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# Get user input
if prompt := st.chat_input("Ask me anything..."):
    # Add user message
    st.session_state["messages"].append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # Call LangServe backend
    try:
        response = requests.post(
            "http://127.0.0.1:8000/chat/invoke",
            json={"input": prompt}
        )
        response.raise_for_status()
        data = response.json()
    except Exception as e:
        data = {"error": str(e)}

    # Safely extract assistant reply
    answer = None
    if "output" in data:
        output = data["output"]
        if isinstance(output, dict) and "content" in output:
            answer = output["content"]
        else:
            answer = str(output)
    elif "error" in data:
        answer = f"⚠️ Error: {data['error']}"
    else:
        answer = str(data)  # fallback

    # Add assistant message
    st.session_state["messages"].append({"role": "assistant", "content": answer})
    with st.chat_message("assistant"):
        st.markdown(answer)
