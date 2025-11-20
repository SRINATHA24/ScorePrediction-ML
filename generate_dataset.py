import pandas as pd

data = {
    "Hours": [1.5, 2.5, 3.0, 3.2, 3.5, 4.5, 5.0, 5.1, 6.0, 6.9, 7.8, 8.5, 9.2],
    "Scores": [20, 21, 24, 27, 30, 41, 42, 47, 60, 76, 86, 75, 88]
}

df = pd.DataFrame(data)
df.to_csv("student_scores.csv", index=False)

print("Dataset created successfully!")
