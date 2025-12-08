#!/usr/bin/env python3
"""
Example usage of the nutrient accuracy parsers.
This demonstrates how to use the parsers programmatically in your own code.
"""

from nutrient_accuracy_parser_enhanced import calculate_accuracy_detailed

# Example 1: Basic usage
print("="*70)
print("Example 1: Basic Evaluation")
print("="*70)
stats = calculate_accuracy_detailed(
    predictions_file='prediction.json',
    ground_truth_file='ground_truth.json'
)

# Access individual nutrient statistics
for nutrient, stat in stats.items():
    print(f"\n{nutrient}:")
    print(f"  Accuracy: {stat.accuracy:.2%}")
    print(f"  MAE: {stat.mean_absolute_error:.4f}")

# Example 2: With CSV export
print("\n" + "="*70)
print("Example 2: Evaluation with CSV Export")
print("="*70)
stats = calculate_accuracy_detailed(
    predictions_file='prediction.json',
    ground_truth_file='ground_truth.json',
    output_csv='detailed_results.csv'
)

# Example 3: Programmatic access to specific metrics
print("\n" + "="*70)
print("Example 3: Accessing Specific Metrics")
print("="*70)

if 'protein_g' in stats:
    protein_stats = stats['protein_g']
    print(f"Protein Accuracy: {protein_stats.accuracy:.2%}")
    print(f"Protein instances within tolerance: {protein_stats.within_tolerance:,} / {protein_stats.total_instances:,}")
    print(f"Protein MAE: {protein_stats.mean_absolute_error:.4f}")

# Example 4: Compare nutrients
print("\n" + "="*70)
print("Example 4: Nutrient Comparison")
print("="*70)

nutrients_sorted = sorted(stats.items(), key=lambda x: x[1].accuracy, reverse=True)
print("\nNutrients ranked by accuracy:")
for i, (nutrient, stat) in enumerate(nutrients_sorted, 1):
    print(f"{i}. {nutrient.replace('_', ' ').title():15s}: {stat.accuracy:.2%}")

# Example 5: Calculate overall metrics
print("\n" + "="*70)
print("Example 5: Overall Metrics")
print("="*70)

total_instances = sum(stat.total_instances for stat in stats.values())
total_within_tolerance = sum(stat.within_tolerance for stat in stats.values())
overall_accuracy = total_within_tolerance / total_instances if total_instances > 0 else 0

print(f"Total evaluations across all nutrients: {total_instances:,}")
print(f"Total within tolerance: {total_within_tolerance:,}")
print(f"Overall accuracy: {overall_accuracy:.2%}")

# Example 6: Error analysis
print("\n" + "="*70)
print("Example 6: Error Analysis")
print("="*70)

for nutrient, stat in stats.items():
    error_range = stat.max_error - stat.min_error
    print(f"\n{nutrient.replace('_', ' ').title()}:")
    print(f"  Error Range: {stat.min_error:.2f} - {stat.max_error:.2f} (span: {error_range:.2f})")
    print(f"  Median Error: {stat.median_absolute_error:.4f}")
    print(f"  Mean Error: {stat.mean_absolute_error:.4f}")
