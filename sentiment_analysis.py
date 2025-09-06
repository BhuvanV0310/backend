import pandas as pd
from textblob import TextBlob

# Load your dataset
df = pd.read_csv('data.csv')

# Optional: Print column names to verify
print(df.columns)

# Function to calculate sentiment polarity
def get_sentiment(text):
    return TextBlob(text).sentiment.polarity

# Apply sentiment analysis on the correct column
df['sentiment_score'] = df['text_'].apply(get_sentiment)

# Classify sentiment based on polarity score
def classify_sentiment(score):
    if score > 0:
        return 'positive'
    elif score == 0:
        return 'neutral'
    else:
        return 'negative'

df['sentiment'] = df['sentiment_score'].apply(classify_sentiment)

# Save the results to a new CSV file
df.to_csv('data_with_sentiment.csv', index=False)

print("Sentiment analysis completed. Results saved to 'data_with_sentiment.csv'.")
