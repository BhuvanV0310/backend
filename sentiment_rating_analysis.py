import pandas as pd
import matplotlib
matplotlib.use('TkAgg')  # Force matplotlib backend to show plots
import matplotlib.pyplot as plt

# Load CSV
df = pd.read_csv('data_with_sentiment.csv')
print("Columns in dataset:", df.columns)

# Group by rating and sentiment, count entries
grouped = df.groupby(['rating', 'sentiment']).size().unstack(fill_value=0)
print("Grouped data:")
print(grouped)

# Plot bar chart
grouped.plot(kind='bar', stacked=True, figsize=(10, 6))
plt.title('Sentiment Distribution by Rating')
plt.xlabel('Rating')
plt.ylabel('Number of Reviews')
plt.legend(title='Sentiment')
plt.tight_layout()

plt.savefig('sentiment_by_rating.png')
plt.show()
