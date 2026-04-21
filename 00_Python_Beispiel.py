import pandas as pd
import matplotlib.pyplot as plt

# Load CSV file
data = pd.read_csv('00_Python_Beispiel.csv')

# Plotting
plt.figure(figsize=(8,5))
plt.plot(data['Month'], data['Sales'], marker='o', color='blue', linestyle='-')
plt.title('Monthly Sales')
plt.xlabel('Month')
plt.ylabel('Sales')
plt.grid(True)
plt.tight_layout()
plt.savefig('out/00_Python_Beispiel.png', dpi=400)
plt.savefig('out/00_Python_Beispiel.pdf')
