#!/usr/bin/env python3
"""
Nutrient Prediction Accuracy Parser
Evaluates nutrient predictions against ground truth using EU Regulation 1169/2011 tolerances.
"""

import json
import sys
from typing import Dict, List, Tuple
from pathlib import Path


def check_protein_sugar_tolerance(true_value: float, predicted_value: float) -> bool:
    """
    Check if protein or sugar prediction is within tolerance.
    
    Rules (Eq. 2):
    - If t_i <= 10: d_i <= 2
    - If 10 < t_i <= 40: d_i <= 0.2 * t_i
    - If t_i > 40: d_i <= 8
    
    Args:
        true_value: Ground truth value
        predicted_value: Model prediction
        
    Returns:
        True if within tolerance, False otherwise
    """
    d_i = abs(true_value - predicted_value)
    
    if true_value <= 10:
        return d_i <= 2
    elif true_value <= 40:
        return d_i <= 0.2 * true_value
    else:  # true_value > 40
        return d_i <= 8


def check_fat_tolerance(true_value: float, predicted_value: float) -> bool:
    """
    Check if fat prediction is within tolerance.
    
    Rules (Eq. 2):
    - If t_i <= 10: d_i <= 1.5
    - If 10 < t_i <= 40: d_i <= 0.2 * t_i
    - If t_i > 40: d_i <= 8
    
    Args:
        true_value: Ground truth value
        predicted_value: Model prediction
        
    Returns:
        True if within tolerance, False otherwise
    """
    d_i = abs(true_value - predicted_value)
    
    if true_value <= 10:
        return d_i <= 1.5
    elif true_value <= 40:
        return d_i <= 0.2 * true_value
    else:  # true_value > 40
        return d_i <= 8


def check_saturates_tolerance(true_value: float, predicted_value: float) -> bool:
    """
    Check if saturates prediction is within tolerance.
    
    Rules (Eq. 3):
    - If t_i < 4: d_i <= 0.8
    - If t_i >= 4: d_i <= 0.2 * t_i
    
    Args:
        true_value: Ground truth value
        predicted_value: Model prediction
        
    Returns:
        True if within tolerance, False otherwise
    """
    d_i = abs(true_value - predicted_value)
    
    if true_value < 4:
        return d_i <= 0.8
    else:  # true_value >= 4
        return d_i <= 0.2 * true_value


def check_nutrient_tolerance(nutrient_name: str, true_value: float, predicted_value: float) -> bool:
    """
    Check if a nutrient prediction is within tolerance based on its type.
    
    Args:
        nutrient_name: Name of the nutrient (protein_g, fat_g, sugars_g, saturates_g, etc.)
        true_value: Ground truth value
        predicted_value: Model prediction
        
    Returns:
        True if within tolerance, False otherwise
    """
    if nutrient_name in ['protein_g', 'sugars_g']:
        return check_protein_sugar_tolerance(true_value, predicted_value)
    elif nutrient_name == 'fat_g':
        return check_fat_tolerance(true_value, predicted_value)
    elif nutrient_name == 'saturates_g':
        return check_saturates_tolerance(true_value, predicted_value)
    else:
        # For nutrients without specific tolerance rules (like energy, salt),
        # we don't evaluate them or return True (depends on requirements)
        # For now, we'll skip them by returning None
        return None


def load_json_file(filepath: str) -> List[Dict]:
    """Load and parse a JSON file."""
    with open(filepath, 'r', encoding='utf-8') as f:
        return json.load(f)


