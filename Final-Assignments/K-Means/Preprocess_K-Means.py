from sklearn.metrics import silhouette_score
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
import matplotlib.pyplot as plt
import pandas as pd

df = pd.read_csv("customer_segmentation.csv")
scaler = StandardScaler()
df = scaler.fit_transform(df)
inertias = []
sil_scores = []
k_range = range(2, 11)

# ----------------------------------------------
''' The elbow method and silhouette score are two popular ways to pick the number of clusters (k) 
    in clustering—most commonly K-means—by trading off compactness against overfitting.'''

for k in k_range:
    kmeans = KMeans(n_clusters=k, random_state=42).fit(df)
    inertias.append(kmeans.inertia_)
    sil_scores.append(silhouette_score(df, kmeans.labels_))


fig, ax1 = plt.subplots(figsize=(6, 4))

# Primary y-axis: Inertia (Elbow Method)
ax1.plot(k_range, inertias, 'bo-', label='Inertia (Elbow)')
ax1.set_xlabel('Number of Clusters k')
ax1.set_ylabel('Inertia', color='b')
ax1.tick_params(axis='y', labelcolor='b')

# Secondary y-axis: Silhouette Score
ax2 = ax1.twinx()
ax2.plot(k_range, sil_scores, 'go-', label='Silhouette Score')
ax2.set_ylabel('Silhouette Score', color='g')
ax2.tick_params(axis='y', labelcolor='g')

# Title and layout
plt.title('Elbow Method vs. Silhouette Score')
fig.tight_layout()
lines1, labels1 = ax1.get_legend_handles_labels()
lines2, labels2 = ax2.get_legend_handles_labels()
ax1.legend(lines1 + lines2, labels1 + labels2, loc='upper right')
fig.savefig("figure.png")
plt.show()

