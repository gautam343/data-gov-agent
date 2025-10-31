🌐 DataGov AI Agent

An Intelligent Q&A System for Indian Government Datasets
Built using LangChain, Google Gemini, and Streamlit

🧠 Overview

DataGov AI Agent is a smart assistant that connects to real-time datasets from data.gov.in
, processes them programmatically, and generates meaningful insights through natural language queries.

This prototype demonstrates integration with the Monthly Production of Petroleum Products by Refineries & Fractionators dataset using the Gemini Pro model for reasoning and summarization.

🚀 Features

✅ Real-Time Data Access — Fetches live data from the official data.gov.in API using dataset Resource IDs
✅ AI-Powered Reasoning — Uses Google Gemini via LangChain for query understanding and data summarization
✅ Interactive UI — Built with Streamlit for easy question-answer interaction
✅ Cited Sources — Every answer is traceable back to official data.gov.in datasets
✅ Extensible Architecture — Can easily integrate IMD rainfall or agriculture datasets

🧩 System Architecture
User Query (Streamlit)
        ↓
LangChain Agent (with Memory + Tools)
        ↓
Google Gemini Model (Reasoning + Analysis)
        ↓
Data.gov.in API (Dataset Access via Resource ID)
        ↓
Structured + Summarized Response

🛠️ Tech Stack
Component	Technology
Frontend	Streamlit
AI Reasoning	Google Gemini (via LangChain)
Backend Agent	LangChain Toolkit & Tools
Data Source	data.gov.in Open API
Environment Management	Python-dotenv
📦 Installation
1️⃣ Clone the repository
git clone https://github.com/your-username/data-gov-agent.git
cd data-gov-agent

2️⃣ Create a virtual environment
python -m venv venv
source venv/bin/activate   # On Windows use: venv\Scripts\activate

3️⃣ Install dependencies
pip install -r requirements.txt

4️⃣ Set up .env file

Create a .env file in the project root:

GOOGLE_API_KEY=your_google_gemini_api_key
DATA_GOV_API_KEY=your_data_gov_api_key

⚙️ Usage
Run the Streamlit App
streamlit run app.py

Ask Questions Like:

“Show petroleum products with highest production in 2023.”

“What is the average LPG production over the last year?”

“Compare monthly petroleum production trends.”

📂 Project Structure
data-gov-agent/
│
├── app.py                    # Main Streamlit UI + LangChain Agent
├── data_gov_tool.py          # Custom API tool for fetching data.gov.in datasets
├── requirements.txt          # Dependencies
├── .env                      # Environment variables (not committed)
└── README.md                 # Project documentation

🧪 Example Output

Query: “Top petroleum products in 2023”

month	year	products	quantity_000_metric_tonnes_	updated_date
April	2023	HSD Others	2298.86	2024-04-29
April	2023	Others	2587.04	2024-04-29
June	2023	HSD-VI	7254.32	2024-04-29
June	2023	LPG	1085.86	2024-04-29
