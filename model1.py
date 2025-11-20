import pandas as pd
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error

# 1. Load CSV file
df = pd.read_csv("student_scores.csv")

# 2. Display first 5 rows
print("Dataset Preview:")
print(df.head())

# 3. Visualize data
plt.scatter(df["Hours"], df["Scores"])
plt.xlabel("Hours Studied")
plt.ylabel("Score")
plt.title("Study Hours vs Score")
plt.savefig('study_hours_vs_score.png')

# 4. Split data into input and output
X = df[["Hours"]]   # input features
y = df["Scores"]    # output

# 5. Train-test split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# 6. Train Linear Regression model
model = LinearRegression()
model.fit(X_train, y_train)

# 7. Predict on test set
y_pred = model.predict(X_test)

# 8. Evaluate model
mae = mean_absolute_error(y_test, y_pred)
print("Mean Absolute Error:", mae)

# 9. Predict score for new hours
hours = pd.DataFrame([[6]], columns=["Hours"])
predicted_score = model.predict(hours)
print(f"Predicted Score for 6 hours: {predicted_score}")
