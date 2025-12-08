#!/usr/bin/env python3
"""
NER and Entity Linking Evaluation Script

This script evaluates Named Entity Recognition (NER) and Entity Linking (NEL) performance
by comparing ground truth annotations with predictions.

Usage:
    python evaluate_ner_nel.py <ground_truth_file> <predictions_file> [--output <output_file>]

Example:
    python evaluate_ner_nel.py ground_truth.json predictions.json --output results.txt
"""

import json
import argparse
from collections import defaultdict
from typing import Dict, List, Tuple, Set


class NEREvaluator:
    """Evaluator for Named Entity Recognition"""
    
    def __init__(self):
        self.ner_rates = []
        self.total_gt_entities = 0
        self.total_pred_entities = 0
        self.total_recognized = 0
    
    def evaluate_case(self, gt_entities: List[str], pred_entities: List[str]):
        """Evaluate a single case"""
        gt_set = set(gt_entities)
        pred_set = set(pred_entities)
        
        self.total_gt_entities += len(gt_set)
        self.total_pred_entities += len(pred_set)
        
        recognized = len(gt_set & pred_set)
        self.total_recognized += recognized
        
        if len(gt_set) > 0:
            rate = recognized / len(gt_set)
            self.ner_rates.append(rate)
    
    def get_results(self) -> Dict:
        """Get evaluation results"""
        avg_rate = sum(self.ner_rates) / len(self.ner_rates) if self.ner_rates else 0
        overall_rate = self.total_recognized / self.total_gt_entities if self.total_gt_entities > 0 else 0
        
        return {
            'average_recognition_rate': avg_rate,
            'overall_recognition_rate': overall_rate,
            'total_ground_truth_entities': self.total_gt_entities,
            'total_predicted_entities': self.total_pred_entities,
            'total_recognized_entities': self.total_recognized,
            'missing_entities': self.total_gt_entities - self.total_recognized
        }


