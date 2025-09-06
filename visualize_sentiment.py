import pandas as pd
import matplotlib.pyplot as plt

# Load the sentiment analyzed CSV
df = pd.read_csv('data_with_sentiment.csv')

# Count sentiment categories
sentiment_counts = df['sentiment'].value_counts()

# Plot a pie chart of sentiment distribution
plt.figure(figsize=(6, 6))
plt.pie(sentiment_counts, labels=sentiment_counts.index, autopct='%1.1f%%', startangle=140)
plt.title('Sentiment Distribution')
print(plt.show())
