# Quick Start Guide

## Running the Parser

### Option 1: Basic Parser (Quick Results)
```bash
python nutrient_accuracy_parser.py prediction.json ground_truth.json
```

**Output:** Console display with accuracy percentages

### Option 2: Enhanced Parser (Detailed Analysis)
```bash
python nutrient_accuracy_parser_enhanced.py prediction.json ground_truth.json results.csv
```

**Output:** 
- Detailed console display
- CSV file with all statistics

## Understanding Your Results

### What the Numbers Mean

**Accuracy:** Percentage of predictions within EU regulatory tolerance
- 100% = Perfect (all predictions within tolerance)
- 0% = None within tolerance
- Your results: ~10% overall

**Within Tolerance:** Count of acceptable predictions
- Format: X / Y (X out of Y total)
- Example: 7,891 / 58,567 means 7,891 predictions met standards

**Mean Absolute Error (MAE):** Average difference between prediction and truth
- Lower is better
- Measured in grams (g)

### Reading the EU Tolerances

The acceptable error depends on the true value:

**For Protein & Sugars:**
```
True Value ≤ 10g       → Can be off by up to 2g
True Value 10-40g      → Can be off by up to 20% of value
True Value > 40g       → Can be off by up to 8g
```

**For Fat:**
```
True Value ≤ 10g       → Can be off by up to 1.5g
True Value 10-40g      → Can be off by up to 20% of value
True Value > 40g       → Can be off by up to 8g
```

**For Saturated Fat:**
```
True Value < 4g        → Can be off by up to 0.8g
True Value ≥ 4g        → Can be off by up to 20% of value
```

### Example Interpretation

If your result shows:
```
Protein: 13.47% (7,891 / 58,567)
Mean Absolute Error: 11.53
```

This means:
- Only 13.47% of protein predictions met EU standards
- 7,891 out of 58,567 predictions were within tolerance
- On average, predictions were off by 11.53 grams

## Common Questions

**Q: What's a "good" accuracy?**
A: For regulatory compliance, you want 90%+ accuracy. For research, it depends on your use case.

**Q: Why are my accuracies low?**
A: EU regulations are strict. Even predictions that seem "close" may not meet regulatory tolerance.

**Q: Which nutrient should I focus on improving?**
A: Start with the lowest accuracy nutrient (saturated fat in your case at 8.30%).

**Q: Can I change the tolerance rules?**
A: Yes, you can modify the `check_*_tolerance()` functions in the code, but EU standards are legally required for food labeling.

## Files You Received

1. **README.md** - Full documentation
2. **RESULTS_SUMMARY.md** - Your actual results and analysis
3. **nutrient_accuracy_parser.py** - Basic script
4. **nutrient_accuracy_parser_enhanced.py** - Detailed script
5. **example_usage.py** - Code examples
6. **nutrient_accuracy_results.csv** - Your results in spreadsheet format
7. **QUICKSTART.md** - This file

## Next Steps

1. Review **RESULTS_SUMMARY.md** for your complete results
2. Run the enhanced parser on new predictions as your model improves
3. Use **example_usage.py** to integrate into your workflow
4. Refer to **README.md** for technical details

## Getting Help

If you encounter issues:
1. Check that your JSON files match the expected format (see README.md)
2. Verify case_id values match between prediction and ground truth files
3. Ensure all required nutrient fields are present
4. Check Python version (requires 3.6+)

## Example Complete Workflow

```bash
# 1. Run evaluation
python nutrient_accuracy_parser_enhanced.py \
    my_predictions.json \
    ground_truth.json \
    results.csv

# 2. Review console output for summary

# 3. Open results.csv in Excel/spreadsheet software

# 4. Analyze which nutrients need improvement

# 5. Retrain model focusing on low-accuracy nutrients

# 6. Re-run evaluation to track progress
```

Good luck with your nutrient predictions!
