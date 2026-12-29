from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
import matplotlib.pyplot as plt
import pandas as pd

# ----------------------------------------------
# Read Dataset and Scale values
df = pd.read_csv("customer_segmentation.csv")
scaler = StandardScaler()
X_scaled = scaler.fit_transform(df)

# ----------------------------------------------
# Model
# با توجه به پیش پردازش ها  k = 4
model = KMeans(n_clusters=4, random_state=42).fit(X_scaled)

# ----------------------------------------------
# Describe each Cluster Customers
df["cluster"] = model.labels_
print(df.groupby("cluster").mean().round(2))
print(df["cluster"].value_counts())

# ----------------------------------------------
# Plot
from sklearn.decomposition import PCA
pca = PCA(n_components=2)
X_pca = pca.fit_transform(X_scaled)
centers = pca.transform(model.cluster_centers_)

plt.scatter(X_pca[:, 0], X_pca[:, 1], c=model.labels_)
plt.scatter(centers[:, 0], centers[:, 1], c='red', marker='X', s=200)
plt.legend(['Data', 'Centers'])
plt.savefig("clusters_plot.png")
plt.show()

# اگر 2 ویژگی داشتیم :
# centers = model.cluster_centers_
# plt.scatter(X_scaled[:, 0], X_scaled[:, 1], c=model.labels_)
# plt.scatter(centers[:, 0], centers[:, 1], c='red', marker='X', s=200)
# plt.legend(['Data', 'Centers'])
# plt.show()