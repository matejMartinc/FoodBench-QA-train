#!/usr/bin/env python3
"""
FSA Traffic Light Evaluation Script

Usage:
    python fsa_evaluator.py <predictions_file> <ground_truth_file>

Example:
    python fsa_evaluator.py predictions.json ground_truth.json

This script evaluates FSA traffic light predictions by treating each
category-color combination as a separate class (e.g., fat-green, fat-amber, etc.)
"""

import json
import sys
import os
from collections import defaultdict

# Check for required dependencies
try:
    from sklearn.metrics import f1_score, precision_score, recall_score, classification_report, confusion_matrix
except ImportError:
    print("Error: scikit-learn is not installed.")
    print("\nPlease install required dependencies:")
    print("  pip install scikit-learn numpy pandas")
    print("\nOr if using system Python:")
    print("  pip install scikit-learn numpy pandas --break-system-packages")
    sys.exit(1)

try:
    import numpy as np
except ImportError:
    print("Error: numpy is not installed.")
    print("\nPlease install required dependencies:")
    print("  pip install scikit-learn numpy pandas")
    sys.exit(1)

try:
    import pandas as pd
except ImportError:
    print("Error: pandas is not installed.")
    print("\nPlease install required dependencies:")
    print("  pip install scikit-learn numpy pandas")
    sys.exit(1)

def normalize_color(color):
    """Normalize color names (orange -> amber)"""
    color = color.lower().strip()
    if color in ['orange', 'amber']:
        return 'amber'
    return color

def load_data(predictions_path, ground_truth_path):
    """Load prediction and ground truth data"""
    if not os.path.exists(predictions_path):
        raise FileNotFoundError(f"Predictions file not found: {predictions_path}")
    
    if not os.path.exists(ground_truth_path):
        raise FileNotFoundError(f"Ground truth file not found: {ground_truth_path}")
    
    print(f"Loading predictions from: {predictions_path}")
    with open(predictions_path, 'r') as f:
        predictions = json.load(f)
    
    print(f"Loading ground truth from: {ground_truth_path}")
    with open(ground_truth_path, 'r') as f:
        ground_truth = json.load(f)
    
    # Create a dictionary for quick lookup
    gt_dict = {item['case_id']: item for item in ground_truth}
    
    return predictions, gt_dict

def create_combined_labels(predictions, ground_truth_dict):
    """Create combined category-color labels for each entry"""
    categories = ['fat', 'salt', 'saturates', 'sugars']
    colors = ['green', 'amber', 'red']
    
    # Create all possible class labels
    all_classes = []
    for category in categories:
        for color in colors:
            all_classes.append(f"{category}-{color}")
    
    y_true_combined = []
    y_pred_combined = []
    
    # For each prediction entry
    for pred_item in predictions:
        case_id = pred_item['case_id']
        
        if case_id not in ground_truth_dict:
            continue
        
        # For each category, create a combined label
        for category in categories:
            # Get prediction
            pred_color = pred_item['fsa_traffic_lights_per_100g'].get(category, '')
            pred_color = normalize_color(pred_color)
            pred_label = f"{category}-{pred_color}"
            
            # Get ground truth
            true_color = ground_truth_dict[case_id]['fsa_traffic_lights_per_100g'].get(category, '')
            true_color = normalize_color(true_color)
            true_label = f"{category}-{true_color}"
            
            y_pred_combined.append(pred_label)
            y_true_combined.append(true_label)
    
    return y_true_combined, y_pred_combined, all_classes

def calculate_per_class_metrics(y_true, y_pred, all_classes):
    """Calculate detailed metrics for each individual class"""
    results = {}
    
    categories = ['fat', 'salt', 'saturates', 'sugars']
    colors = ['green', 'amber', 'red']
    
    print(f"\n{'='*90}")
    print(f"PER-CLASS METRICS (Each category-color combination)")
    print(f"{'='*90}")
    print(f"\n{'Class':<20s} {'Precision':>12s} {'Recall':>12s} {'F1-Score':>12s} {'Support':>12s}")
    print("-" * 90)
    
    # Calculate metrics for each class
    for class_label in all_classes:
        # Create binary labels for this class
        y_true_binary = [1 if label == class_label else 0 for label in y_true]
        y_pred_binary = [1 if label == class_label else 0 for label in y_pred]
        
        # Calculate metrics
        precision = precision_score(y_true_binary, y_pred_binary, zero_division=0)
        recall = recall_score(y_true_binary, y_pred_binary, zero_division=0)
        f1 = f1_score(y_true_binary, y_pred_binary, zero_division=0)
        support = sum(y_true_binary)
        
        results[class_label] = {
            'precision': precision,
            'recall': recall,
            'f1_score': f1,
            'support': support
        }
        
        print(f"{class_label:<20s} {precision:>12.4f} {recall:>12.4f} {f1:>12.4f} {support:>12d}")
    
    return results

