[![Review Assignment Due Date](https://classroom.github.com/assets/deadline-readme-button-22041afd0340ce965d47ae6ef1cefeee28c7c493a6346c4f15d667ab976d596c.svg)](https://classroom.github.com/a/tPsjfIAZ)

# The Echo Chamber Effect - ***How News Source Bias Shapes Online Communities?*** 

This project aims to quantify the "Echo Chamber Effect" by analyzing and comparing information sources from four political communities in the United States and the United Kingdom (r/Conservative, r/politics, r/unitedkingdom, r/ukpolitics).

## 🎯 Project Overview

This project demonstrates a complete data engineering pipeline from data collection to analysis and public communication. We collected news sources data from four communities, designed a relational database, and conducted exploratory analysis to understand users behaviour patterns.

## 📁 Project Structure

```
project-sample/
├── data/
│   ├── raw/  
│       ├── final_comments.csv   
│       └── final_posts.csv     # Raw script data (CSV files)
│   ├── database.db             # SQLite database with processed data
│   └── mbfc.csv                # Political Bias and Factual Reporting data (CSV files)
├── docs/
│   └── index.md   
├── .gitignore             # Public website (main story)
├── notebooks/
│   ├── NB01-data-collection.ipynb    # Script data collection
│   ├── NB02-data-processing.ipynb.   # Database design & ETL
│   ├── NB03-analysis.ipynb           # Exploratory analysis
│   └── redi.py                       # Utility Script
├── bar_chart.png                # visualization
├── content_and_post.html        # visualization
├── line_graph.png               # visualization
├── news_source                  # visualization
└── README.md                    # This file                
```

## 🚀 Setup Instructions

### Prerequisites
- Python 3.8 or higher
- Required packages: `pandas`, `sqlite3`, `matplotlib`, `seaborn`, `sqlalchemy`

### Installation
```bash
git clone [your-repo-url]
cd project-sample
pip install pandas matplotlib seaborn sqlalchemy
```

## 📊 Data Sources

This project uses the collected data from Reddit. The data includes 1000 posts and their related comments.

As for the news sources, this project cited and used the csv file provided by a [Github open resource.](https://github.com/idiap/Factual-Reporting-and-Political-Bias-Web-Interactions.git) 

**Note:** API credentials are required as this data was collected from Reddit.

## 🔄 Reproduction Workflow

To reproduce this analysis, follow these steps in order:

1. Data Collection (NB01)

    Open `NB01-data-collection.ipynb` and run all cells. This notebook collects raw script data and saves it to `../data/raw/`.

2. Database Processing (NB02)

    Open `NB02-data-processing.ipynb` and run all cells. This notebook reads raw data from `../data/raw/`, creates a SQLite database with proper schema, processes and cleans the data, and saves the database to `../data/database.db`.

3. Analysis (NB03)

    Open `NB03-analysis.ipynb` and run all cells. This notebook reads data from the SQLite database, creates visualisations and analysis about the users behaviour.

## 🗄️ Database Schema

The database schema and table structures are documented in detail within `NB02-data-processing.ipynb`. The SQLite database (`data/database.db`) contains tables for comments and posts with appropriate relationships and data types.

## 📈 Key Findings

The analysis reveals:
- **Significant Role of Political Bias:** The political bias of a news source is a significant factor in its dissemination and reception within online communities.
- **Engagement Patterns:** Left and left-center communities tend to engage more with sources that have a clear political leaning.
- **Echo Chambers Effect:** Preference for ideologically aligned content can contribute to echo chambers, where users are exposed primarily to information that confirms their existing beliefs.

## 🛠️ Technical Decisions

### Data Collection
This project used Reddit api to collect data for this analysis. The raw data was saved in CSV format for simplicity and easy processing. 

### Database Design
This project designed a normalised schema to avoid data redundancy and ensure data integrity. Each column was assigned appropriate data types based on the nature of the information being stored.

### Analysis Approach
The analysis relies heavily on vectorised pandas operations to avoid inefficient loops, making the code both faster and more readable. Complex aggregations are handled through SQL queries, while visualisations are created using Seaborn for professional-quality output.

### Limitation
The study's generalizability is limited by its specific data scope (communities, news sources, and timeframe) and by the methodologies used to classify bias and measure engagement.

### Verification

To verify the analysis is working, open `NB03-analysis.ipynb` and run all cells. This should generate several charts showing user behaviours based on different variables.

## 📄 License

This project is for educational purposes as part of the ME204 course at LSE.

## 🤝 Contributing

This is a course project, but suggestions for improvements are welcome.

---

**Author:** Junyu MO     
**Course:** ME204 - Data Engineering for the Social World  
**Institution:** London School of Economics  
**Date:** July & August 2025
