#!/usr/bin/env python3
"""
Enhanced Nutrient Prediction Accuracy Parser
Evaluates nutrient predictions against ground truth using EU Regulation 1169/2011 tolerances.
Includes detailed analysis and export capabilities.
"""

import json
import sys
import csv
from typing import Dict, List, Tuple, Optional
from pathlib import Path
from dataclasses import dataclass, asdict


@dataclass
class NutrientStats:
    """Statistics for a single nutrient."""
    nutrient_name: str
    total_instances: int
    within_tolerance: int
    accuracy: float
    mean_absolute_error: float
    median_absolute_error: float
    max_error: float
    min_error: float


def check_protein_sugar_tolerance(true_value: float, predicted_value: float) -> bool:
    """
    Check if protein or sugar prediction is within tolerance.
    
    Rules (Eq. 2):
    - If t_i <= 10: d_i <= 2
    - If 10 < t_i <= 40: d_i <= 0.2 * t_i
    - If t_i > 40: d_i <= 8
    """
    d_i = abs(true_value - predicted_value)
    
    if true_value <= 10:
        return d_i <= 2
    elif true_value <= 40:
        return d_i <= 0.2 * true_value
    else:
        return d_i <= 8


def check_fat_tolerance(true_value: float, predicted_value: float) -> bool:
    """
    Check if fat prediction is within tolerance.
    
    Rules (Eq. 2):
    - If t_i <= 10: d_i <= 1.5
    - If 10 < t_i <= 40: d_i <= 0.2 * t_i
    - If t_i > 40: d_i <= 8
    """
    d_i = abs(true_value - predicted_value)
    
    if true_value <= 10:
        return d_i <= 1.5
    elif true_value <= 40:
        return d_i <= 0.2 * true_value
    else:
        return d_i <= 8


def check_saturates_tolerance(true_value: float, predicted_value: float) -> bool:
    """
    Check if saturates prediction is within tolerance.
    
    Rules (Eq. 3):
    - If t_i < 4: d_i <= 0.8
    - If t_i >= 4: d_i <= 0.2 * t_i
    """
    d_i = abs(true_value - predicted_value)
    
    if true_value < 4:
        return d_i <= 0.8
    else:
        return d_i <= 0.2 * true_value


def check_nutrient_tolerance(nutrient_name: str, true_value: float, predicted_value: float) -> bool:
    """Check if a nutrient prediction is within tolerance based on its type."""
    if nutrient_name in ['protein_g', 'sugars_g']:
        return check_protein_sugar_tolerance(true_value, predicted_value)
    elif nutrient_name == 'fat_g':
        return check_fat_tolerance(true_value, predicted_value)
    elif nutrient_name == 'saturates_g':
        return check_saturates_tolerance(true_value, predicted_value)
    else:
        return None


def load_json_file(filepath: str) -> List[Dict]:
    """Load and parse a JSON file."""
    with open(filepath, 'r', encoding='utf-8') as f:
        return json.load(f)


