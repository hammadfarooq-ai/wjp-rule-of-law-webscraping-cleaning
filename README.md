# 🌍 WJP Rule of Law Web Scraping & Data Cleaning

This project automates the extraction and cleaning of **World Justice Project (WJP) Rule of Law Index** data.  
It scrapes the dataset directly from the [World Justice Project website](https://worldjusticeproject.org/our-work/research-and-data/wjp-rule-law-index-2021/current-historical-data), converts it into a structured CSV format, and performs data cleaning to remove unnecessary columns and empty rows.

---

## 📊 Project Overview

The **World Justice Project Rule of Law Index** measures how the rule of law is experienced and perceived in countries worldwide.  
This project focuses on:

- 🔎 **Web Scraping** the official dataset automatically  
- 🧹 **Cleaning** and preparing the dataset for analysis  
- 💾 **Exporting** the cleaned data into CSV format for further EDA or visualization  

---

## ⚙️ Tech Stack

- **Language:** Python 3.x  
- **Libraries Used:**
  - `requests`
  - `beautifulsoup4`
  - `pandas`

---

## 🧩 Features

✅ Automatically fetches the WJP dataset file  
✅ Handles broken or changing URLs dynamically  
✅ Cleans unwanted empty columns and rows  
✅ Exports ready-to-use `.csv` dataset  
✅ Free — no API key required  

---

## 📁 Project Structure

📦 wjp-rule-of-law-webscraping-cleaning
├── main.py # Script for scraping and cleaning
├── wjp_rule_of_law_2021_historical.csv # Raw scraped dataset
├── cleaned_data.csv # Final cleaned dataset
├── requirements.txt # Project dependencies
└── README.md # Documentation



---

## 🚀 How to Run

### 1️⃣ Clone this repository
```bash
git clone https://github.com/yourusername/wjp-rule-of-law-webscraping-cleaning.git
cd wjp-rule-of-law-webscraping-cleaning


