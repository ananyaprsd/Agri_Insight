Project AgriInsight (Prototype)

Intelligent Q&A System for Indian Agriculture & Climate Data

Project AgriInsight is a lightweight, reproducible prototype developed as part of my MSc work.
It demonstrates how Artificial Intelligence can answer natural-language questions using authentic Indian government datasets related to agriculture and climate.

🚀 Features

🧠 Natural-Language Q&A — Ask questions like “Compare rainfall in Kerala and Tamil Nadu for the last 4 years.”

🌧️ Rainfall & Crop Production Data — Uses IMD and Ministry of Agriculture datasets.

🧩 Modular Design — Separate ETL, data processing, and FastAPI backend.

💾 Local Database (SQLite) — Structured, normalized dataset storage.

💻 Interactive Frontend — A minimal, user-friendly HTML interface.

📜 Citation & Provenance Tracking — Every response includes dataset sources.

⚙️ Quick Start (Windows / macOS / Linux / WSL)
1️⃣ Open the project

Open the AgriInsight folder in VS Code.

2️⃣ Create and activate a virtual environment
python -m venv venv
venv\Scripts\activate       # Windows
source venv/bin/activate    # macOS/Linux

3️⃣ Install dependencies
pip install -r requirements.txt

4️⃣ Load demo data into SQLite
python etl/load_data.py


✅ Creates a database named agriinsight.db in the project root.

5️⃣ Run the backend server
uvicorn src.app:app --reload


If successful, you’ll see:

INFO:     Application startup complete.
INFO:     Uvicorn running on http://127.0.0.1:8000

6️⃣ Launch the frontend

Open frontend/index.html in your browser
(or right-click → Open with Live Server in VS Code).

Now ask a question like:

Compare rainfall in Kerala and Tamil Nadu for the last 4 years


The system will respond with rainfall summaries, top crops, and dataset citations.

🧠 Example Questions You Can Ask
🌧️ Rainfall Queries

Compare rainfall in Kerala and Karnataka for the last 3 years

Which state received the highest rainfall in 2022?

Show rainfall trend in Maharashtra from 2020 to 2023

🌾 Crop Production Queries

Which are the top crops in Kerala and Tamil Nadu?

Compare rice production between West Bengal and Odisha

What are the major crops grown in Maharashtra in 2021?

🧮 Combined or Analytical Queries

Compare rainfall and crop yield in Kerala and Karnataka

How has rainfall affected crop growth in Maharashtra?

Show states with similar rainfall patterns as Tamil Nadu

📁 Project Structure
AgriInsight/
│
├── data/
│   ├── rainfall.csv
│   └── crop_production.csv
│
├── etl/
│   └── load_data.py
│
├── src/
│   ├── app.py
│   ├── query_parser.py
│   ├── data_processor.py
│   └── response_generator.py
│
├── frontend/
│   └── index.html
│
├── agriinsight.db
├── requirements.txt
└── README.md

🧩 Key Components
File	Description
etl/load_data.py	Loads CSVs, normalizes columns, and stores them into agriinsight.db
src/app.py	Main FastAPI app handling /ask?question=...
src/query_parser.py	Extracts states, years, and metrics from user questions
src/data_processor.py	Performs aggregation (rainfall, crop production, etc.)
frontend/index.html	User interface to send questions and display answers
🎤 How to Explain to the Examiner (Demo Script)

Objective (5–10s)
“This project demonstrates how AI can help analyze Indian agriculture and climate datasets through natural-language queries.”

Data (10–15s)
“I used rainfall data from IMD and crop production data from the Ministry of Agriculture, cleaned and stored in SQLite.”

Architecture (20–25s)
“Pipeline: ETL → SQLite DB → FastAPI backend → Query Parser → Aggregator → JSON Response → Frontend Display.”

Demo (30–45s)
“I’ll ask: ‘Compare rainfall in Kerala and Tamil Nadu for the last 4 years.’
The system extracts states, years, and computes rainfall averages and top crops.”

Limitations & Future Scope (10–15s)
“The current NLP is rule-based and uses small demo datasets.
Future work includes transformer-based query understanding, live API integration, and multi-dataset scaling.”

🧾 Citation & Provenance

Each output includes citations linking to the dataset sources (e.g., IMD Rainfall, Crop Production).
For production, detailed provenance tracking (dataset version, timestamp, transformation logs) can be implemented.

👩‍💻 Author

Ananya Prasad M
MSc Electronics (Specialization: Artificial Intelligence)
Kerala