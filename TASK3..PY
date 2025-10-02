import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier, plot_tree
from sklearn.metrics import accuracy_score, classification_report
import matplotlib.pyplot as plt

# -------------------------
# 1. Create a small offline dataset
# -------------------------
data = {
    'age': [25, 32, 47, 51, 23, 34, 45, 52, 37, 29],
    'job': ['admin', 'technician', 'manager', 'retired', 'student', 'technician', 'manager', 'retired', 'admin', 'admin'],
    'marital': ['single', 'married', 'married', 'widowed', 'single', 'married', 'married', 'widowed', 'single', 'single'],
    'education': ['secondary', 'tertiary', 'tertiary', 'primary', 'secondary', 'secondary', 'tertiary', 'primary', 'secondary', 'tertiary'],
    'balance': [1000, 1500, 2000, 500, 300, 1200, 1800, 700, 900, 1300],
    'y': ['no', 'yes', 'yes', 'no', 'no', 'yes', 'yes', 'no', 'no', 'yes']
}

df = pd.DataFrame(data)

# -------------------------
# 2. Manual Label Encoding
# -------------------------
for col in ['job','marital','education','y']:
    df[col] = df[col].astype('category').cat.codes

# -------------------------
# 3. Features and Target
# -------------------------
X = df.drop('y', axis=1)
y = df['y']

# -------------------------
# 4. Train-test split
# -------------------------
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.3, random_state=42, stratify=y
)

# -------------------------
# 5. Train Decision Tree
# -------------------------
clf = DecisionTreeClassifier(max_depth=3, random_state=42)
clf.fit(X_train, y_train)

# -------------------------
# 6. Evaluate
# -------------------------
y_pred = clf.predict(X_test)
print("Accuracy:", accuracy_score(y_test, y_pred))
print("\nClassification Report:\n", classification_report(y_test, y_pred))

# -------------------------
# 7. Visualize Tree
# -------------------------
plt.figure(figsize=(12,6))
plot_tree(clf, feature_names=X.columns, class_names=['No','Yes'], filled=True, rounded=True, fontsize=10)
plt.show()
