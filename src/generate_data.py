import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta

# Set seed for reproducibility
np.random.seed(42)
random.seed(42)

# 1. Social Media Data Generation
def generate_social_media_data(num_records=1000):
    hashtags = ["#RejectFinanceBill2024", "#KenyaProtests", "#GenZKenya", "#OccupyParliament"]
    texts = [
        "We deserve better governance and lower taxes. {hashtag}",
        "The youth have spoken! We need change now. {hashtag}",
        "Watching the developments closely. Important times for Kenya. {hashtag}",
        "Not sure about these protests, hope everyone stays safe. {hashtag}",
        "The cost of living is too high, something must be done. {hashtag}",
        "Peaceful protests are a constitutional right. {hashtag}",
        "I support the movement for a better future. {hashtag}",
        "This is a historic moment for our generation. {hashtag}",
        "Kenya is our home, let's build it together. {hashtag}",
        "Frustrated with the current state of affairs. {hashtag}"
    ]

    counties = ["Nairobi", "Mombasa", "Kisumu", "Nakuru", "Eldoret", "Nyeri", "Kiambu", "Machakos"]

    data = []
    start_date = datetime(2024, 6, 1)
    for i in range(num_records):
        date = start_date + timedelta(days=random.randint(0, 30), hours=random.randint(0, 23))
        text = random.choice(texts).format(hashtag=random.choice(hashtags))
        county = random.choice(counties)
        user_id = f"user_{random.randint(1000, 9999)}"
        data.append([user_id, date, text, county])

    df = pd.DataFrame(data, columns=["user_id", "timestamp", "text", "county"])
    return df

# 2. Demographic & Economic Data Generation
def generate_county_stats():
    counties = ["Nairobi", "Mombasa", "Kisumu", "Nakuru", "Eldoret", "Nyeri", "Kiambu", "Machakos"]
    data = []
    for county in counties:
        pop_density = random.randint(200, 6000)
        median_age = random.randint(19, 25) # Gen Z focus
        unemployment_rate = round(random.uniform(10.0, 25.0), 2)
        avg_income = random.randint(20000, 80000)
        internet_penetration = round(random.uniform(30.0, 85.0), 2)
        data.append([county, pop_density, median_age, unemployment_rate, avg_income, internet_penetration])

    df = pd.DataFrame(data, columns=[
        "county", "pop_density", "median_age", "unemployment_rate", "avg_income", "internet_penetration"
    ])
    return df

if __name__ == "__main__":
    social_df = generate_social_media_data(1500)
    social_df.to_csv("data/social_media_data.csv", index=False)

    stats_df = generate_county_stats()
    stats_df.to_csv("data/county_stats.csv", index=False)

    print("Synthetic datasets generated in data/ folder.")