def calculate_category_wise_metrics(results):
    """Calculate average metrics per category"""
    categories = ['fat', 'salt', 'saturates', 'sugars']
    colors = ['green', 'amber', 'red']
    
    category_metrics = {}
    
    for category in categories:
        f1_scores = []
        precisions = []
        recalls = []
        
        for color in colors:
            class_label = f"{category}-{color}"
            f1_scores.append(results[class_label]['f1_score'])
            precisions.append(results[class_label]['precision'])
            recalls.append(results[class_label]['recall'])
        
        category_metrics[category] = {
            'macro_f1': np.mean(f1_scores),
            'macro_precision': np.mean(precisions),
            'macro_recall': np.mean(recalls),
            'per_color_f1': {
                color: results[f"{category}-{color}"]['f1_score'] 
                for color in colors
            }
        }
    
    return category_metrics

def calculate_color_wise_metrics(results):
    """Calculate average metrics per color across categories"""
    categories = ['fat', 'salt', 'saturates', 'sugars']
    colors = ['green', 'amber', 'red']
    
    color_metrics = {}
    
    for color in colors:
        f1_scores = []
        precisions = []
        recalls = []
        
        for category in categories:
            class_label = f"{category}-{color}"
            f1_scores.append(results[class_label]['f1_score'])
            precisions.append(results[class_label]['precision'])
            recalls.append(results[class_label]['recall'])
        
        color_metrics[color] = {
            'macro_f1': np.mean(f1_scores),
            'macro_precision': np.mean(precisions),
            'macro_recall': np.mean(recalls),
            'per_category_f1': {
                category: results[f"{category}-{color}"]['f1_score'] 
                for category in categories
            }
        }
    
    return color_metrics

def print_category_summary(category_metrics):
    """Print summary by category"""
    print(f"\n{'='*90}")
    print(f"CATEGORY-WISE SUMMARY (Macro-averaged across colors)")
    print(f"{'='*90}")
    print(f"\n{'Category':<15s} {'Macro F1':>12s} {'Green F1':>12s} {'Amber F1':>12s} {'Red F1':>12s}")
    print("-" * 90)
    
    for category, metrics in category_metrics.items():
        print(f"{category.capitalize():<15s} "
              f"{metrics['macro_f1']:>12.4f} "
              f"{metrics['per_color_f1']['green']:>12.4f} "
              f"{metrics['per_color_f1']['amber']:>12.4f} "
              f"{metrics['per_color_f1']['red']:>12.4f}")
    
    # Overall average
    avg_f1 = np.mean([m['macro_f1'] for m in category_metrics.values()])
    print("-" * 90)
    print(f"{'Average':<15s} {avg_f1:>12.4f}")

def print_color_summary(color_metrics):
    """Print summary by color"""
    print(f"\n{'='*90}")
    print(f"COLOR-WISE SUMMARY (Macro-averaged across categories)")
    print(f"{'='*90}")
    print(f"\n{'Color':<15s} {'Macro F1':>12s} {'Fat F1':>12s} {'Salt F1':>12s} {'Sat F1':>12s} {'Sugar F1':>12s}")
    print("-" * 90)
    
    for color, metrics in color_metrics.items():
        print(f"{color.capitalize():<15s} "
              f"{metrics['macro_f1']:>12.4f} "
              f"{metrics['per_category_f1']['fat']:>12.4f} "
              f"{metrics['per_category_f1']['salt']:>12.4f} "
              f"{metrics['per_category_f1']['saturates']:>12.4f} "
              f"{metrics['per_category_f1']['sugars']:>12.4f}")
    
    # Overall average
    avg_f1 = np.mean([m['macro_f1'] for m in color_metrics.values()])
    print("-" * 90)
    print(f"{'Average':<15s} {avg_f1:>12.4f}")

def create_heatmap_data(results):
    """Create data for heatmap visualization"""
    categories = ['fat', 'salt', 'saturates', 'sugars']
    colors = ['green', 'amber', 'red']
    
    data = []
    for category in categories:
        row = []
        for color in colors:
            class_label = f"{category}-{color}"
            row.append(results[class_label]['f1_score'])
        data.append(row)
    
    df = pd.DataFrame(data, index=[c.capitalize() for c in categories], 
                     columns=[c.capitalize() for c in colors])
    
    print(f"\n{'='*90}")
    print(f"F1 SCORE HEATMAP")
    print(f"{'='*90}")
    print("\n" + df.to_string())
    
    return df

