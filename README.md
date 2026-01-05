# The Echo Chamber Effect - How News Source Bias Shapes Online Communities

![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)
![Python Version](https://img.shields.io/badge/python-3.8%2B-blue.svg)

This project aims to quantify the "Echo Chamber Effect" by analyzing and comparing information sources from four political communities in the United States and the United Kingdom (r/Conservative, r/politics, r/unitedkingdom, r/LabourUK).

## 🎯 Project Overview

This project demonstrates a complete data engineering pipeline from data collection to analysis and public communication. We collected news sources data from four communities, designed a relational database, and conducted exploratory analysis to understand users behaviour patterns.

**Key Features:**
- 📊 Automated data collection from Reddit API
- 🗄️ SQLite database with normalized schema
- 📈 Comprehensive data analysis and visualization
- 🚀 Easy-to-use command-line interface
- 📚 Well-documented codebase for reproducibility

## 📁 Project Structure

```
echo-chamber-analysis/
├── data/
│   ├── raw/                    # Raw data from Reddit
│   │   ├── final_comments.csv
│   │   └── final_posts.csv
│   ├── database.db             # SQLite database with processed data
│   └── mbfc.csv                # Political Bias and Factual Reporting data
├── docs/
│   ├── index.html              # Public website (main story)
│   └── index.qmd               # Quarto source file
├── notebooks/
│   ├── NB01-data-collection.ipynb    # Data collection from Reddit
│   ├── NB02-data-processing.ipynb    # Database design & ETL
│   ├── NB03-analysis.ipynb           # Exploratory analysis
│   └── redi.py                       # Reddit API utility script
├── config.py                 # Configuration management
├── main.py                   # CLI entry point
├── requirements.txt          # Python dependencies
├── setup.py                  # Package setup
├── .env.example              # Environment variables template
├── .gitignore
├── bar_chart.png             # Visualization output
├── line_graph.png            # Visualization output
├── news_source.png           # Visualization output
├── content_and_post.html     # Visualization output
└── README.md                 # This file
```

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- Reddit API credentials (free to obtain)

### Installation

1. **Clone the repository:**
```bash
git clone https://github.com/LSE-ME204/me204-2025-project-junyumo.git
cd me204-2025-project-junyumo
```

2. **Install dependencies:**
```bash
pip install -r requirements.txt
```

Or using pip with setup.py:
```bash
pip install -e .
```

3. **Configure Reddit API credentials:**

   a. Copy the example environment file:
   ```bash
   cp .env.example .env
   ```

   b. Get your Reddit API credentials from https://www.reddit.com/prefs/apps
      - Click "Create App" or "Create Another App"
      - Select "script" as the app type
      - Fill in the required fields
      - Copy the client ID and client secret

   c. Edit the `.env` file and add your credentials:
   ```env
   REDDIT_CLIENT_ID=your_client_id_here
   REDDIT_CLIENT_SECRET=your_client_secret_here
   REDDIT_USER_AGENT=EchoChamberAnalysis/1.0
   ```

### Running the Analysis

The project provides a simple command-line interface to run the entire analysis pipeline:

1. **Check setup:**
```bash
python main.py setup
```

2. **Run the complete pipeline:**
```bash
python main.py run
```

This will automatically:
- Collect data from Reddit (may take 20-30 minutes)
- Process and clean the data
- Create visualizations and analysis

You can also run individual steps:
```bash
python main.py collect    # Collect data from Reddit
python main.py process    # Process and clean the data
python main.py analyze    # Analyze and visualize
```

### Using Jupyter Notebooks

If you prefer to run the analysis step-by-step using Jupyter notebooks:

1. Start Jupyter:
```bash
jupyter notebook
```

2. Open and run the notebooks in order:
   - `notebooks/NB01-data-collection.ipynb` - Data collection
   - `notebooks/NB02-data-processing.ipynb` - Data processing
   - `notebooks/NB03-analysis.ipynb` - Analysis and visualization

## 📊 Data Sources

This project uses data collected from Reddit, including posts and comments from four political communities. The dataset includes approximately 1,000 posts and their related comments.

For news source bias classification, this project uses data provided by an open-source resource: [Factual-Reporting-and-Political-Bias-Web-Interactions](https://github.com/idiap/Factual-Reporting-and-Political-Bias-Web-Interactions.git).

**Note:** Reddit API credentials are required for data collection. See the Installation section for instructions on how to obtain them.

## 🔄 Reproduction Workflow

To reproduce this analysis, you can use either the CLI tool or Jupyter notebooks:

### Option 1: Using CLI (Recommended for beginners)

```bash
python main.py run
```

### Option 2: Using Jupyter Notebooks

Follow these steps in order:

1. **Data Collection (NB01)**
   - Open `notebooks/NB01-data-collection.ipynb`
   - Run all cells
   - This notebook collects raw data from Reddit and saves it to `data/raw/`

2. **Database Processing (NB02)**
   - Open `notebooks/NB02-data-processing.ipynb`
   - Run all cells
   - This notebook reads raw data from `data/raw/`, creates a SQLite database with proper schema, processes and cleans the data, and saves the database to `data/database.db`

3. **Analysis (NB03)**
   - Open `notebooks/NB03-analysis.ipynb`
   - Run all cells
   - This notebook reads data from the SQLite database, creates visualizations and analysis about user behavior

## 🗄️ Database Schema

The database schema and table structures are documented in detail within `notebooks/NB02-data-processing.ipynb`. The SQLite database (`data/database.db`) contains two main tables:

- **posts**: Stores post information including title, author, scores, community, URL, news source, and bias classifications
- **comments**: Stores comment information linked to posts

The schema uses foreign key relationships to maintain data integrity and support complex queries.

## 📈 Key Findings

The analysis reveals several important patterns:

- **Significant Role of Political Bias:** The political bias of a news source is a significant factor in its dissemination and reception within online communities
- **Engagement Patterns:** Left and left-center communities tend to engage more with sources that have a clear political leaning
- **Echo Chambers Effect:** Preference for ideologically aligned content can contribute to echo chambers, where users are exposed primarily to information that confirms their existing beliefs
- **Source Concentration:** A small number of news sources dominate the information landscape, potentially limiting diversity of perspectives

## 🛠️ Technical Decisions

### Data Collection
- Used the Reddit API (PRAW library) to collect data
- Raw data saved in CSV format for simplicity and easy processing
- Configurable collection parameters (number of posts, time period, communities)

### Database Design
- Designed a normalized schema to avoid data redundancy
- Ensured data integrity with proper primary and foreign key relationships
- Appropriate data types assigned to each column based on information nature

### Analysis Approach
- Heavy use of vectorized pandas operations for efficiency
- Complex aggregations handled through SQL queries
- Professional-quality visualizations using Seaborn
- Reproducible analysis with documented code

## ⚠️ Limitations

The study's generalizability is limited by:

- Specific data scope (communities, news sources, and timeframe)
- Methodologies used to classify bias and measure engagement
- Potential biases in the original MBFC rating system
- Limited sample size (1,000 posts)
- Cross-sectional nature of the data (single time period)

## ✅ Verification

To verify the analysis is working correctly:

1. Run `python main.py setup` to check configuration
2. Run `python main.py run` to execute the full pipeline
3. Check that the following files are generated in the project root:
   - `bar_chart.png` - Post distribution by community
   - `line_graph.png` - Engagement and like rates
   - `news_source.png` - Top 15 news sources
   - `content_and_post.html` - Styled summary table

Alternatively, open `notebooks/NB03-analysis.ipynb` and run all cells. This should generate several charts showing user behaviors based on different variables.

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request. For major changes, please open an issue first to discuss what you would like to change.

See [CONTRIBUTING.md](CONTRIBUTING.md) for more details on how to contribute to this project.

## 📚 Citation

If you use this project in your research, please cite:

```bibtex
@software{echo_chamber_analysis,
  author = {Junyu MO},
  title = {Echo Chamber Analysis: How News Source Bias Shapes Online Communities},
  year = {2025},
  url = {https://github.com/LSE-ME204/me204-2025-project-junyumo}
}
```

## 📧 Contact

**Author:** Junyu MO
**Course:** ME204 - Data Engineering for the Social World
**Institution:** London School of Economics and Political Science
**Date:** July & August 2025

## 🙏 Acknowledgments

- Reddit API for providing access to community data
- [MBFC (Media Bias/Fact Check)](https://mediabiasfactcheck.com/) for news source bias ratings
- LSE ME204 course instructors for guidance and support

---

**Note:** This project was originally developed as a course project for ME204 at the London School of Economics. It has been open-sourced to help others understand and analyze echo chamber effects in online communities.
