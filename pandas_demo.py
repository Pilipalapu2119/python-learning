# pandas_demo.py
import pandas as pd

data = {
    "name": ["Alice", "Bob", "Charlie"],
    "score": [85, 92, 78],
    "age": [20, 22, 19]
}
df = pd.DataFrame(data)
print(df)
print(f"平均分: {df['score'].mean()}")
