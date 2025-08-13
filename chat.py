import streamlit as st
from transformers import AutoModelForCausalLM, AutoTokenizer
import torch
from utils import text_to_english_speech  # from your file

# Load chatbot model
model_name = "microsoft/DialoGPT-medium"  
# model_name = "facebook/blenderbot-400M-distill"
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModelForCausalLM.from_pretrained(model_name)

st.title("💬Chatbot with Voice Output Assistance")

# Session storage for chat history
if "chat_history_ids" not in st.session_state:
    st.session_state.chat_history_ids = None
if "messages" not in st.session_state:
    st.session_state.messages = []
if "is_processing" not in st.session_state:
    st.session_state.is_processing = False  # New flag

# User input
user_input = st.text_input("You:", key="input")

# Disable button while processing
send_disabled = st.session_state.is_processing

if st.button("Send", disabled=send_disabled) and user_input:
    st.session_state.is_processing = True  # Lock button

    with st.spinner("🤖 Processing your message... Please wait."):
        # Encode user input
        new_input_ids = tokenizer.encode(user_input + tokenizer.eos_token, return_tensors='pt')

        if st.session_state.chat_history_ids is not None:
            bot_input_ids = torch.cat([st.session_state.chat_history_ids, new_input_ids], dim=-1)
        else:
            bot_input_ids = new_input_ids

        # Generate response
        st.session_state.chat_history_ids = model.generate(
            bot_input_ids,
            max_length=1000,
            pad_token_id=tokenizer.eos_token_id
        )

        bot_reply = tokenizer.decode(
            st.session_state.chat_history_ids[:, bot_input_ids.shape[-1]:][0],
            skip_special_tokens=True
        )

        # Store conversation
        st.session_state.messages.append(("You", user_input))
        st.session_state.messages.append(("Bot", bot_reply))

        # Generate speech for bot reply
        audio_path = "output/English.wav"
        text_to_english_speech("English", bot_reply)  # Your TTS function
        with open(audio_path, "rb") as audio_file:
            audio_bytes = audio_file.read()

    st.session_state.is_processing = False  # Unlock button

    # Display conversation
    for sender, msg in st.session_state.messages:
        st.write(f"**{sender}:** {msg}")

    # Play audio in Streamlit
    st.audio(audio_bytes, format="audio/wav")
