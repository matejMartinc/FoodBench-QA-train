# FSA Evaluator - Quick Start Guide

## 🚀 Quick Start (3 Steps)

### Step 1: Install Dependencies

```bash
# Make the installation script executable
chmod +x install_dependencies.sh

# Run it
./install_dependencies.sh
```

**OR** install manually:
```bash
pip install scikit-learn numpy pandas
```

### Step 2: Run the Evaluator

```bash
python fsa_evaluator.py predictions.json ground_truth.json
```

Replace `predictions.json` and `ground_truth.json` with your actual file paths.

### Step 3: Check Results

Two files will be created in your current directory:
- `fsa_evaluation_results.json` - Detailed metrics
- `fsa_f1_heatmap.csv` - F1 scores matrix

---

## 📊 What You Get

The script evaluates **12 separate classes**:
- fat-green, fat-amber, fat-red
- salt-green, salt-amber, salt-red  
- saturates-green, saturates-amber, saturates-red
- sugars-green, sugars-amber, sugars-red

For each class, you get:
- ✅ Precision
- ✅ Recall  
- ✅ F1-Score
- ✅ Support (number of samples)

Plus aggregate metrics:
- Category-wise summaries (averaged across colors)
- Color-wise summaries (averaged across categories)
- Overall macro F1 score

---

## 🔧 Troubleshooting

### "ModuleNotFoundError: No module named 'sklearn'"

Install scikit-learn:
```bash
pip install scikit-learn
# OR
pip3 install scikit-learn
# OR (on some Linux systems)
pip install scikit-learn --break-system-packages
```

### "Permission denied" when running script

Make it executable:
```bash
chmod +x fsa_evaluator.py
```

### "Read-only file system" error

The script saves results to the **current directory**. Make sure you run it from a writable location:
```bash
cd ~/Documents  # or any writable directory
python fsa_evaluator.py /path/to/predictions.json /path/to/ground_truth.json
```

---

## 📝 Example

```bash
# Install dependencies
pip install scikit-learn numpy pandas

# Run evaluation
python fsa_evaluator.py my_predictions.json ground_truth_data.json

# Check output
cat fsa_evaluation_results.json
```

---

## 📖 Full Documentation

See [README.md](README.md) for complete documentation.

---

## 💡 Tips

- **Orange vs Amber**: The script automatically treats "orange" and "amber" as the same color
- **Case IDs**: Make sure case_id values match between your predictions and ground truth files
- **JSON Format**: Both files must be valid JSON arrays with the required structure
- **Output Location**: Results are always saved to your current working directory

---

## ⚡ One-Liner

If you already have dependencies installed:
```bash
python fsa_evaluator.py predictions.json ground_truth.json && cat fsa_evaluation_results.json
```
