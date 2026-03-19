import pandas as pd
import os
import matplotlib.pyplot as plt

# Get the directory where this .py script is located
script_dir = os.path.dirname(os.path.abspath(__file__))
csv_path = os.path.join(script_dir, 'online_gaming_behavior_insights.csv')
df = pd.read_csv(csv_path)

# Select meaningful numeric columns for averaging
numeric_cols = ['Age', 'PlayTimeHours', 'SessionsPerWeek',
                'AvgSessionDurationMinutes', 'PlayerLevel', 'AchievementsUnlocked']

averages = df[numeric_cols].mean()


plt.figure(figsize=(10, 6))
plt.bar(averages.index, averages.values, color='teal', edgecolor='black')
plt.title('Average Player Engagement Metrics')
plt.xlabel('Metric')
plt.ylabel('Average Value')
plt.xticks(rotation=45, ha='right')
plt.tight_layout()
plt.savefig('metrics.png')
plt.show()