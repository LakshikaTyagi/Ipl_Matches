import pandas as pd 
import numpy as np
import matplotlib.pyplot as plt

data = {
    "Team1": ["KKR","RCB","CSK","MI","MI","CSK","CSK","CSK","KKR","RCB","CSK","CSK","MI","RCB","CSK","MI","KKR","MI","RCB","MI","MI","RCB","CSK","MI","CSK"],
    "Team2": ["MI","CSK","KKR","CSK","CSK","MI","RCB","CSK","RCB","CSK","CSK","MI","RCB","KKR","KKR","MI","RCB","KKR","RCB","MI","MI","KKR","CSK","KKR","RCB"],
    "Winner": ["CSK","RCB","RCB","CSK","MI","RCB","MI","CSK","MI","KKR","MI","MI","MI","MI","CSK","KKR","KKR","MI","RCB","MI","CSK","CSK","MI","CSK","RCB"],
    "Runs": [161,133,137,146,189,219,166,189,214,196,129,168,190,183,209,193,214,197,142,157,173,191,150,215,219]
}

df = pd.DataFrame(data)

print("Dataset:\n", df.head())

total_matches = len(df)
print("\nTotal Matches:", total_matches)

wins = df["Winner"].value_counts()
print("\nWins per Team:\n", wins)


runs_array = np.array(df["Runs"])

mean = np.mean(runs_array)
median = np.median(runs_array)
max = np.max(runs_array)
min = np.min(runs_array)

print("\nMean Runs:", mean)
print("Median Runs:", median)
print("Maximum Runs:", max)
print("Minimum Runs:", min)

# bar chart
plt.figure()
wins.plot(kind='bar')
plt.title("Matches Won by Each Team")
plt.xlabel("Team")
plt.ylabel("Number of Wins")
plt.show()

# histogram
plt.figure()
plt.hist(df["Runs"], bins=10)
plt.title("Distribution of Runs")
plt.xlabel("Runs")
plt.ylabel("Frequency")
plt.show()

print("\nInsights")
teams = pd.concat([df["Team1"], df["Team2"]])
team_counts = teams.value_counts()
avg_runs = df["Runs"].mean()

print("Best Performing Team (Most Wins):", wins.idxmax())

print("Average Runs per Match:", round(avg_runs, 2))

high_scoring = df[df["Runs"] > 200]
print("Number of High Scoring Matches (>200 runs):", len(high_scoring))

print("Most Active Team (Most Matches Played):", team_counts.idxmax())
