import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# Print library versions
print("NumPy version:", np.__version__)
print("Pandas version:", pd.__version__)

# Create a small DataFrame
df = pd.DataFrame({
    "x": [1, 2, 3, 4],
    "y": [1, 4, 9, 16]
})

print("\nDataFrame:")
print(df)

# Plot the data
df.plot(x="x", y="y", title="Test Plot")
plt.show()