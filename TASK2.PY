import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd

# Load dataset (Titanic comes with seaborn)
titanic = sns.load_dataset("titanic")

# --- 1. Basic info ---
print(titanic.head())
print(titanic.info())
print(titanic.isnull().sum())   # check missing values

# --- 2. Simple data cleaning ---
titanic['age'].fillna(titanic['age'].median(), inplace=True)
titanic['embarked'].fillna(titanic['embarked'].mode()[0], inplace=True)

# --- 3. EDA (Exploratory Data Analysis) ---

# Survival count
sns.countplot(x="survived", data=titanic)
plt.title("Survival Count")
plt.show()

# Survival by gender
sns.countplot(x="sex", hue="survived", data=titanic)
plt.title("Survival by Gender")
plt.show()

# Age distribution
sns.histplot(titanic["age"], bins=20, kde=True)
plt.title("Age Distribution")
plt.show()

# Survival by class
sns.countplot(x="class", hue="survived", data=titanic)
plt.title("Survival by Passenger Class")
plt.show()
