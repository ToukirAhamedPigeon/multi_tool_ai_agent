# Multi-Tool AI Agent for Medical Datasets

This project implements a **Multi-Tool AI Agent** that can:

1. Answer **data-specific queries** from three medical datasets:
   - Heart Disease
   - Cancer
   - Diabetes
2. Answer **general medical questions** using a web search tool (Wikipedia fallback or SerpAPI).

---

## Project Structure


project-root/
│
├─ data/ # CSV datasets
│ ├─ heart.csv
│ ├─ cancer.csv
│ └─ diabetes.csv
│
├─ dbs/ # SQLite DBs created from CSVs
├─ output/ # Saved DBs for download
├─ src/ # Python source code
│ ├─ main.py
│ ├─ db_tools.py
│ ├─ web_tool.py
│ └─ main_agent.py
├─ .gitignore
└─ README.md

---

## Setup Instructions (Windows PowerShell)

1. **Clone the repository**:

```powershell
git clone https://github.com/ToukirAhamedPigeon/multi_tool_ai_agent.git
cd multi_tool_ai_agent

2. Create a virtual environment:

 python -m venv venv
.\venv\Scripts\Activate.ps1


3. Install dependencies:

 pip install pandas numpy matplotlib seaborn requests beautifulsoup4


4. Place datasets in data/ folder:

heart.csv

cancer.csv

diabetes.csv

5. Run the agent:

python src\main.py


6. This will:

Load CSVs

Convert to SQLite DBs (dbs/)

Initialize Multi-Tool AI Agent

Run example evaluation queries

Save DBs to output/

7. Example Queries
agent.answer("How many patients are in the heart dataset?")
agent.answer("What is the average age of diabetes patients?")
agent.answer("What are the symptoms of diabetes?")
agent.answer("How many rows are in the cancer dataset?")

8. Notes

The Web Tool defaults to Wikipedia scraping.

You can optionally provide a SerpAPI key in MedicalWebSearchTool for more reliable search results.

Agent safely handles numeric queries (count, average) on each dataset.

Colab Link: https://colab.research.google.com/drive/1ZC3szUQLaH4z_zAjwRjdB7mwPon_04Vk?usp=sharing

Author

Toukir Ahamed


---