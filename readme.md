# CORD-19 Data Explorer

A simple Python project to explore COVID-19 research papers from the CORD-19 dataset.  
This project demonstrates basic data analysis, visualization, and building an interactive web app using Streamlit.

## 📁 Project Structure



Frameworks_Assignment/
│
├── metadata.csv # CORD-19 dataset metadata file
├── analysis.py # Python script for data exploration and visualization
├── app.py # Streamlit app for interactive exploration
├── README.md # Project documentation
└── requirements.txt # Python dependencies (optional)


---

## 🛠️ Tools and Libraries

- **Python 3.7+**  
- **pandas** – data loading and manipulation  
- **matplotlib & seaborn** – visualizations  
- **wordcloud** – generate word clouds  
- **Streamlit** – interactive web app  

Install required packages:

```bash
pip install pandas matplotlib seaborn streamlit wordcloud

🚀 How to Run
1️⃣ Explore the Data

You can explore the dataset using analysis.py:

python analysis.py


Loads metadata.csv

Cleans and processes the data

Generates plots:

Publications by year

Top journals

Word cloud of paper titles

Distribution by source

2️⃣ Run the Streamlit App

Start the interactive app:

streamlit run app.py


The app will open in your default web browser (usually at http://localhost:8501)

Features:

Filter papers by year

View publications by year

View top journals

Word cloud of titles

Sample of data table

🧹 Data Cleaning & Preparation

Converted publish_time to datetime and extracted year

Handled missing values in title and journal columns

Added abstract_word_count column for exploratory analysis

Filtered dataset for visualization in Streamlit app

📊 Visualizations

Bar chart of publications by year – shows research trends over time

Top journals – identifies major publishers of COVID-19 research

Word cloud – highlights most frequent words in paper titles

Source distribution – shows number of papers from each data source