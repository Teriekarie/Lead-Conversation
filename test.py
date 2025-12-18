import matplotlib.pyplot as plt
import pandas as pd

print("Testing matplotlib...")
plt.figure()
plt.plot([1, 2, 3], [1, 4, 2])
plt.savefig('test_plot.png')
plt.close()
print("Test plot saved!")

print("Testing pandas...")
df = pd.read_csv('cleaned_lead_data.csv')
print(f"Data loaded: {df.shape}")
print("All tests passed!")