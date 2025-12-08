# FSA Traffic Light Evaluator

This script evaluates FSA (Food Standards Agency) traffic light predictions by treating each category-color combination as a separate class.

## Features

- Treats each category-color combination as a separate class (12 classes total):
  - fat-green, fat-amber, fat-red
  - salt-green, salt-amber, salt-red
  - saturates-green, saturates-amber, saturates-red
  - sugars-green, sugars-amber, sugars-red

- Calculates comprehensive metrics:
  - Per-class Precision, Recall, F1-Score
  - Category-wise macro F1 scores
  - Color-wise macro F1 scores
  - Overall macro F1 score across all 12 classes

- Handles synonyms: "orange" and "amber" are treated as the same color

## Requirements

The script requires Python 3.7+ and the following packages:
- scikit-learn >= 1.0.0
- numpy >= 1.20.0
- pandas >= 1.3.0

## Installation

### Option 1: Automatic Installation (Recommended)

Run the provided installation script:

```bash
chmod +x install_dependencies.sh
./install_dependencies.sh
```

### Option 2: Manual Installation

#### Standard Installation:
```bash
pip install -r requirements.txt
```

#### If you get permission errors:
```bash
pip install -r requirements.txt --user
```

#### On some systems (Debian/Ubuntu with externally managed Python):
```bash
pip install scikit-learn numpy pandas --break-system-packages
```

#### Using pip3 explicitly:
```bash
pip3 install scikit-learn numpy pandas
```

### Verify Installation

After installation, test the script:
```bash
python fsa_evaluator.py
```

You should see usage instructions (not an import error).

## Usage

### Basic Usage

```bash
python fsa_evaluator.py <predictions_file> <ground_truth_file>
```

### Example

```bash
python fsa_evaluator.py predictions.json ground_truth.json
```

## Input Format

Both input files should be JSON arrays with the following structure:

```json
[
  {
    "case_id": "1",
    "answer": "...",
    "fsa_traffic_lights_per_100g": {
      "fat": "green",
      "salt": "amber",
      "saturates": "green",
      "sugars": "green"
    }
  },
  ...
]
```

Valid color values: `"green"`, `"amber"`, `"orange"` (treated as amber), `"red"`

## Output

The script generates two files in the current directory:

### 1. fsa_evaluation_results.json
Contains detailed metrics including:
- Per-class metrics (precision, recall, F1-score, support)
- Category summary (macro-averaged across colors)
- Color summary (macro-averaged across categories)
- Overall macro F1 score

### 2. fsa_f1_heatmap.csv
A CSV file containing F1 scores in a matrix format:
- Rows: Categories (Fat, Salt, Saturates, Sugars)
- Columns: Colors (Green, Amber, Red)
- Values: F1 scores

## Console Output

The script prints:
1. **Per-Class Metrics Table**: Shows precision, recall, F1-score, and support for each of the 12 classes
2. **Category-wise Summary**: Macro F1 scores averaged across colors for each category
3. **Color-wise Summary**: Macro F1 scores averaged across categories for each color
4. **F1 Score Heatmap**: Visual representation of F1 scores
5. **Overall Macro F1 Score**: Single metric across all 12 classes

## Example Output

```
==========================================================================================
PER-CLASS METRICS (Each category-color combination)
==========================================================================================

Class                   Precision       Recall     F1-Score      Support
------------------------------------------------------------------------------------------
fat-green                  0.4891       0.4671       0.4779        20592
fat-amber                  0.5223       0.4635       0.4911        22646
fat-red                    0.3809       0.4672       0.4196        15347
...

==========================================================================================
OVERALL MACRO F1 SCORE (across all 12 classes): 0.4576
==========================================================================================
```

## Error Handling

The script handles various error cases:
- Missing or invalid file paths
- Invalid JSON format
- Missing required fields
- Mismatched case IDs between predictions and ground truth

## Notes

- The script normalizes "orange" to "amber" automatically
- Case IDs must match between predictions and ground truth files
- Results are saved to the current working directory
- All F1 scores use zero_division=0 for edge cases
