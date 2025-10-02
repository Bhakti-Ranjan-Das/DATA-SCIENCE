import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# -------------------------
# 1. Sample Traffic Accident Data
# -------------------------
data = {
    'Accident_ID': range(1, 21),
    'Time_of_Day': ['Morning', 'Afternoon', 'Evening', 'Night', 'Morning',
                    'Afternoon', 'Evening', 'Night', 'Morning', 'Afternoon',
                    'Evening', 'Night', 'Morning', 'Afternoon', 'Evening',
                    'Night', 'Morning', 'Afternoon', 'Evening', 'Night'],
    'Road_Condition': ['Dry','Wet','Wet','Dry','Dry','Snow','Wet','Dry','Wet','Wet',
                       'Dry','Dry','Wet','Wet','Dry','Dry','Wet','Wet','Dry','Snow'],
    'Weather': ['Clear','Rain','Rain','Clear','Clear','Snow','Rain','Clear','Rain','Rain',
                'Clear','Clear','Rain','Rain','Clear','Clear','Rain','Rain','Clear','Snow'],
    'Accident_Severity': ['Minor','Major','Minor','Minor','Major','Major','Minor','Minor','Major','Major',
                          'Minor','Minor','Major','Major','Minor','Minor','Major','Major','Minor','Major'],
    'Latitude': [12.91,12.95,12.97,12.98,12.92,12.94,12.96,12.99,12.91,12.93,
                 12.97,12.98,12.92,12.94,12.96,12.99,12.91,12.93,12.97,12.95],
    'Longitude': [77.56,77.58,77.60,77.61,77.57,77.59,77.62,77.63,77.56,77.58,
                  77.60,77.61,77.57,77.59,77.62,77.63,77.56,77.58,77.60,77.59]
}
df = pd.DataFrame(data)

# -------------------------
# 2. Accidents by Time of Day
# -------------------------
plt.figure(figsize=(6,4))
sns.countplot(data=df, x='Time_of_Day', palette='pastel', order=['Morning','Afternoon','Evening','Night'])
plt.title('Accidents by Time of Day')
plt.ylabel('Number of Accidents')
plt.show()

# -------------------------
# 3. Accidents by Road Condition
# -------------------------
plt.figure(figsize=(6,4))
sns.countplot(data=df, x='Road_Condition', palette='cool')
plt.title('Accidents by Road Condition')
plt.ylabel('Number of Accidents')
plt.show()

# -------------------------
# 4. Accidents by Weather
# -------------------------
plt.figure(figsize=(6,4))
sns.countplot(data=df, x='Weather', palette='Set2')
plt.title('Accidents by Weather')
plt.ylabel('Number of Accidents')
plt.show()

# -------------------------
# 5. Accident Severity by Time of Day
# -------------------------
plt.figure(figsize=(6,4))
sns.countplot(data=df, x='Accident_Severity', hue='Time_of_Day', palette='Set1')
plt.title('Accident Severity by Time of Day')
plt.ylabel('Number of Accidents')
plt.show()

# -------------------------
# 6. Accident Hotspot Visualization
# -------------------------
plt.figure(figsize=(8,6))
plt.scatter(df['Longitude'], df['Latitude'], c='red', alpha=0.6, s=100)
plt.title('Accident Hotspots')
plt.xlabel('Longitude')
plt.ylabel('Latitude')
plt.show()

# -------------------------
# 7. Heatmap: Road Condition vs Weather
# -------------------------
cross_tab = pd.crosstab(df['Road_Condition'], df['Weather'])
plt.figure(figsize=(6,4))
sns.heatmap(cross_tab, annot=True, cmap='YlGnBu')
plt.title('Accidents by Road Condition vs Weather')
plt.show()
