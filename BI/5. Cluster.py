#Perform the data clustering algorithm using any Clustering algorithm


from sklearn.datasets import load_iris
from sklearn.cluster import KMeans
import matplotlib.pyplot as plt

# Step 1: Load dataset
data = load_iris()
X = data.data

# Step 2: Apply K-Means
kmeans = KMeans(n_clusters=3, random_state=0)
kmeans.fit(X)

labels = kmeans.labels_
centers = kmeans.cluster_centers_

# Step 3: Plot clusters
for i in range(3):
    plt.scatter(X[labels == i, 0], X[labels == i, 1], label=f'Cluster {i+1}')

# Centroids as RED SQUARES
plt.scatter(centers[:, 0], centers[:, 1], c='red', marker='s', label='Centroids')

# Labels
plt.xlabel("Sepal Length")
plt.ylabel("Sepal Width")
plt.title("K-Means Clustering on Iris Dataset")

# Legend
plt.legend()

plt.show()