def save_results(results, category_metrics, color_metrics, output_dir='.'):
    """Save results to JSON and CSV files"""
    
    # Prepare output data
    output = {
        'per_class_metrics': {
            class_label: {
                'precision': float(metrics['precision']),
                'recall': float(metrics['recall']),
                'f1_score': float(metrics['f1_score']),
                'support': int(metrics['support'])
            }
            for class_label, metrics in results.items()
        },
        'category_summary': {
            category: {
                'macro_f1': float(metrics['macro_f1']),
                'macro_precision': float(metrics['macro_precision']),
                'macro_recall': float(metrics['macro_recall']),
                'per_color_f1': {k: float(v) for k, v in metrics['per_color_f1'].items()}
            }
            for category, metrics in category_metrics.items()
        },
        'color_summary': {
            color: {
                'macro_f1': float(metrics['macro_f1']),
                'macro_precision': float(metrics['macro_precision']),
                'macro_recall': float(metrics['macro_recall']),
                'per_category_f1': {k: float(v) for k, v in metrics['per_category_f1'].items()}
            }
            for color, metrics in color_metrics.items()
        },
        'overall_macro_f1': float(np.mean([m['f1_score'] for m in results.values()]))
    }
    
    # Save JSON results
    json_path = os.path.join(output_dir, 'fsa_evaluation_results.json')
    with open(json_path, 'w') as f:
        json.dump(output, f, indent=2)
    
    # Create and save heatmap
    categories = ['fat', 'salt', 'saturates', 'sugars']
    colors = ['green', 'amber', 'red']
    
    data = []
    for category in categories:
        row = []
        for color in colors:
            class_label = f"{category}-{color}"
            row.append(results[class_label]['f1_score'])
        data.append(row)
    
    df = pd.DataFrame(data, index=[c.capitalize() for c in categories], 
                     columns=[c.capitalize() for c in colors])
    
    csv_path = os.path.join(output_dir, 'fsa_f1_heatmap.csv')
    df.to_csv(csv_path)
    
    return json_path, csv_path

def main():
    # Check command line arguments
    if len(sys.argv) != 3:
        print("Error: Incorrect number of arguments")
        print("\nUsage:")
        print(f"  python {sys.argv[0]} <predictions_file> <ground_truth_file>")
        print("\nExample:")
        print(f"  python {sys.argv[0]} predictions.json ground_truth.json")
        sys.exit(1)
    
    predictions_path = sys.argv[1]
    ground_truth_path = sys.argv[2]
    
    try:
        # Load data
        predictions, ground_truth_dict = load_data(predictions_path, ground_truth_path)
        
        print(f"\nLoaded {len(predictions)} predictions")
        print(f"Loaded {len(ground_truth_dict)} ground truth entries")
        
        # Create combined labels
        print("\nCreating combined labels...")
        y_true, y_pred, all_classes = create_combined_labels(predictions, ground_truth_dict)
        
        print(f"Total samples: {len(y_true)}")
        print(f"Total classes: {len(all_classes)}")
        
        # Calculate per-class metrics
        results = calculate_per_class_metrics(y_true, y_pred, all_classes)
        
        # Calculate category-wise metrics
        category_metrics = calculate_category_wise_metrics(results)
        print_category_summary(category_metrics)
        
        # Calculate color-wise metrics
        color_metrics = calculate_color_wise_metrics(results)
        print_color_summary(color_metrics)
        
        # Create heatmap
        heatmap_df = create_heatmap_data(results)
        
        # Overall score
        overall_f1 = np.mean([m['f1_score'] for m in results.values()])
        print(f"\n{'='*90}")
        print(f"OVERALL MACRO F1 SCORE (across all 12 classes): {overall_f1:.4f}")
        print(f"{'='*90}")
        
        # Save results to current directory
        output_dir = '.'
        json_path, csv_path = save_results(results, category_metrics, color_metrics, output_dir)
        
        print(f"\n\nResults saved to:")
        print(f"  - {json_path}")
        print(f"  - {csv_path}")
        
        print("\nEvaluation completed successfully!")
        
    except FileNotFoundError as e:
        print(f"Error: {e}")
        sys.exit(1)
    except json.JSONDecodeError as e:
        print(f"Error: Invalid JSON format - {e}")
        sys.exit(1)
    except KeyError as e:
        print(f"Error: Missing required field in data - {e}")
        sys.exit(1)
    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
