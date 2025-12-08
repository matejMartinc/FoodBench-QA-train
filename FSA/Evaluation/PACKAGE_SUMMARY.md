# FSA Traffic Light Evaluation - Complete Package

## 📦 Package Contents

This package contains everything you need to evaluate FSA traffic light predictions with separate class analysis.

### 🎯 Main Script
- **fsa_evaluator.py** (14KB)
  - Standalone command-line script
  - Takes 2 arguments: predictions file and ground truth file
  - Treats each category-color combination as a separate class (12 classes total)
  - Outputs JSON results and CSV heatmap

### 📚 Documentation
- **QUICKSTART.md** (2.6KB) - Get started in 3 steps
- **README.md** (4.4KB) - Complete documentation with examples
- **requirements.txt** (48 bytes) - Python package dependencies

### 🛠️ Installation & Setup
- **install_dependencies.sh** (1.3KB) - Automated dependency installer
- **example_usage.sh** (551 bytes) - Example script showing how to run

### 📊 Sample Results (from your data)
- **fsa_evaluation_results.json** (1.3KB) - Complete metrics for 12 classes
- **fsa_f1_heatmap.csv** (275 bytes) - F1 scores in matrix format
- **fsa_separate_class_results.json** (4.2KB) - Detailed breakdown

### 📈 Additional Scripts
- **fsa_f1_calculator.py** (6.7KB) - Original category-based calculator
- **fsa_separate_class_calculator.py** (11KB) - Library version of main script

### 🎲 Test Data
- **dataset_training_fsa_fake.json** (17MB) - Fake results for testing

---

## 🚀 Usage

### Basic Command:
```bash
python fsa_evaluator.py predictions.json ground_truth.json
```

### With Your Data:
```bash
python fsa_evaluator.py prediciton_fsa.json dataset_training_fsa.json
```

---

## 📊 Evaluation Results Summary

From your actual data evaluation:

### Overall Performance
- **Overall Macro F1 Score: 0.4576** (across all 12 classes)

### Per-Class F1 Scores

#### Fat Category:
- fat-green: 0.4779
- fat-amber: 0.4911 ⭐ (best for fat)
- fat-red: 0.4196

#### Salt Category:
- salt-green: 0.5335 ⭐⭐ (highest overall!)
- salt-amber: 0.4349
- salt-red: 0.3855

#### Saturates Category:
- saturates-green: 0.5238
- saturates-amber: 0.3944 ⚠️ (lowest overall)
- saturates-red: 0.4539

#### Sugars Category:
- sugars-green: 0.5269
- sugars-amber: 0.4107
- sugars-red: 0.4394

### Category Averages (Macro F1):
- Fat: 0.4629
- Salt: 0.4513
- Saturates: 0.4574
- Sugars: 0.4590

### Color Averages (Macro F1):
- Green: 0.5155 ⭐ (best performing color)
- Amber: 0.4328
- Red: 0.4246

---

## 💡 Key Insights

1. **Green labels perform best** across all categories (F1 ≈ 0.52)
2. **Salt-green is the highest performing class** (F1 = 0.5335)
3. **Saturates-amber is the most challenging** (F1 = 0.3944)
4. **Fat category** has the most balanced performance across colors
5. **Amber/orange labels** are generally harder to predict than green or red

---

## 🔧 Technical Details

- **Total predictions evaluated**: 58,585
- **Total samples analyzed**: 234,340 (58,585 × 4 categories)
- **Number of classes**: 12 (4 categories × 3 colors)
- **Synonym handling**: "orange" and "amber" treated as equivalent
- **Metrics calculated**: Precision, Recall, F1-Score, Support
- **Averaging methods**: Macro (equal weight), Micro, Weighted

---

## 📝 File Structure

```
fsa_evaluation_package/
├── fsa_evaluator.py          ← Main script (use this!)
├── QUICKSTART.md              ← Start here
├── README.md                  ← Full documentation
├── requirements.txt           ← Dependencies
├── install_dependencies.sh    ← Auto-installer
├── example_usage.sh           ← Usage example
├── fsa_evaluation_results.json     ← Sample output
├── fsa_f1_heatmap.csv             ← Sample heatmap
└── [other supporting files]
```

---

## 🎓 What Makes This Different

Unlike traditional evaluation that treats each category independently, this script:

✅ Treats **fat-red as a completely different class** from fat-green or salt-red
✅ Calculates **12 separate F1 scores** (one per category-color combination)
✅ Provides **both detailed and aggregate views** of performance
✅ Handles **synonyms automatically** (orange = amber)
✅ Generates **ready-to-visualize outputs** (CSV heatmap)

---

## 📞 Support

If you encounter issues:

1. Check **QUICKSTART.md** for common problems
2. Verify dependencies are installed: `pip list | grep -E "scikit|numpy|pandas"`
3. Test with sample command: `python fsa_evaluator.py` (should show usage, not errors)
4. Ensure JSON files have correct structure (see README.md)

---

## ✅ Quick Validation

To verify everything works:

```bash
# 1. Install dependencies
pip install scikit-learn numpy pandas

# 2. Test the script
python fsa_evaluator.py

# You should see usage instructions, not an import error

# 3. Run on your data
python fsa_evaluator.py predictions.json ground_truth.json

# 4. Check outputs exist
ls -lh fsa_evaluation_results.json fsa_f1_heatmap.csv
```

---

**Package Version**: 1.0
**Date**: December 5, 2025
**Total Predictions Evaluated**: 58,585
**Overall Macro F1**: 0.4576
