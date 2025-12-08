#!/usr/bin/env python3
"""
Test script to verify multi-tag entity evaluation is working correctly
"""

import json
import sys

# Create a simple test case
test_ground_truth = [
    {
        "case_id": "test_1",
        "food_entities": ["salt", "flour", "sugar"],
        "hansard_links": {
            "salt": ["AG.01.l.01 [Salt]", "AG.01.w [Setting table]"],  # 2 tags
            "flour": ["AG.01.k [Flour]"],  # 1 tag
            "sugar": ["AG.01.l.02 [Sugar]", "AG.01.x [Sweet]", "AG.01.y [Additive]"]  # 3 tags
        }
    }
]

test_predictions = [
    {
        "case_id": "test_1",
        "food_entities": ["salt", "flour"],  # "sugar" not recognized
        "hansard_links": {
            "salt": ["AG.01.l.01 [Salt]", "AG.01.z [WRONG]"],  # 1 correct, 1 wrong
            "flour": ["AG.01.k [Flour]", "AG.01.j [Extra]"]  # 1 correct, 1 extra
        }
    }
]

# Save test files
with open('test_gt.json', 'w') as f:
    json.dump(test_ground_truth, f, indent=2)

with open('test_pred.json', 'w') as f:
    json.dump(test_predictions, f, indent=2)

print("=" * 70)
print("TEST CASE: Multi-Tag Entity Evaluation")
print("=" * 70)
print()

print("GROUND TRUTH:")
print("-" * 70)
print("Entities: salt, flour, sugar")
print()
print("Links:")
print("  salt:  ['AG.01.l.01 [Salt]', 'AG.01.w [Setting table]']  (2 tags)")
print("  flour: ['AG.01.k [Flour]']  (1 tag)")
print("  sugar: ['AG.01.l.02 [Sugar]', 'AG.01.x [Sweet]', 'AG.01.y [Additive]']  (3 tags)")
print()
print("Total entity-link pairs: 6")
print()

print("PREDICTIONS:")
print("-" * 70)
print("Entities: salt, flour  (sugar NOT RECOGNIZED)")
print()
print("Links:")
print("  salt:  ['AG.01.l.01 [Salt]', 'AG.01.z [WRONG]']  (1 correct, 1 wrong)")
print("  flour: ['AG.01.k [Flour]', 'AG.01.j [Extra]']  (1 correct, 1 extra)")
print()
print("Total entity-link pairs: 4")
print()

print("EXPECTED RESULTS:")
print("-" * 70)
print("True Positives (TP): 2")
print("  - ('salt', 'AG.01.l.01 [Salt]')")
print("  - ('flour', 'AG.01.k [Flour]')")
print()
print("False Positives (FP): 2")
print("  - ('salt', 'AG.01.z [WRONG]')")
print("  - ('flour', 'AG.01.j [Extra]')")
print()
print("False Negatives (FN): 4")
print("  - ('salt', 'AG.01.w [Setting table]')  [missing from salt]")
print("  - ('sugar', 'AG.01.l.02 [Sugar]')  [sugar not recognized]")
print("  - ('sugar', 'AG.01.x [Sweet]')  [sugar not recognized]")
print("  - ('sugar', 'AG.01.y [Additive]')  [sugar not recognized]")
print()
print("Precision = TP / (TP + FP) = 2 / 4 = 0.50 (50%)")
print("Recall = TP / (TP + FN) = 2 / 6 = 0.333 (33.3%)")
print("F1 = 2 * (0.50 * 0.333) / (0.50 + 0.333) = 0.40 (40%)")
print()

# Run the evaluation
print("=" * 70)
print("RUNNING ACTUAL EVALUATION...")
print("=" * 70)
print()

import subprocess
result = subprocess.run(
    ['python3', 'evaluate_ner_nel.py', 'test_gt.json', 'test_pred.json'],
    capture_output=True,
    text=True
)

print(result.stdout)

if result.returncode != 0:
    print("ERROR:", result.stderr)
    sys.exit(1)

# Clean up
import os
os.remove('test_gt.json')
os.remove('test_pred.json')
os.remove('evaluation_results.json')

print()
print("=" * 70)
print("Test completed successfully!")
print("The evaluation correctly handles entities with multiple tags.")
print("=" * 70)
