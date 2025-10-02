import matplotlib.pyplot as plt

ages = [18, 22, 25, 30, 22, 28, 35, 40, 22, 30, 45, 50, 28, 30, 32]
genders = ['Male', 'Female', 'Male', 'Female', 'Male', 'Male', 'Female',
           'Female', 'Male', 'Female', 'Male', 'Female', 'Female', 'Male', 'Male']

# Age histogram
plt.hist(ages, bins=6, edgecolor='black')
plt.title("Age Distribution")
plt.xlabel("Age")
plt.ylabel("Frequency")
plt.show()

# Gender bar chart
from collections import Counter
gender_counts = Counter(genders)
plt.bar(gender_counts.keys(), gender_counts.values(), color=['skyblue', 'salmon'])
plt.title("Gender Distribution")
plt.xlabel("Gender")
plt.ylabel("Count")
plt.show()
