import matplotlib.pyplot as plt
import numpy as np
import matplotlib.patches as mpatches

# Set random seed for reproducibility
np.random.seed(42)

# Create figure with subplots
fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(10, 10), height_ratios=[2, 1])

# Generate population data (normal distribution)
population_mean = 100
population_std = 15
population_size = 10000
population = np.random.normal(population_mean, population_std, population_size)

# Plot population distribution
ax1.hist(population, bins=50, alpha=0.6, color='lightblue', edgecolor='black', 
         label='Population', density=True)

# Overlay normal curve
x = np.linspace(population.min(), population.max(), 100)
# Manual normal distribution PDF
pdf = (1/(population_std * np.sqrt(2*np.pi))) * np.exp(-0.5*((x-population_mean)/population_std)**2)
ax1.plot(x, pdf, 'b-', linewidth=2, label='Population Distribution')

# Generate and plot samples
sample_sizes = [30, 50, 100]
colors = ['red', 'green', 'orange']
sample_data = []

for i, (n, color) in enumerate(zip(sample_sizes, colors)):
    # Draw sample
    sample = np.random.choice(population, size=n, replace=False)
    sample_data.append(sample)
    
    # Plot sample distribution
    ax1.hist(sample, bins=20, alpha=0.4, color=color, edgecolor='black',
             label=f'Sample {i+1} (n={n})', density=True)

# Add labels and title for top plot
ax1.set_xlabel('Value', fontsize=12)
ax1.set_ylabel('Density', fontsize=12)
ax1.set_title('Population Distribution with Overlapping Samples', fontsize=16, fontweight='bold')
ax1.legend(loc='upper right')
ax1.grid(True, alpha=0.3)

# Bottom plot: Show sample means
sample_means = [np.mean(sample) for sample in sample_data]

# Plot sample means
for i, (mean, color, n) in enumerate(zip(sample_means, colors, sample_sizes)):
    ax2.axvline(mean, color=color, linewidth=3, alpha=0.8, 
                label=f'Sample {i+1} mean (n={n}): {mean:.2f}')

# Plot population mean
ax2.axvline(population_mean, color='blue', linewidth=3, linestyle='--',
            label=f'Population mean: {population_mean}')

# Add confidence intervals for each sample
for i, (sample, color) in enumerate(zip(sample_data, colors)):
    mean = np.mean(sample)
    # Standard error of the mean
    sem = np.std(sample, ddof=1) / np.sqrt(len(sample))
    # Using z-score for 95% CI (1.96)
    margin = 1.96 * sem
    ci = (mean - margin, mean + margin)
    ax2.fill_betweenx([0, 1], ci[0], ci[1], alpha=0.2, color=color)

# Format bottom plot
ax2.set_xlim(85, 115)
ax2.set_ylim(0, 1)
ax2.set_xlabel('Value', fontsize=12)
ax2.set_title('Sample Means with 95% Confidence Intervals', fontsize=14, fontweight='bold')
ax2.legend(loc='upper right')
ax2.grid(True, alpha=0.3)
ax2.set_yticks([])

# Add text annotations
textstr = '\n'.join([
    'Key Concepts:',
    '• Population: The entire group of interest',
    '• Sample: A subset drawn from the population',
    '• Sampling variability: Different samples yield different statistics',
    '• Larger samples tend to be more representative'
])
props = dict(boxstyle='round', facecolor='wheat', alpha=0.5)
fig.text(0.02, 0.02, textstr, fontsize=10, verticalalignment='bottom',
         bbox=props)

plt.tight_layout()
plt.savefig('inference_statistics_diagram.png', dpi=300, bbox_inches='tight')
plt.savefig('inference_statistics_diagram.pdf', bbox_inches='tight')
print("Diagrams saved as inference_statistics_diagram.png and inference_statistics_diagram.pdf")