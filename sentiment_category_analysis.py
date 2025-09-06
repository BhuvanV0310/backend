import pandas as pd
import matplotlib.pyplot as plt

# Load the sentiment analyzed CSV
df = pd.read_csv('data_with_sentiment.csv')

# Group by category and sentiment, count entries
grouped = df.groupby(['category', 'sentiment']).size().unstack(fill_value=0)

# Plot stacked bar chart
grouped.plot(kind='bar', stacked=True, figsize=(12, 6))

plt.title('Sentiment Distribution by Category')
plt.xlabel('Category')
plt.ylabel('Number of Reviews')
plt.legend(title='Sentiment')
plt.tight_layout()
plt.savefig('sentiment_by_category.png')
plt.show()
