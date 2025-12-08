#!/bin/bash
# Example usage of FSA Evaluator

echo "FSA Traffic Light Evaluator - Example Usage"
echo "=============================================="
echo ""
echo "Basic usage:"
echo "  python fsa_evaluator.py predictions.json ground_truth.json"
echo ""
echo "Running evaluation on sample data:"
echo ""

# Run the evaluator
python fsa_evaluator.py /mnt/user-data/uploads/prediciton_fsa.json /mnt/user-data/uploads/dataset_training_fsa.json

echo ""
echo "Check the output files:"
echo "  - fsa_evaluation_results.json"
echo "  - fsa_f1_heatmap.csv"
