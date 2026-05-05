#Perform the data classification algorithm using any Classification algorithm

from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
import matplotlib.pyplot as plt

# Step 1: Load dataset
data = load_iris()
X = data.data[:, :2]   # take 2 features for visualization
y = data.target

# Step 2: Split data
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

# Step 3: Train model
model = LogisticRegression()
model.fit(X_train, y_train)

# Step 4: Predict
y_pred = model.predict(X_test)

# Step 5: Accuracy
accuracy = model.score(X_test, y_test)
print("Accuracy:", accuracy)

# Step 6: Plot classification
plt.scatter(X[:, 0], X[:, 1], c=y)

plt.xlabel("Sepal Length")
plt.ylabel("Sepal Width")
plt.title("Classification using Logistic Regression")

plt.show()