import json
import requests
import streamlit as st

OLLAMA_URL = "http://localhost:11434"
DEFAULT_MODEL = "qwen3:8b"

st.set_page_config(page_title="My Self-Hosted ChatGPT", page_icon="💬", layout="wide")
st.title("💬 My Self-Hosted ChatGPT")
st.caption("Private local AI chat powered by Ollama — no OpenAI API key required.")

with st.sidebar:
    st.header("Settings")
    model = st.text_input("Ollama model", value=st.session_state.get("model", DEFAULT_MODEL))
    st.session_state["model"] = model
    temperature = st.slider("Temperature", 0.0, 1.5, 0.7, 0.1)
    if st.button("Check Ollama connection"):
        try:
            r = requests.get(f"{OLLAMA_URL}/api/tags", timeout=5)
            r.raise_for_status()
            names = [m.get("name", "") for m in r.json().get("models", [])]
            st.success("Ollama is running.")
            if names:
                st.write("Installed models:")
                for name in names:
                    st.write(f"• {name}")
            else:
                st.info("No models found. Run: ollama pull qwen3:8b")
        except requests.RequestException as e:
            st.error(f"Cannot connect to Ollama: {e}")
    if st.button("Clear conversation"):
        st.session_state.messages = []
        st.rerun()
    st.divider()
    st.caption("Your prompts are sent to your local Ollama server.")

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

prompt = st.chat_input("Message your local AI…")
if prompt:
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        placeholder = st.empty()
        answer = ""
        payload = {
            "model": model,
            "messages": st.session_state.messages,
            "stream": True,
            "options": {"temperature": temperature}
        }
        try:
            with requests.post(
                f"{OLLAMA_URL}/api/chat",
                json=payload,
                stream=True,
                timeout=(10, 600)
            ) as response:
                response.raise_for_status()
                for line in response.iter_lines(decode_unicode=True):
                    if not line:
                        continue
                    item = json.loads(line)
                    token = item.get("message", {}).get("content", "")
                    answer += token
                    placeholder.markdown(answer + "▌")
            placeholder.markdown(answer or "_The model returned an empty response._")
        except requests.RequestException as e:
            answer = f"**Connection error:** {e}\n\nCheck that Ollama is running and that the model is installed."
            placeholder.markdown(answer)
        except (ValueError, json.JSONDecodeError) as e:
            answer = f"**Response parsing error:** {e}"
            placeholder.markdown(answer)

    st.session_state.messages.append({"role": "assistant", "content": answer})
