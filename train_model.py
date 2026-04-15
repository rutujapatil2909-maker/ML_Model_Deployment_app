import pickle
from sklearn.linear_model import LinearRegression

# data
X = [[1],[2],[3],[4]]
y = [10,20,30,40]

# train
model = LinearRegression()
model.fit(X, y)

# save model
with open("model.pkl", "wb") as f:
    pickle.dump(model, f)

print("Model saved successfully!")