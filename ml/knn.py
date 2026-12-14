
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import confusion_matrix, accuracy_score, precision_score, recall_score
# ---------------------------------------------------------------
# 2. LOAD DATASET
# ---------------------------------------------------------------
df = pd.read_csv("diabetes.csv")
print("Dataset shape:", df.shape)
print(df.head())
# ---------------------------------------------------------------
# 3. PREPROCESS DATA
# ---------------------------------------------------------------

# 0 is invalid in these columns, replace with median
cols = ['Glucose', 'BloodPressure', 'SkinThickness', 'Insulin', 'BMI']
for c in cols:
    df[c] = df[c].replace(0, df[c].median())

print("Missing values:\n", df.isnull().sum())

X = df.drop('Outcome', axis=1)
y = df['Outcome']
# ---------------------------------------------------------------
# 4. SPLIT AND SCALE DATA
# ---------------------------------------------------------------
x_train, x_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

scaler = StandardScaler()
x_train = scaler.fit_transform(x_train)
x_test = scaler.transform(x_test)
# ---------------------------------------------------------------
# 5. TRAIN KNN
# ---------------------------------------------------------------
k = int(input("Enter value of k: "))

knn = KNeighborsClassifier(n_neighbors=k)
knn.fit(x_train, y_train)
y_pred = knn.predict(x_test)
# ---------------------------------------------------------------
# 6. EVALUATE MODEL
# ---------------------------------------------------------------
cm = confusion_matrix(y_test, y_pred)
acc = accuracy_score(y_test, y_pred)

print("Confusion Matrix:\n", cm)
print("Accuracy  :", round(acc, 4))
print("Error Rate:", round(1 - acc, 4))
print("Precision :", round(precision_score(y_test, y_pred), 4))
print("Recall    :", round(recall_score(y_test, y_pred), 4))

# Plot confusion matrix
plt.figure(figsize=(5, 4))
sns.heatmap(cm, annot=True, fmt='d', cmap='Blues')
plt.title('Confusion Matrix')
plt.xlabel('Predicted')
plt.ylabel('Actual')
plt.show()
# ---------------------------------------------------------------
# 7. CHOOSE BEST K
# ---------------------------------------------------------------
k_values = range(1, 21)
accuracies = []

for i in k_values:
    model = KNeighborsClassifier(n_neighbors=i)
    model.fit(x_train, y_train)
    accuracies.append(accuracy_score(y_test, model.predict(x_test)))

plt.figure(figsize=(6, 4))
plt.plot(k_values, accuracies, marker='o')
plt.title('Accuracy vs k')
plt.xlabel('k')
plt.ylabel('Accuracy')
plt.show()

print("Best k:", k_values[accuracies.index(max(accuracies))])