def calculate_accuracy(predictions_file: str, ground_truth_file: str) -> Dict[str, float]:
    """
    Calculate accuracy for each nutrient based on EU Regulation 1169/2011 tolerances.
    
    Args:
        predictions_file: Path to predictions JSON file
        ground_truth_file: Path to ground truth JSON file
        
    Returns:
        Dictionary with accuracy for each nutrient
    """
    # Load data
    print(f"Loading predictions from: {predictions_file}")
    predictions = load_json_file(predictions_file)
    
    print(f"Loading ground truth from: {ground_truth_file}")
    ground_truth = load_json_file(ground_truth_file)
    
    # Create a dictionary for quick lookup of ground truth by case_id
    gt_dict = {entry['case_id']: entry for entry in ground_truth}
    
    # Initialize counters for each nutrient
    nutrients = ['protein_g', 'sugars_g', 'fat_g', 'saturates_g']
    nutrient_scores = {nutrient: [] for nutrient in nutrients}
    
    # Track statistics
    matched_cases = 0
    unmatched_cases = []
    
    # Process each prediction
    for pred_entry in predictions:
        case_id = pred_entry['case_id']
        
        # Find corresponding ground truth
        if case_id not in gt_dict:
            unmatched_cases.append(case_id)
            continue
        
        matched_cases += 1
        gt_entry = gt_dict[case_id]
        
        # Get nutrient values
        pred_nutrients = pred_entry['nutrients_per_100g']
        gt_nutrients = gt_entry['nutrients_per_100g']
        
        # Check tolerance for each nutrient
        for nutrient in nutrients:
            if nutrient in pred_nutrients and nutrient in gt_nutrients:
                pred_value = pred_nutrients[nutrient]
                true_value = gt_nutrients[nutrient]
                
                # Check if within tolerance
                is_allowed = check_nutrient_tolerance(nutrient, true_value, pred_value)
                
                if is_allowed is not None:
                    nutrient_scores[nutrient].append(1 if is_allowed else 0)
    
    # Calculate accuracy for each nutrient (Eq. 4)
    accuracies = {}
    for nutrient, scores in nutrient_scores.items():
        if len(scores) > 0:
            accuracy = sum(scores) / len(scores)
            accuracies[nutrient] = accuracy
        else:
            accuracies[nutrient] = None
    
    # Print statistics
    print(f"\n{'='*60}")
    print(f"Evaluation Statistics")
    print(f"{'='*60}")
    print(f"Total predictions: {len(predictions)}")
    print(f"Matched cases: {matched_cases}")
    print(f"Unmatched cases: {len(unmatched_cases)}")
    
    if len(unmatched_cases) > 0 and len(unmatched_cases) <= 10:
        print(f"Unmatched case IDs: {unmatched_cases}")
    elif len(unmatched_cases) > 10:
        print(f"Unmatched case IDs (first 10): {unmatched_cases[:10]}")
    
    print(f"\n{'='*60}")
    print(f"Accuracy Results (EU Regulation 1169/2011)")
    print(f"{'='*60}")
    
    for nutrient, accuracy in accuracies.items():
        if accuracy is not None:
            nutrient_display = nutrient.replace('_', ' ').title()
            print(f"{nutrient_display:20s}: {accuracy:.4f} ({accuracy*100:.2f}%)")
            print(f"  - Total instances: {len(nutrient_scores[nutrient])}")
            print(f"  - Within tolerance: {sum(nutrient_scores[nutrient])}")
        else:
            print(f"{nutrient:20s}: No data")
    
    # Calculate overall accuracy
    all_scores = []
    for scores in nutrient_scores.values():
        all_scores.extend(scores)
    
    if len(all_scores) > 0:
        overall_accuracy = sum(all_scores) / len(all_scores)
        print(f"\n{'='*60}")
        print(f"Overall Accuracy: {overall_accuracy:.4f} ({overall_accuracy*100:.2f}%)")
        print(f"Total evaluations: {len(all_scores)}")
        print(f"{'='*60}")
    
    return accuracies


def main():
    """Main function to parse command line arguments and run evaluation."""
    if len(sys.argv) != 3:
        print("Usage: python nutrient_accuracy_parser.py <predictions_file> <ground_truth_file>")
        print("\nExample:")
        print("  python nutrient_accuracy_parser.py prediction.json dataset_training_nutrient_estimation.json")
        sys.exit(1)
    
    predictions_file = sys.argv[1]
    ground_truth_file = sys.argv[2]
    
    # Check if files exist
    if not Path(predictions_file).exists():
        print(f"Error: Predictions file not found: {predictions_file}")
        sys.exit(1)
    
    if not Path(ground_truth_file).exists():
        print(f"Error: Ground truth file not found: {ground_truth_file}")
        sys.exit(1)
    
    # Calculate accuracy
    accuracies = calculate_accuracy(predictions_file, ground_truth_file)
    
    return accuracies


if __name__ == "__main__":
    main()
