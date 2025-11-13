import matplotlib.pyplot as plt
import numpy as np

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))

# Generate sample data
np.random.seed(42)
data = np.random.normal(100, 15, 500)

# Left plot: Show the mathematical relationship
ax = ax1
bins = np.linspace(70, 130, 13)  # 12 bins
counts, _, patches = ax.hist(data, bins=bins, color='skyblue', edgecolor='black', alpha=0.7)

# Highlight one specific bin
highlight_idx = 6
patches[highlight_idx].set_facecolor('red')
patches[highlight_idx].set_alpha(0.8)

# Get bin information
bin_width = bins[1] - bins[0]
bin_count = counts[highlight_idx]
bin_left = bins[highlight_idx]
bin_right = bins[highlight_idx + 1]
bin_center = (bin_left + bin_right) / 2

# Add annotations
ax.annotate(f'Count = {int(bin_count)}', 
            xy=(bin_center, bin_count), 
            xytext=(bin_center + 10, bin_count + 20),
            arrowprops=dict(arrowstyle='->', color='red', lw=2),
            fontsize=12, ha='center',
            bbox=dict(boxstyle='round', facecolor='yellow'))

ax.text(0.02, 0.98, f'Bin width = {bin_width:.1f}', 
        transform=ax.transAxes, va='top',
        bbox=dict(boxstyle='round', facecolor='lightgreen'))

ax.set_title('Frequency Histogram', fontsize=14, fontweight='bold')
ax.set_xlabel('Value')
ax.set_ylabel('Count (Frequency)')
ax.grid(True, alpha=0.3)

# Right plot: Show density calculation
ax = ax2
_, _, patches = ax.hist(data, bins=bins, density=True, color='salmon', edgecolor='black', alpha=0.7)

# Highlight same bin
patches[highlight_idx].set_facecolor('red')
patches[highlight_idx].set_alpha(0.8)

# Calculate density
density_height = bin_count / (len(data) * bin_width)

# Add annotations
ax.annotate(f'Density = {density_height:.4f}', 
            xy=(bin_center, density_height), 
            xytext=(bin_center + 10, density_height + 0.005),
            arrowprops=dict(arrowstyle='->', color='red', lw=2),
            fontsize=12, ha='center',
            bbox=dict(boxstyle='round', facecolor='yellow'))

# Show the calculation
calculation_text = (f'Density = Count / (n × width)\n'
                   f'= {int(bin_count)} / ({len(data)} × {bin_width:.1f})\n'
                   f'= {density_height:.4f}')
ax.text(0.02, 0.98, calculation_text, 
        transform=ax.transAxes, va='top', fontsize=11,
        bbox=dict(boxstyle='round', facecolor='lightgreen'))

# Show area calculation
area_text = f'Area of red bin:\n{density_height:.4f} × {bin_width:.1f} = {density_height * bin_width:.3f}'
ax.text(0.02, 0.75, area_text, 
        transform=ax.transAxes, va='top', fontsize=11,
        bbox=dict(boxstyle='round', facecolor='lightblue'))

ax.set_title('Density Histogram', fontsize=14, fontweight='bold')
ax.set_xlabel('Value')
ax.set_ylabel('Density')
ax.grid(True, alpha=0.3)

# Main title
fig.suptitle('Mathematical Relationship: Frequency → Density', fontsize=16, fontweight='bold')

# Add mathematical formulas at the bottom
formula_text = r"""
Mathematical Formulas:

Frequency (count):     $f_i = $ number of observations in bin $i$
Relative frequency:    $\frac{f_i}{n}$ where $n$ is total sample size
Density:              $\frac{f_i}{n \cdot w_i}$ where $w_i$ is bin width

Key property: $\sum_{i} \text{density}_i \cdot w_i = 1$ (total area = 1)

As bin width → 0: Histogram → Probability Density Function (PDF)
"""

fig.text(0.5, -0.15, formula_text, ha='center', va='top', fontsize=12,
         bbox=dict(boxstyle='round,pad=1', facecolor='lightyellow', edgecolor='black'))

plt.tight_layout()
plt.savefig('frequency_density_math.png', dpi=300, bbox_inches='tight')
plt.savefig('frequency_density_math.pdf', bbox_inches='tight')
print("Mathematical explanation saved!")