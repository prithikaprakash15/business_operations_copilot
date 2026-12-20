# Business Operations Copilot – AI-Powered Business Intelligence Dashboard

## Overview
Business Operations Copilot is an AI-powered dashboard developed using Python and Streamlit. It helps manage operational tasks, analyse business sales data, and generate AI-driven business insights through a locally hosted Large Language Model (LLM).

## Features
- **Task Management:** Create, track, and monitor operational tasks using SQLite.
- **Business Data Analysis:** Upload CSV and Excel files to analyse business data.
- **Sales Performance Analysis:** Calculate total revenue, product performance, category revenue, and regional sales.
- **Data Quality Checks:** Identify missing values and duplicate records.
- **AI Business Insights:** Generate business insights and recommendations using Llama 3.2.
- **Interactive Visualizations:** Display business performance through charts and dashboards.
- **AI Chat Assistant:** Ask questions about uploaded business data.

## Technologies Used
- Python
- Streamlit
- Pandas
- SQLite
- Ollama
- Llama 3.2
- Matplotlib

## Project Structure
```text
business_operations_copilot/
│
├── app.py
├── database.py
├── ai_assistant.py
├── data_analyzer.py
├── sample_sales.csv
└── README.md
```

## Installation and Setup

### 1. Clone the Repository
```bash
git clone https://github.com/prithikaprakash15/business_operations_copilot.git
```

### 2. Navigate to the Project Folder
```bash
cd business_operations_copilot
```

### 3. Create a Virtual Environment
```bash
python -m venv .venv
```

### 4. Activate the Environment
Windows:
```bash
.venv\Scripts\activate
```

### 5. Install Dependencies
```bash
pip install streamlit pandas matplotlib openpyxl ollama
```

### 6. Set Up Ollama
Install Ollama and download the Llama 3.2 model:

```bash
ollama pull llama3.2:3b
```

Make sure the Ollama service is running.

### 7. Run the Application
```bash
python -m streamlit run app.py
```

Open the local URL displayed in the terminal to access the dashboard.

## Sample Dataset
The project includes a sample sales dataset (`sample_sales.csv`) containing:
- Date
- Product
- Category
- Quantity
- Unit Price
- Region

Users can also upload their own CSV or Excel datasets for analysis.

## Future Enhancements
- Add more business performance metrics.
- Integrate additional data sources.
- Improve AI-generated business recommendations.
- Add user authentication and role-based access.

## Author
**Prithika P.**

GitHub: [prithikaprakash15](https://github.com/prithikaprakash15)

---

*Developed as a practical project to explore business intelligence, task management, and locally hosted AI integration.*