class EntityLinkingEvaluator:
    """Evaluator for Entity Linking"""
    
    def __init__(self, ontology_name: str):
        self.ontology_name = ontology_name
        self.case_metrics = []
        self.case_support = []
        self.all_gt_links = set()
        self.all_pred_links = set()
        self.multi_tag_stats = {
            'entities_with_multiple_tags_gt': 0,
            'entities_with_multiple_tags_pred': 0,
            'total_entities_gt': 0,
            'total_entities_pred': 0,
            'avg_tags_per_entity_gt': 0,
            'avg_tags_per_entity_pred': 0
        }
    
    @staticmethod
    def calculate_metrics(true_set: Set, pred_set: Set) -> Tuple[float, float, float]:
        """Calculate precision, recall, and F1 score"""
        if len(pred_set) == 0 and len(true_set) == 0:
            return 1.0, 1.0, 1.0
        if len(pred_set) == 0:
            return 0.0, 0.0, 0.0
        if len(true_set) == 0:
            return 0.0, 0.0, 0.0
        
        true_positives = len(true_set & pred_set)
        precision = true_positives / len(pred_set) if len(pred_set) > 0 else 0
        recall = true_positives / len(true_set) if len(true_set) > 0 else 0
        f1 = 2 * (precision * recall) / (precision + recall) if (precision + recall) > 0 else 0
        
        return precision, recall, f1
    
    def evaluate_case(self, gt_links_dict: Dict, pred_links_dict: Dict):
        """Evaluate a single case"""
        # Flatten to (entity, link) pairs
        gt_links = set()
        for entity, links in gt_links_dict.items():
            for link in links:
                gt_links.add((entity, link))
            # Track multi-tag entities
            if len(links) > 1:
                self.multi_tag_stats['entities_with_multiple_tags_gt'] += 1
            self.multi_tag_stats['total_entities_gt'] += 1
        
        pred_links = set()
        for entity, links in pred_links_dict.items():
            for link in links:
                pred_links.add((entity, link))
            # Track multi-tag entities
            if len(links) > 1:
                self.multi_tag_stats['entities_with_multiple_tags_pred'] += 1
            self.multi_tag_stats['total_entities_pred'] += 1
        
        # Calculate per-case metrics
        precision, recall, f1 = self.calculate_metrics(gt_links, pred_links)
        self.case_metrics.append((precision, recall, f1))
        self.case_support.append(len(gt_links))
        
        # Accumulate for overall calculation
        self.all_gt_links.update(gt_links)
        self.all_pred_links.update(pred_links)
    
    def get_results(self) -> Dict:
        """Get evaluation results"""
        if not self.case_metrics:
            return self._empty_results()
        
        # Macro Average
        macro_precision = sum(m[0] for m in self.case_metrics) / len(self.case_metrics)
        macro_recall = sum(m[1] for m in self.case_metrics) / len(self.case_metrics)
        macro_f1 = sum(m[2] for m in self.case_metrics) / len(self.case_metrics)
        
        # Weighted Average
        total_support = sum(self.case_support)
        if total_support > 0:
            weighted_precision = sum(m[0] * s for m, s in zip(self.case_metrics, self.case_support)) / total_support
            weighted_recall = sum(m[1] * s for m, s in zip(self.case_metrics, self.case_support)) / total_support
            weighted_f1 = sum(m[2] * s for m, s in zip(self.case_metrics, self.case_support)) / total_support
        else:
            weighted_precision = weighted_recall = weighted_f1 = 0
        
        # Micro Average
        micro_precision, micro_recall, micro_f1 = self.calculate_metrics(
            self.all_gt_links, self.all_pred_links
        )
        
        # Statistics
        correct_predictions = len(self.all_gt_links & self.all_pred_links)
        false_positives = len(self.all_pred_links - self.all_gt_links)
        false_negatives = len(self.all_gt_links - self.all_pred_links)
        
        # Calculate average tags per entity
        if self.multi_tag_stats['total_entities_gt'] > 0:
            self.multi_tag_stats['avg_tags_per_entity_gt'] = len(self.all_gt_links) / self.multi_tag_stats['total_entities_gt']
        if self.multi_tag_stats['total_entities_pred'] > 0:
            self.multi_tag_stats['avg_tags_per_entity_pred'] = len(self.all_pred_links) / self.multi_tag_stats['total_entities_pred']
        
        return {
            'ontology': self.ontology_name,
            'macro': {
                'precision': macro_precision,
                'recall': macro_recall,
                'f1_score': macro_f1
            },
            'weighted': {
                'precision': weighted_precision,
                'recall': weighted_recall,
                'f1_score': weighted_f1
            },
            'micro': {
                'precision': micro_precision,
                'recall': micro_recall,
                'f1_score': micro_f1
            },
            'statistics': {
                'total_ground_truth_links': len(self.all_gt_links),
                'total_predicted_links': len(self.all_pred_links),
                'correct_predictions': correct_predictions,
                'false_positives': false_positives,
                'false_negatives': false_negatives,
                'num_cases': len(self.case_metrics)
            },
            'multi_tag_statistics': self.multi_tag_stats
        }
    
    def _empty_results(self) -> Dict:
        """Return empty results structure"""
        return {
            'ontology': self.ontology_name,
            'macro': {'precision': 0, 'recall': 0, 'f1_score': 0},
            'weighted': {'precision': 0, 'recall': 0, 'f1_score': 0},
            'micro': {'precision': 0, 'recall': 0, 'f1_score': 0},
            'statistics': {
                'total_ground_truth_links': 0,
                'total_predicted_links': 0,
                'correct_predictions': 0,
                'false_positives': 0,
                'false_negatives': 0,
                'num_cases': 0
            }
        }


