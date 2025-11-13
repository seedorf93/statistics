import numpy as np
import matplotlib.pyplot as plt

# Generate true left-skewed data
np.random.seed(42)
# Create left-skewed distribution: most values high, few values low
base_data = np.random.beta(3, 1.5, 1000)  # Right-skewed base
data = 100 - 100 * base_data  # Flip to make left-skewed

# Calculate skewness manually
def calculate_skewness(data):
    mean = np.mean(data)
    std = np.std(data, ddof=1)
    n = len(data)
    skewness = (np.sum(((data - mean) / std) ** 3)) / n
    return skewness

# Create the boxplot
plt.figure(figsize=(10, 6))
plt.subplot(1, 2, 1)
box_plot = plt.boxplot(data, vert=True, patch_artist=True)
box_plot['boxes'][0].set_facecolor('lightblue')
plt.title('Boxplot - Rechtsschiefe Verteilung')
plt.ylabel('Werte')
plt.grid(True, alpha=0.3)

# Add histogram for comparison
plt.subplot(1, 2, 2)
plt.hist(data, bins=30, alpha=0.7, color='lightblue', edgecolor='black')
plt.title('Histogramm - Rechtsschiefe Verteilung')
plt.xlabel('Werte')
plt.ylabel('Häufigkeit')
plt.grid(True, alpha=0.3)

plt.tight_layout()
plt.show()

# Calculate statistics
print("Deskriptive Statistiken:")
print(f"Mittelwert: {np.mean(data):.2f}")
print(f"Median: {np.median(data):.2f}")
print(f"Standardabweichung: {np.std(data):.2f}")
print(f"Schiefe (Skewness): {calculate_skewness(data):.2f}")
print(f"Q1 (25. Perzentil): {np.percentile(data, 25):.2f}")
print(f"Q3 (75. Perzentil): {np.percentile(data, 75):.2f}")
print(f"Minimum: {np.min(data):.2f}")
print(f"Maximum: {np.max(data):.2f}")