import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from wordcloud import WordCloud

def generate_insights():
    df = pd.read_csv('data/processed_data.csv')

    # 1. Sentiment Distribution
    plt.figure(figsize=(8, 6))
    df['sentiment'].value_counts().plot(kind='bar', color=['skyblue', 'salmon', 'lightgreen'])
    plt.title('Overall Sentiment Distribution')
    plt.xlabel('Sentiment')
    plt.ylabel('Count')
    plt.savefig('data/sentiment_distribution.png')
    plt.close()

    # 2. Sentiment by County
    plt.figure(figsize=(12, 6))
    sns.countplot(x='county', hue='sentiment', data=df)
    plt.title('Sentiment Distribution by County')
    plt.xticks(rotation=45)
    plt.savefig('data/sentiment_by_county.png')
    plt.close()

    # 3. Correlation: Sentiment vs Unemployment Rate
    # Convert sentiment to numeric for correlation
    sentiment_map = {'positive': 1, 'neutral': 0, 'negative': -1}
    df['sentiment_score'] = df['sentiment'].map(sentiment_map)

    county_sentiment = df.groupby('county')[['sentiment_score', 'unemployment_rate', 'internet_penetration']].mean()

    plt.figure(figsize=(10, 6))
    sns.scatterplot(x='unemployment_rate', y='sentiment_score', size='internet_penetration', data=county_sentiment)
    plt.title('Unemployment Rate vs Avg Sentiment Score (Size = Internet Penetration)')
    plt.savefig('data/correlation_analysis.png')
    plt.close()

    # 4. Word Cloud
    text = " ".join(df['cleaned_text'].astype(str))
    wordcloud = WordCloud(width=800, height=400, background_color='white').generate(text)
    plt.figure(figsize=(10, 5))
    plt.imshow(wordcloud, interpolation='bilinear')
    plt.axis('off')
    plt.title('Common Themes in Social Media Posts')
    plt.savefig('data/wordcloud.png')
    plt.close()

    print("Insights and visualizations generated in data/ folder.")

if __name__ == "__main__":
    generate_insights()