def format_results(ner_results: Dict, linking_results: Dict[str, Dict]) -> str:
    """Format results as a readable report"""
    lines = []
    lines.append("=" * 80)
    lines.append("NER AND ENTITY LINKING EVALUATION REPORT")
    lines.append("=" * 80)
    lines.append("")
    
    # NER Results
    lines.append("SECTION 1: NAMED ENTITY RECOGNITION (NER) EVALUATION")
    lines.append("=" * 80)
    lines.append("")
    lines.append(f"Average Recognition Rate per Recipe: {ner_results['average_recognition_rate']:.4f} ({ner_results['average_recognition_rate']*100:.2f}%)")
    lines.append(f"Overall Recognition Rate (Aggregated): {ner_results['overall_recognition_rate']:.4f} ({ner_results['overall_recognition_rate']*100:.2f}%)")
    lines.append("")
    lines.append("Statistics:")
    lines.append(f"  Total Ground Truth Entities: {ner_results['total_ground_truth_entities']:,}")
    lines.append(f"  Total Predicted Entities: {ner_results['total_predicted_entities']:,}")
    lines.append(f"  Total Recognized Entities: {ner_results['total_recognized_entities']:,}")
    lines.append(f"  Missing Entities: {ner_results['missing_entities']:,}")
    lines.append("")
    
    # Entity Linking Results
    for ontology_name, results in linking_results.items():
        lines.append("=" * 80)
        lines.append(f"ENTITY LINKING EVALUATION - {ontology_name.upper()}")
        lines.append("=" * 80)
        lines.append("")
        
        lines.append(f"MACRO AVERAGE (averaged across {results['statistics']['num_cases']} cases):")
        lines.append(f"  Precision: {results['macro']['precision']:.4f} ({results['macro']['precision']*100:.2f}%)")
        lines.append(f"  Recall:    {results['macro']['recall']:.4f} ({results['macro']['recall']*100:.2f}%)")
        lines.append(f"  F1 Score:  {results['macro']['f1_score']:.4f} ({results['macro']['f1_score']*100:.2f}%)")
        lines.append("")
        
        lines.append("WEIGHTED AVERAGE (weighted by support):")
        lines.append(f"  Precision: {results['weighted']['precision']:.4f} ({results['weighted']['precision']*100:.2f}%)")
        lines.append(f"  Recall:    {results['weighted']['recall']:.4f} ({results['weighted']['recall']*100:.2f}%)")
        lines.append(f"  F1 Score:  {results['weighted']['f1_score']:.4f} ({results['weighted']['f1_score']*100:.2f}%)")
        lines.append("")
        
        lines.append("MICRO AVERAGE (overall metrics):")
        lines.append(f"  Precision: {results['micro']['precision']:.4f} ({results['micro']['precision']*100:.2f}%)")
        lines.append(f"  Recall:    {results['micro']['recall']:.4f} ({results['micro']['recall']*100:.2f}%)")
        lines.append(f"  F1 Score:  {results['micro']['f1_score']:.4f} ({results['micro']['f1_score']*100:.2f}%)")
        lines.append("")
        
        lines.append("Statistics:")
        lines.append(f"  Total Ground Truth Links: {results['statistics']['total_ground_truth_links']:,}")
        lines.append(f"  Total Predicted Links: {results['statistics']['total_predicted_links']:,}")
        lines.append(f"  Correct Predictions: {results['statistics']['correct_predictions']:,}")
        lines.append(f"  False Positives: {results['statistics']['false_positives']:,}")
        lines.append(f"  False Negatives: {results['statistics']['false_negatives']:,}")
        lines.append("")
        
        # Multi-tag statistics
        if 'multi_tag_statistics' in results:
            mts = results['multi_tag_statistics']
            lines.append("Multi-Tag Entity Statistics:")
            lines.append(f"  Ground Truth:")
            lines.append(f"    Total entities: {mts['total_entities_gt']:,}")
            lines.append(f"    Entities with multiple tags: {mts['entities_with_multiple_tags_gt']:,}")
            if mts['total_entities_gt'] > 0:
                multi_pct_gt = (mts['entities_with_multiple_tags_gt'] / mts['total_entities_gt']) * 100
                lines.append(f"    Percentage with multiple tags: {multi_pct_gt:.2f}%")
            lines.append(f"    Average tags per entity: {mts['avg_tags_per_entity_gt']:.2f}")
            lines.append(f"  Predictions:")
            lines.append(f"    Total entities: {mts['total_entities_pred']:,}")
            lines.append(f"    Entities with multiple tags: {mts['entities_with_multiple_tags_pred']:,}")
            if mts['total_entities_pred'] > 0:
                multi_pct_pred = (mts['entities_with_multiple_tags_pred'] / mts['total_entities_pred']) * 100
                lines.append(f"    Percentage with multiple tags: {multi_pct_pred:.2f}%")
            lines.append(f"    Average tags per entity: {mts['avg_tags_per_entity_pred']:.2f}")
        lines.append("")
    
    # Summary
    lines.append("=" * 80)
    lines.append("SUMMARY")
    lines.append("=" * 80)
    lines.append("")
    
    # Sort by macro F1
    sorted_results = sorted(linking_results.items(), 
                           key=lambda x: x[1]['macro']['f1_score'], 
                           reverse=True)
    
    lines.append("Best Performing Ontology (by Macro F1):")
    for i, (name, results) in enumerate(sorted_results, 1):
        lines.append(f"  {i}. {name:15} F1 = {results['macro']['f1_score']:.4f} ({results['macro']['f1_score']*100:.2f}%)")
    lines.append("")
    
    lines.append("=" * 80)
    lines.append("END OF REPORT")
    lines.append("=" * 80)
    
    return "\n".join(lines)


