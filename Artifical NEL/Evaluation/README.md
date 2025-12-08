# NER and Entity Linking Evaluation Script

A comprehensive Python script for evaluating Named Entity Recognition (NER) and Entity Linking (NEL) performance by comparing ground truth annotations with model predictions.

## Features

- **NER Evaluation**: Calculates entity recognition rates per recipe and overall
- **Entity Linking Evaluation**: Computes metrics for multiple ontologies (Hansard, FoodOn, SNOMEDCT)
- **Multiple Averaging Methods**: 
  - Macro Average (equal weight per case)
  - Weighted Average (weighted by support)
  - Micro Average (global metrics)
- **Comprehensive Metrics**: Precision, Recall, F1 Score, False Positives, False Negatives
- **Multiple Output Formats**: Human-readable text report and structured JSON

## Requirements

- Python 3.6 or higher
- No external dependencies (uses only standard library)

## Usage

### Basic Usage

```bash
python evaluate_ner_nel.py <ground_truth_file> <predictions_file>
```

Example:
```bash
python evaluate_ner_nel.py ground_truth.json predictions.json
```

### Save Results to File

```bash
python evaluate_ner_nel.py <ground_truth_file> <predictions_file> --output results.txt
```

Example:
```bash
python evaluate_ner_nel.py ground_truth.json predictions.json --output evaluation_results.txt
```

This will generate two files:
- `evaluation_results.txt` - Human-readable report
- `evaluation_results.json` - Structured JSON results

### Command Line Options

```
positional arguments:
  ground_truth          Path to ground truth JSON file
  predictions           Path to predictions JSON file

optional arguments:
  -h, --help            Show help message and exit
  -o OUTPUT, --output OUTPUT
                        Output file path (optional)
```

## Input Format

Both ground truth and prediction files should be JSON files with the following structure:

```json
[
  {
    "case_id": "1",
    "answer": "Description text...",
    "food_entities": [
      "flour",
      "sugar",
      "milk"
    ],
    "hansard_links": {
      "flour": ["AG.01.k [Flour]"],
      "sugar": ["AG.01.l.02 [Sweetener]"]
    },
    "foodon_links": {
      "flour": ["http://purl.obolibrary.org/obo/FOODON_03301116"]
    },
    "snomedct_links": {
      "milk": ["http://purl.bioontology.org/ontology/SNOMEDCT/70813002"]
    }
  }
]
```

## Output

### Text Report

The script generates a comprehensive text report with:

1. **NER Evaluation**
   - Average recognition rate per recipe
   - Overall recognition rate
   - Statistics (total entities, recognized, missing)

2. **Entity Linking Evaluation** (for each ontology)
   - Macro, Weighted, and Micro averages
   - Precision, Recall, F1 Score
   - Detailed statistics

3. **Summary**
   - Ranking of ontologies by performance

### JSON Output

Structured JSON file containing all metrics for programmatic access:

```json
{
  "ner": {
    "average_recognition_rate": 0.6399,
    "overall_recognition_rate": 0.6496,
    "total_ground_truth_entities": 5063,
    "total_predicted_entities": 3289,
    ...
  },
  "entity_linking": {
    "hansard_links": {
      "macro": {"precision": 0.7132, "recall": 0.6387, "f1_score": 0.6675},
      "weighted": {...},
      "micro": {...},
      "statistics": {...}
    },
    ...
  }
}
```

## Metrics Explanation

### Multi-Tag Entity Handling

**Important:** The script correctly handles entities with multiple tags/links. Each (entity, link) pair is evaluated independently.

Example:
- Ground Truth: `"salt"` → `["AG.01.l.01 [Salt]", "AG.01.w [Setting table]"]` (2 tags)
- Prediction: `"salt"` → `["AG.01.l.01 [Salt]", "AG.01.z [Wrong]"]` (1 correct, 1 wrong)

Evaluation:
- True Positive: 1 (correct link matched)
- False Positive: 1 (wrong link added)
- False Negative: 1 (correct link missed)
- Precision: 50% (1 correct out of 2 predicted)
- Recall: 50% (1 correct out of 2 ground truth)

See `MULTI_TAG_EVALUATION_EXPLAINED.txt` for detailed explanation.

### Multi-Tag Statistics

The evaluation report includes statistics about entities with multiple tags:
- Number and percentage of entities with multiple tags
- Average number of tags per entity
- Comparison between ground truth and predictions

### Averaging Methods

- **Macro Average**: Calculates metrics for each case independently, then averages them. Treats all cases equally regardless of size.

- **Weighted Average**: Weights each case by its number of ground truth links. Better represents performance on larger/more complex cases.

- **Micro Average**: Treats all entity-link pairs globally. Best represents overall system performance.

### Performance Metrics

- **Precision**: Proportion of predicted links that are correct (TP / (TP + FP))
- **Recall**: Proportion of ground truth links that were predicted (TP / (TP + FN))
- **F1 Score**: Harmonic mean of precision and recall (2 * P * R / (P + R))

## Example Run

```bash
$ python evaluate_ner_nel.py ground_truth.json predictions.json --output results.txt

Loading ground truth from: ground_truth.json
Loading predictions from: predictions.json

Loaded 514 ground truth cases
Loaded 514 prediction cases

Evaluating...

================================================================================
NER AND ENTITY LINKING EVALUATION REPORT
================================================================================

SECTION 1: NAMED ENTITY RECOGNITION (NER) EVALUATION
================================================================================

Average Recognition Rate per Recipe: 0.6399 (63.99%)
Overall Recognition Rate (Aggregated): 0.6496 (64.96%)
...

Results saved to: results.txt
JSON results saved to: results.json
```

## Integration

The script can be easily integrated into larger workflows:

```python
from evaluate_ner_nel import evaluate

ner_results, linking_results = evaluate(
    'ground_truth.json',
    'predictions.json',
    'output_results.txt'
)

# Access results programmatically
print(f"NER Rate: {ner_results['average_recognition_rate']:.2%}")
print(f"Hansard F1: {linking_results['hansard_links']['macro']['f1_score']:.2%}")
```

## License

MIT License

## Author

Created for NER and Entity Linking evaluation tasks.