def calculate_statistics(errors: List[float]) -> Dict[str, float]:
    """Calculate statistical measures from a list of errors."""
    if not errors:
        return {'mean': 0, 'median': 0, 'max': 0, 'min': 0}
    
    sorted_errors = sorted(errors)
    n = len(sorted_errors)
    
    return {
        'mean': sum(sorted_errors) / n,
        'median': sorted_errors[n // 2] if n % 2 == 1 else (sorted_errors[n // 2 - 1] + sorted_errors[n // 2]) / 2,
        'max': sorted_errors[-1],
        'min': sorted_errors[0]
    }


def calculate_accuracy_detailed(predictions_file: str, ground_truth_file: str, 
                                output_csv: Optional[str] = None) -> Dict[str, NutrientStats]:
    """
    Calculate detailed accuracy metrics for each nutrient.
    
    Args:
        predictions_file: Path to predictions JSON file
        ground_truth_file: Path to ground truth JSON file
        output_csv: Optional path to save detailed results as CSV
        
    Returns:
        Dictionary with detailed statistics for each nutrient
    """
    # Load data
    print(f"Loading predictions from: {predictions_file}")
    predictions = load_json_file(predictions_file)
    
    print(f"Loading ground truth from: {ground_truth_file}")
    ground_truth = load_json_file(ground_truth_file)
    
    # Create a dictionary for quick lookup
    gt_dict = {entry['case_id']: entry for entry in ground_truth}
    
    # Initialize data structures
    nutrients = ['protein_g', 'sugars_g', 'fat_g', 'saturates_g']
    nutrient_data = {nutrient: {'scores': [], 'errors': [], 'details': []} for nutrient in nutrients}
    
    # Track statistics
    matched_cases = 0
    unmatched_cases = []
    
    # Process each prediction
    for pred_entry in predictions:
        case_id = pred_entry['case_id']
        
        if case_id not in gt_dict:
            unmatched_cases.append(case_id)
            continue
        
        matched_cases += 1
        gt_entry = gt_dict[case_id]
        
        pred_nutrients = pred_entry['nutrients_per_100g']
        gt_nutrients = gt_entry['nutrients_per_100g']
        
        # Check tolerance for each nutrient
        for nutrient in nutrients:
            if nutrient in pred_nutrients and nutrient in gt_nutrients:
                pred_value = pred_nutrients[nutrient]
                true_value = gt_nutrients[nutrient]
                error = abs(true_value - pred_value)
                
                is_allowed = check_nutrient_tolerance(nutrient, true_value, pred_value)
                
                if is_allowed is not None:
                    nutrient_data[nutrient]['scores'].append(1 if is_allowed else 0)
                    nutrient_data[nutrient]['errors'].append(error)
                    nutrient_data[nutrient]['details'].append({
                        'case_id': case_id,
                        'true_value': true_value,
                        'predicted_value': pred_value,
                        'error': error,
                        'within_tolerance': is_allowed
                    })
    
    # Calculate statistics for each nutrient
    nutrient_stats = {}
    for nutrient, data in nutrient_data.items():
        scores = data['scores']
        errors = data['errors']
        
        if len(scores) > 0:
            stats_dict = calculate_statistics(errors)
            nutrient_stats[nutrient] = NutrientStats(
                nutrient_name=nutrient,
                total_instances=len(scores),
                within_tolerance=sum(scores),
                accuracy=sum(scores) / len(scores),
                mean_absolute_error=stats_dict['mean'],
                median_absolute_error=stats_dict['median'],
                max_error=stats_dict['max'],
                min_error=stats_dict['min']
            )
    
    # Print detailed statistics
    print(f"\n{'='*70}")
    print(f"Evaluation Statistics")
    print(f"{'='*70}")
    print(f"Total predictions: {len(predictions)}")
    print(f"Matched cases: {matched_cases}")
    print(f"Unmatched cases: {len(unmatched_cases)}")
    
    print(f"\n{'='*70}")
    print(f"Detailed Accuracy Results (EU Regulation 1169/2011)")
    print(f"{'='*70}")
    
    for nutrient, stats in nutrient_stats.items():
        nutrient_display = nutrient.replace('_', ' ').title()
        print(f"\n{nutrient_display}:")
        print(f"  Accuracy:              {stats.accuracy:.4f} ({stats.accuracy*100:.2f}%)")
        print(f"  Within tolerance:      {stats.within_tolerance:,} / {stats.total_instances:,}")
        print(f"  Mean Absolute Error:   {stats.mean_absolute_error:.4f}")
        print(f"  Median Absolute Error: {stats.median_absolute_error:.4f}")
        print(f"  Max Error:             {stats.max_error:.4f}")
        print(f"  Min Error:             {stats.min_error:.4f}")
    
    # Calculate overall accuracy
    all_scores = []
    for data in nutrient_data.values():
        all_scores.extend(data['scores'])
    
    if len(all_scores) > 0:
        overall_accuracy = sum(all_scores) / len(all_scores)
        print(f"\n{'='*70}")
        print(f"Overall Accuracy:      {overall_accuracy:.4f} ({overall_accuracy*100:.2f}%)")
        print(f"Total evaluations:     {len(all_scores):,}")
        print(f"Within tolerance:      {sum(all_scores):,}")
        print(f"{'='*70}")
    
    # Save to CSV if requested
    if output_csv:
        save_results_to_csv(nutrient_stats, output_csv)
        print(f"\nResults saved to: {output_csv}")
    
    return nutrient_stats


def save_results_to_csv(nutrient_stats: Dict[str, NutrientStats], output_file: str):
    """Save nutrient statistics to a CSV file."""
    with open(output_file, 'w', newline='', encoding='utf-8') as f:
        if not nutrient_stats:
            return
        
        fieldnames = list(asdict(next(iter(nutrient_stats.values()))).keys())
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        
        writer.writeheader()
        for stats in nutrient_stats.values():
            writer.writerow(asdict(stats))


def main():
    """Main function to parse command line arguments and run evaluation."""
    if len(sys.argv) < 3 or len(sys.argv) > 4:
        print("Usage: python nutrient_accuracy_parser_enhanced.py <predictions_file> <ground_truth_file> [output_csv]")
        print("\nExample:")
        print("  python nutrient_accuracy_parser_enhanced.py prediction.json ground_truth.json")
        print("  python nutrient_accuracy_parser_enhanced.py prediction.json ground_truth.json results.csv")
        sys.exit(1)
    
    predictions_file = sys.argv[1]
    ground_truth_file = sys.argv[2]
    output_csv = sys.argv[3] if len(sys.argv) == 4 else None
    
    # Check if files exist
    if not Path(predictions_file).exists():
        print(f"Error: Predictions file not found: {predictions_file}")
        sys.exit(1)
    
    if not Path(ground_truth_file).exists():
        print(f"Error: Ground truth file not found: {ground_truth_file}")
        sys.exit(1)
    
    # Calculate accuracy with detailed statistics
    nutrient_stats = calculate_accuracy_detailed(predictions_file, ground_truth_file, output_csv)
    
    return nutrient_stats


if __name__ == "__main__":
    main()
