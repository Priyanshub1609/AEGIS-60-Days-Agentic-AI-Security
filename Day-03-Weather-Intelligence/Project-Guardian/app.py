
import re
import streamlit as st

from llm_engine import GuardianLLM
from weather_engine import GuardianWeather
from request_router import RequestRouter
from security_guard import SecurityGuard
from config import APP_NAME, VERSION, DEFAULT_CITY


st.set_page_config(
    page_title=APP_NAME,
    page_icon="🤖",
    layout="wide"
)

# Initialize engines
if "guardian" not in st.session_state:
    st.session_state.guardian = GuardianLLM()

if "weather" not in st.session_state:
    st.session_state.weather = GuardianWeather()

if "router" not in st.session_state:
    st.session_state.router = RequestRouter()

if "security" not in st.session_state:
    st.session_state.security = SecurityGuard()

if "session_id" not in st.session_state:
    st.session_state.session_id = "guardian-session"

if "messages" not in st.session_state:
    st.session_state.messages = []


# Sidebar
with st.sidebar:
    st.title("🤖 Guardian")
    st.caption(f"Version {VERSION}")
    st.divider()

    st.subheader("Active Engines")
    st.write("🧠 AI Assistant")
    st.write("🌦️ Weather Engine")
    st.write("🧭 Request Router")
    st.write("🛡️ Security Guard")

    if st.button("Clear Conversation"):
        st.session_state.guardian.memory.clear_session(
            st.session_state.session_id
        )
        st.session_state.messages = []
        st.rerun()


# Main interface
st.title("🤖 Project Guardian")
st.caption("Your Personal AI Assistant")
st.divider()


# Display previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])


# Process new messages
user_input = st.chat_input("Message Guardian...")

if user_input:

    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })

    with st.chat_message("user"):
        st.markdown(user_input)

    with st.chat_message("assistant"):

        with st.spinner("Guardian is processing..."):

            try:
                # 1. Security inspection
                security_result = (
                    st.session_state.security.inspect(user_input)
                )

                if not security_result["allowed"]:
                    response = (
                        "🛡️ **Security Alert**\n\n"
                        "This request was blocked.\n\n"
                        + security_result["reason"]
                    )

                else:
                    # 2. Route the request
                    route = st.session_state.router.route(user_input)

                    # 3. Execute the appropriate engine
                    if route == "weather":

                        match = re.search(
                            r"\bin\s+([A-Za-z][A-Za-z\s-]*)",
                            user_input,
                            re.IGNORECASE
                        )

                        city = (
                            match.group(1).strip()
                            if match
                            else DEFAULT_CITY
                        )

                        weather_data = (
                            st.session_state.weather.get_weather(city)
                        )

                        response = (
                            f"🌦️ **Weather in {weather_data['city']}**\n\n"
                            f"- Temperature: {weather_data['temperature']}°C\n"
                            f"- Humidity: {weather_data['humidity']}%\n"
                            f"- Wind Speed: {weather_data['wind_speed']} km/h"
                        )

                    else:
                        response = st.session_state.guardian.chat(
                            st.session_state.session_id,
                            user_input
                        )

                st.markdown(response)

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": response
                })

            except Exception as error:
                st.error(f"Guardian Error: {error}")