def evaluate(ground_truth_file: str, predictions_file: str, output_file: str = None):
    """Main evaluation function"""
    
    # Load data
    print(f"Loading ground truth from: {ground_truth_file}")
    with open(ground_truth_file, 'r') as f:
        ground_truth = json.load(f)
    
    print(f"Loading predictions from: {predictions_file}")
    with open(predictions_file, 'r') as f:
        predictions = json.load(f)
    
    print(f"\nLoaded {len(ground_truth)} ground truth cases")
    print(f"Loaded {len(predictions)} prediction cases")
    
    if len(ground_truth) != len(predictions):
        print("\nWARNING: Number of cases doesn't match!")
        min_cases = min(len(ground_truth), len(predictions))
        print(f"Will evaluate only the first {min_cases} cases")
        ground_truth = ground_truth[:min_cases]
        predictions = predictions[:min_cases]
    
    print("\nEvaluating...")
    
    # NER Evaluation
    ner_evaluator = NEREvaluator()
    
    # Entity Linking Evaluation
    ontologies = ['hansard_links', 'foodon_links', 'snomedct_links']
    linking_evaluators = {ont: EntityLinkingEvaluator(ont) for ont in ontologies}
    
    # Process each case
    for gt_case, pred_case in zip(ground_truth, predictions):
        # NER
        gt_entities = gt_case.get('food_entities', [])
        pred_entities = pred_case.get('food_entities', [])
        ner_evaluator.evaluate_case(gt_entities, pred_entities)
        
        # Entity Linking
        for ontology in ontologies:
            gt_links = gt_case.get(ontology, {})
            pred_links = pred_case.get(ontology, {})
            linking_evaluators[ontology].evaluate_case(gt_links, pred_links)
    
    # Get results
    ner_results = ner_evaluator.get_results()
    linking_results = {ont: evaluator.get_results() 
                      for ont, evaluator in linking_evaluators.items()}
    
    # Format report
    report = format_results(ner_results, linking_results)
    
    # Print to console
    print("\n" + report)
    
    # Save to file if specified
    if output_file:
        with open(output_file, 'w') as f:
            f.write(report)
        print(f"\n\nResults saved to: {output_file}")
    
    # Also save JSON results
    json_results = {
        'ner': ner_results,
        'entity_linking': linking_results
    }
    
    json_output = output_file.replace('.txt', '.json') if output_file else 'evaluation_results.json'
    with open(json_output, 'w') as f:
        json.dump(json_results, f, indent=2)
    print(f"JSON results saved to: {json_output}")
    
    return ner_results, linking_results


def main():
    """Main entry point"""
    parser = argparse.ArgumentParser(
        description='Evaluate NER and Entity Linking performance',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python evaluate_ner_nel.py ground_truth.json predictions.json
  python evaluate_ner_nel.py gt.json pred.json --output results.txt
        """
    )
    
    parser.add_argument('ground_truth', help='Path to ground truth JSON file')
    parser.add_argument('predictions', help='Path to predictions JSON file')
    parser.add_argument('-o', '--output', help='Output file path (optional)', default=None)
    
    args = parser.parse_args()
    
    try:
        evaluate(args.ground_truth, args.predictions, args.output)
    except FileNotFoundError as e:
        print(f"\nError: File not found - {e}")
        return 1
    except json.JSONDecodeError as e:
        print(f"\nError: Invalid JSON format - {e}")
        return 1
    except Exception as e:
        print(f"\nError: {e}")
        return 1
    
    return 0


if __name__ == '__main__':
    exit(main())
