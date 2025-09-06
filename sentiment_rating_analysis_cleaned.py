import pandas as pd
import matplotlib.pyplot as plt

# Load the cleaned sentiment data
df = pd.read_csv('data_with_sentiment_cleaned.csv')

# Group by rating and sentiment, count number of occurrences
grouped = df.groupby(['rating', 'sentiment']).size().unstack(fill_value=0)

# Plot stacked bar chart
grouped.plot(kind='bar', stacked=True, figsize=(10,6))

plt.title('Sentiment Distribution by Rating (Cleaned Text)')
plt.xlabel('Rating')
plt.ylabel('Number of Reviews')
plt.legend(title='Sentiment')
plt.tight_layout()
plt.savefig('sentiment_by_rating_cleaned.png')
plt.show()
