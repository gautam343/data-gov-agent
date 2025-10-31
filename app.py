import os
import streamlit as st
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.agents import initialize_agent, AgentType
from langchain.memory import ConversationBufferMemory
from langchain.tools import Tool
from data_gov_tool import fetch_data
import google.generativeai as genai

load_dotenv()
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
st.set_page_config(page_title="Data-Gov AI Agent", page_icon="🌐")
st.title("🤖 DataGov Agent")

if not GOOGLE_API_KEY:
    st.error(" Missing GOOGLE_API_KEY in .env file.")
    st.stop()

genai.configure(api_key=GOOGLE_API_KEY)

try:
    models = [m.name for m in genai.list_models() if "gemini" in m.name]
    latest_model = sorted(models)[-1] if models else "models/gemini-1.5-flash"
except Exception:
    latest_model = "models/gemini-1.5-flash"

st.info(f"🧠 Using Gemini Model: `{latest_model}`")

llm = ChatGoogleGenerativeAI(model=latest_model, google_api_key=GOOGLE_API_KEY)

def get_petroleum_data(query: str):
    """
    Basic query handler — for now fetches limited data
    """
    data = fetch_data(limit=10)
    if not data:
        return "No data found. Please check your API key or dataset availability."

    result_str = "\n\n".join([str(record) for record in data[:5]])
    return f"Here are some recent petroleum production records:\n\n{result_str}"

tools = [
    Tool(
        name="PetroleumDataset",
        func=get_petroleum_data,
        description="Fetch petroleum production data from data.gov.in"
    )
]
memory = ConversationBufferMemory(memory_key="chat_history", return_messages=True)
agent = initialize_agent(
    tools=tools,
    llm=llm,
    agent_type=AgentType.ZERO_SHOT_REACT_DESCRIPTION,
    memory=memory,
    verbose=True,
    handle_parsing_errors=True
)

query = st.text_input("🔍 Ask about petroleum data (e.g., 'Show monthly production details')")

if st.button("Submit") and query:
    with st.spinner("🤔 Thinking..."):
        try:
            response = agent.invoke({"input": query})
            st.subheader("💬 Agent Response:")
            st.write(response["output"])
        except Exception as e:
            st.error(f"⚠️ Agent Error: {str(e)}")

st.markdown("---")
st.subheader("Fetch Dataset Directly")
if st.button("Fetch Petroleum Data"):
    with st.spinner("Fetching data from data.gov.in..."):
        records = fetch_data(limit=10)
        if records:
            st.success(f"Retrieved {len(records)} records.")
            st.dataframe(records)
        else:
            st.error("No data available or API key issue.")
