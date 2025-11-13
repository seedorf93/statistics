import matplotlib.pyplot as plt
import numpy as np

# Set up the figure
fig, axes = plt.subplots(2, 3, figsize=(15, 10))
axes = axes.flatten()

# Generate sample data
np.random.seed(42)
data = np.random.normal(100, 15, 1000)

# 1. Raw frequency histogram
ax = axes[0]
counts, bins, patches = ax.hist(data, bins=20, color='skyblue', edgecolor='black')
ax.set_title('1. Frequency Histogram\n(Count of observations)', fontsize=12, fontweight='bold')
ax.set_xlabel('Value')
ax.set_ylabel('Frequency (Count)')
ax.grid(True, alpha=0.3)

# Add annotation
total_count = len(data)
ax.text(0.95, 0.95, f'Total count: {total_count}', 
        transform=ax.transAxes, ha='right', va='top', 
        bbox=dict(boxstyle='round', facecolor='wheat'))

# 2. Relative frequency histogram
ax = axes[1]
counts, bins, patches = ax.hist(data, bins=20, color='lightgreen', edgecolor='black', weights=np.ones_like(data)/len(data))
ax.set_title('2. Relative Frequency Histogram\n(Proportion of observations)', fontsize=12, fontweight='bold')
ax.set_xlabel('Value')
ax.set_ylabel('Relative Frequency')
ax.grid(True, alpha=0.3)

# Add annotation
ax.text(0.95, 0.95, 'Heights sum to 1.0', 
        transform=ax.transAxes, ha='right', va='top',
        bbox=dict(boxstyle='round', facecolor='wheat'))

# 3. Density histogram
ax = axes[2]
counts, bins, patches = ax.hist(data, bins=20, color='salmon', edgecolor='black', density=True)
ax.set_title('3. Density Histogram\n(Area = 1)', fontsize=12, fontweight='bold')
ax.set_xlabel('Value')
ax.set_ylabel('Density')
ax.grid(True, alpha=0.3)

# Calculate and show bin width
bin_width = bins[1] - bins[0]
ax.text(0.95, 0.95, f'Bin width: {bin_width:.1f}\nTotal area: 1.0', 
        transform=ax.transAxes, ha='right', va='top',
        bbox=dict(boxstyle='round', facecolor='wheat'))

# 4. Increasing number of bins
ax = axes[3]
ax.hist(data, bins=40, color='lightcoral', edgecolor='black', density=True, alpha=0.7)
ax.set_title('4. More Bins (n=40)\n(Finer granularity)', fontsize=12, fontweight='bold')
ax.set_xlabel('Value')
ax.set_ylabel('Density')
ax.grid(True, alpha=0.3)

# 5. Even more bins
ax = axes[4]
ax.hist(data, bins=100, color='gold', edgecolor='black', density=True, alpha=0.7)
ax.set_title('5. Many Bins (n=100)\n(Approaching continuous)', fontsize=12, fontweight='bold')
ax.set_xlabel('Value')
ax.set_ylabel('Density')
ax.grid(True, alpha=0.3)

# 6. Overlay with theoretical density
ax = axes[5]
ax.hist(data, bins=50, color='lightblue', edgecolor='black', density=True, alpha=0.6, label='Empirical (data)')

# Add theoretical normal curve
x = np.linspace(data.min(), data.max(), 200)
theoretical_density = (1/(15 * np.sqrt(2*np.pi))) * np.exp(-0.5*((x-100)/15)**2)
ax.plot(x, theoretical_density, 'r-', linewidth=3, label='Theoretical (probability)')

ax.set_title('6. Empirical vs Theoretical\n(Statistics meets Probability)', fontsize=12, fontweight='bold')
ax.set_xlabel('Value')
ax.set_ylabel('Density')
ax.legend()
ax.grid(True, alpha=0.3)

# Add main title
fig.suptitle('From Frequency to Density: The Bridge Between Statistics and Probability Theory', 
             fontsize=16, fontweight='bold', y=1.02)

# Add explanatory text
explanation = """
Key Concepts:

1. FREQUENCY (Statistics): Count of observations in each bin
   - Empirical: Based on actual data
   - Y-axis shows counts
   - Total = sample size

2. RELATIVE FREQUENCY: Proportion of observations
   - Divide counts by total n
   - Y-axis shows proportions
   - Heights sum to 1

3. DENSITY (Probability): Area represents probability
   - Divide by bin width
   - Y-axis shows density
   - Total area = 1

The transition: As bins → ∞ and width → 0,
histogram → probability density function
"""

fig.text(0.5, -0.1, explanation, ha='center', va='top', fontsize=11,
         bbox=dict(boxstyle='round,pad=1', facecolor='lightyellow', edgecolor='black'))

plt.tight_layout()
plt.savefig('frequency_to_density_transition.png', dpi=300, bbox_inches='tight')
plt.savefig('frequency_to_density_transition.pdf', bbox_inches='tight')
print("Transition diagram saved!")