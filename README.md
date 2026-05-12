# 📊 Gen Z Activism in Kenya – Sentiment Analysis Project

## Overview
This project conducts a comprehensive data analysis of social media sentiment surrounding the 2024 youth-led protests in Kenya. The objective is to analyze communication patterns and public sentiment through a neutral, data-driven lens, exploring how various demographic and economic factors correlate with online discussions.

**Focus:** Analyzing analysis, not advocacy. Professional maturity is maintained through a clear separation between research and political positioning.

## Key Features & Skill Showcase
- **Natural Language Processing (NLP):** Applied advanced text preprocessing and sentiment classification techniques.
- **Data Cleaning:** Robust handling of unstructured social media data, including noise removal and normalization.
- **Data Integration:** Combined unstructured text data with structured demographic and economic datasets to generate deeper insights.
- **Professional Maturity:** Maintained a neutral framing to support informed decision-making in complex environments.

---

## Methodology

### 1. Data Collection & Preprocessing
The project utilizes social media data (simulated for this analysis) and county-level demographic/economic statistics from Kenya.

**NLP Workflow:**
- **Noise Reduction:** Removal of URLs, mentions, hashtags, and special characters.
- **Normalization:** Lowercasing and whitespace stripping.
- **Tokenization:** Breaking text into individual words.
- **Stopword Removal:** Filtering out common words (e.g., "the", "is") to focus on meaningful content.

### 2. Sentiment Classification
Using the `TextBlob` library, we applied sentiment analysis to categorize posts into:
- **Positive:** Expressions of hope, support for peaceful process, or community building.
- **Negative:** Expressions of frustration, economic hardship, or dissatisfaction.
- **Neutral:** Observations, news-sharing, or safe-wishing.

### 3. Data Integration (Structured + Unstructured)
A key strength of this project is the integration of sentiment scores with external datasets:
- **Demographic Data:** Median age and population density by county.
- **Economic Data:** Unemployment rates and average income levels.
- **Digital Infrastructure:** Internet penetration rates.

---

## Deep Dive: NLP & Data Insights

### Natural Language Processing
NLP allowed us to transform raw, chaotic social media chatter into structured data. By applying tokenization and stopword removal, we identified core themes such as "governance," "cost of living," and "future."

### Data Cleaning
Data cleaning is the foundation of any reliable analysis. In this project, we ensured that the sentiment analysis was not skewed by "Twitter-speak" or irrelevant metadata, focusing purely on the linguistic sentiment expressed by the users.

### Combining Structured & Unstructured Data
By merging sentiment data with economic indicators like **unemployment rates**, we explored whether areas with higher economic pressure exhibited different sentiment patterns. This multi-dimensional approach provides a much richer context than text analysis alone.

---

## Visualizations & Findings

The analysis produced several key insights:
- **Sentiment Distribution:** A breakdown of public mood during the protest period.
- **Geographic Trends:** How sentiment varies across different Kenyan counties (e.g., Nairobi vs. Kisumu).
- **Economic Correlation:** Analyzing the relationship between county-level unemployment and sentiment polarity.

*(Visualizations can be found in the `data/` directory)*

- `sentiment_distribution.png`: Overall public mood.
- `sentiment_by_county.png`: Regional sentiment variations.
- `correlation_analysis.png`: Sentiment vs. Unemployment/Internet penetration.
- `wordcloud.png`: Prevailing themes and topics.

---

## How to Run
1. **Install Dependencies:**
   ```bash
   pip install -r requirements.txt
   ```
2. **Generate Synthetic Data:**
   ```bash
   python src/generate_data.py
   ```
3. **Run Sentiment Analysis:**
   ```bash
   python src/process_sentiment.py
   ```
4. **Generate Visualizations:**
   ```bash
   python src/visualize.py
   ```

## Technologies Used
- **Language:** Python
- **Libraries:** Pandas, NumPy, NLTK, TextBlob, Matplotlib, Seaborn, Scikit-learn, WordCloud
