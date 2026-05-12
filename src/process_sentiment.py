import pandas as pd
import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
from textblob import TextBlob
import re

# Download NLTK data
nltk.download('punkt')
nltk.download('stopwords')
nltk.download('punkt_tab')

def clean_text(text):
    # Remove URLs
    text = re.sub(r'http\S+|www\S+|https\S+', '', text, flags=re.MULTILINE)
    # Remove hashtags and mentions
    text = re.sub(r'\@\w+|\#','', text)
    # Remove special characters and numbers
    text = re.sub(r'[^A-Za-z\s]', '', text)
    # Lowercase
    text = text.lower().strip()

    # Tokenize and remove stopwords
    tokens = word_tokenize(text)
    stop_words = set(stopwords.words('english'))
    filtered_tokens = [w for w in tokens if w not in stop_words]

    return " ".join(filtered_tokens)

def get_sentiment(text):
    analysis = TextBlob(text)
    if analysis.sentiment.polarity > 0:
        return 'positive'
    elif analysis.sentiment.polarity == 0:
        return 'neutral'
    else:
        return 'negative'

def process_data():
    # Load data
    social_df = pd.read_csv('data/social_media_data.csv')
    county_df = pd.read_csv('data/county_stats.csv')

    print("Preprocessing text...")
    social_df['cleaned_text'] = social_df['text'].apply(clean_text)

    print("Applying sentiment analysis...")
    social_df['sentiment'] = social_df['cleaned_text'].apply(get_sentiment)

    # Integrate structured and unstructured data
    print("Merging datasets...")
    merged_df = pd.merge(social_df, county_df, on='county', how='left')

    merged_df.to_csv('data/processed_data.csv', index=False)
    print("Processed data saved to data/processed_data.csv")

if __name__ == "__main__":
    process_data()
