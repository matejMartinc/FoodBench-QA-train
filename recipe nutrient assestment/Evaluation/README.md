# Nutrient Prediction Accuracy Parser

## Overview
This package contains Python scripts to evaluate nutrient predictions against ground truth values using the tolerance thresholds defined by **EU Regulation 1169/2011**.

## EU Regulation 1169/2011 Tolerance Rules

### Protein, Sugar, and Fat (Equations 2)

A prediction is considered **within tolerance** if:

1. **When t_i ≤ 10:**
   - Protein & Sugar: `d_i ≤ 2`
   - Fat: `d_i ≤ 1.5`

2. **When 10 < t_i ≤ 40:**
   - All three: `d_i ≤ 0.2 × t_i`

3. **When t_i > 40:**
   - All three: `d_i ≤ 8`

### Saturated Fat (Equation 3)

A prediction is considered **within tolerance** if:

1. **When t_i < 4:**
   - `d_i ≤ 0.8`

2. **When t_i ≥ 4:**
   - `d_i ≤ 0.2 × t_i`

Where:
- `t_i` = true value (ground truth)
- `r_i` = predicted value (model prediction)
- `d_i = |t_i - r_i|` = absolute difference (Equation 1)

### Accuracy Calculation (Equation 4)

```
Accuracy = (1/n) × Σ(allowed)
```

Where `n` is the number of test instances and `allowed` is 1 if within tolerance, 0 otherwise.

## Files

### 1. `nutrient_accuracy_parser.py`
Basic parser that calculates accuracy for each nutrient.

**Usage:**
```bash
python nutrient_accuracy_parser.py <predictions_file> <ground_truth_file>
```

**Example:**
```bash
python nutrient_accuracy_parser.py prediction.json dataset_training_nutrient_estimation.json
```

**Output:**
- Displays accuracy for each nutrient (protein, sugars, fat, saturates)
- Shows overall accuracy across all nutrients
- Reports total instances and within-tolerance counts

### 2. `nutrient_accuracy_parser_enhanced.py`
Enhanced version with detailed statistics and CSV export.

**Usage:**
```bash
python nutrient_accuracy_parser_enhanced.py <predictions_file> <ground_truth_file> [output_csv]
```

**Example:**
```bash
python nutrient_accuracy_parser_enhanced.py prediction.json ground_truth.json results.csv
```

**Output:**
- All features from basic parser
- Additional statistics:
  - Mean Absolute Error (MAE)
  - Median Absolute Error
  - Maximum Error
  - Minimum Error
- Optional CSV export with all metrics

## Input File Format

Both scripts expect JSON files with the following structure:

```json
[
  {
    "case_id": "1",
    "nutrients_per_100g": {
      "energy_kcal": 188.51,
      "fat_g": 2.32,
      "protein_g": 5.71,
      "salt_g": 22.44,
      "saturates_g": 0.33,
      "sugars_g": 1.10
    }
  },
  ...
]
```

## Example Results

Based on your data (58,567 test instances):

| Nutrient     | Accuracy | Within Tolerance | Mean Abs Error |
|-------------|----------|------------------|----------------|
| Protein     | 13.47%   | 7,891 / 58,567   | 11.53          |
| Sugars      | 10.42%   | 6,102 / 58,567   | 20.92          |
| Fat         | 9.31%    | 5,451 / 58,567   | 21.29          |
| Saturates   | 8.30%    | 4,860 / 58,567   | 10.86          |
| **Overall** | **10.37%** | **24,304 / 234,268** | **-** |

## Requirements

- Python 3.6+
- Standard library only (no external dependencies)

## Features

✅ Implements EU Regulation 1169/2011 tolerance thresholds  
✅ Case-by-case evaluation based on case_id matching  
✅ Separate rules for different nutrients  
✅ Detailed error statistics  
✅ CSV export capability  
✅ Comprehensive reporting  

## Notes

- The parser evaluates only the following nutrients: protein, sugars, fat, and saturates
- Other nutrients (energy, salt) are present in the data but not evaluated based on EU regulation
- Case IDs must match between prediction and ground truth files
- The absolute difference is calculated using Equation 1: `d_i = |t_i - r_i|`
- Accuracy uses binary scoring: 1 if within tolerance, 0 otherwise

## License

This code is provided as-is for research and evaluation purposes.

## References

EU Regulation 1169/2011 on the provision of food information to consumers:
https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32011R1169
