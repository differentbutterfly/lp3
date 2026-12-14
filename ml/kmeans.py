import pandas as pd
import matplotlib.pyplot as plt
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score
from scipy.cluster.hierarchy import linkage, dendrogram, fcluster

df = pd.read_csv("sales_data_sample.csv",encoding="latin1")
print("shape of data: ",df.shape)

print(df.head())
print(df.columns)
print(df.dtypes)


cols = ["QUANTITYORDERED","PRICEEACH","SALES","MSRP"]

print(df[cols].isnull().sum())

X_scaled = StandardScaler().fit_transform(df[cols])

wcss = []
for k in range(1,11):
    km = KMeans(n_clusters=k,random_state=42,n_init=10)
    km.fit(X_scaled)
    wcss.append(km.inertia_)

plt.figure(figsize=(6,4))
plt.plot(range(1,11),wcss,marker="o")
plt.title("elbow method")
plt.xlabel("no.of clusters")
plt.ylabel("WCSS")
plt.show()

for k in range(2,8):
    labels = KMeans(n_clusters=k,random_state=42,n_init=10).fit_predict(X_scaled)
    print("K = ",k,"silhoutte score = ",round(silhouette_score(X_scaled,labels),3))

k = 3
kmeans = KMeans(n_clusters=k,random_state=42,n_init=10)
df["KMeans_cluster"] = kmeans.fit_predict(X_scaled)

print("\ncluster counts ",df["KMeans_cluster"].value_counts())
print("\ncluster means ",df.groupby("KMeans_cluster")[cols].mean())

plt.scatter(df["SALES"], df["PRICEEACH"], c=df["KMeans_cluster"], cmap="viridis")
plt.title("K-Means Clustering")
plt.xlabel("SALES")
plt.ylabel("PRICEEACH")
plt.show()

Z = linkage(X_scaled, method="ward")

plt.figure(figsize=(10, 5))
dendrogram(Z, truncate_mode="lastp", p=30)
plt.title("Hierarchical Clustering Dendrogram (truncated)")
plt.xlabel("Cluster (size)")
plt.ylabel("Distance")
plt.show()

df["Hierarchical_Cluster"] = fcluster(Z, t=k, criterion="maxclust")
print("\nHierarchical counts:\n", df["Hierarchical_Cluster"].value_counts())