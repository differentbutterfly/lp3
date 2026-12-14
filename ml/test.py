import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt
from sklearn.metrics import accuracy_score,recall_score,precision_score,confusion_matrix
from sklearn.neighbors import KNeighborsClassifier
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split


df = pd.read_csv("diabetes.csv")

print(df.head())
print(df.columns)
print(df.shape)


col = ['Glucose','BloodPressure' , 'SkinThickness','Insulin','BMI']

for c in col:
    df[c] = df[c].replace(0,df[c].median())

print("missing values, ",df.isnull().sum())

X = df.drop('Outcome',axis=1)
y = df['Outcome']

x_train,x_test,y_train,y_test = train_test_split(X,y,test_size = 0.2,random_state = 42)

scaler = StandardScaler()
x_train = scaler.fit_transform(x_train)
x_test = scaler.transform(x_test)

k = int(input("enter no of k "))

knn = KNeighborsClassifier(n_neighbors=k)
knn.fit(x_train,y_train)
y_pred = knn.predict(x_test)

cm = confusion_matrix(y_test,y_pred)
acc = accuracy_score(y_test,y_pred)

print("confusin matrix = ",cm)
print("accuracy  = ",acc)
print("Error Rate:", round(1 - acc, 4))
print("precision",round(precision_score(y_test,y_pred),4))
print("recall_score",round(recall_score(y_test,y_pred),4))



plt.figure(figsize=(5, 4))
sns.heatmap(cm, annot=True, fmt='d', cmap='Blues')
plt.title('Confusion Matrix')
plt.xlabel('Predicted')
plt.ylabel('Actual')
plt.show()

kVal = range(1,21)
acc = []

for i in kVal:

    model = KNeighborsClassifier(n_neighbors=i)
    model.fit(x_train,y_train)
    y_pred = model.predict(x_test)
    acc.append(accuracy_score(y_test,y_pred))


plt.figure(figsize=(6, 4))
plt.plot(kVal, acc, marker='o')
plt.title('Accuracy vs k')
plt.xlabel('k')
plt.ylabel('Accuracy')
plt.show()