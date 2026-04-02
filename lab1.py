import numpy as np
sample_sizes = [30, 50, 100, 200]
confidence_intervals = []
for size in sample_sizes:
    sample = np.random.choice(test_scores, size=size, replace=False)
    sample_mean = np.mean(sample)
    sample_std = np.std(sample, ddof=1)
    std_error = sample_std / np.sqrt(size)
    ci = (sample_mean - z_value * std_error, sample_mean + z_value * std_error)
    confidence_intervals.append(ci)
# Plotting confidence intervals for different sample sizes
plt.figure(figsize=(8, 5))
for i, ci in enumerate(confidence_intervals):
    plt.errorbar(x=i, y=(ci[0] + ci[1]) / 2, yerr=(ci[1] - ci[0]) / 2, fmt='o', capsize=5, label=f'Sample size {sample_sizes[i]}')

plt.axhline(population_mean, color='r', linestyle='--', label='True Population Mean')
plt.xticks(range(len(sample_sizes)), sample_sizes)
plt.xlabel('Sample Size')
plt.ylabel('Mean Test Score')
plt.title('Confidence Intervals for Different Sample Sizes')
plt.legend()
plt.show()
