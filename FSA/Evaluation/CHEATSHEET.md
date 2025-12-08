# FSA Evaluator - Command Cheat Sheet

## 🎯 Most Common Commands

### Install Dependencies
```bash
pip install scikit-learn numpy pandas
```

### Run Evaluation
```bash
python fsa_evaluator.py predictions.json ground_truth.json
```

### View Results
```bash
# View JSON results
cat fsa_evaluation_results.json

# View CSV heatmap
cat fsa_f1_heatmap.csv

# Pretty print JSON
python -m json.tool fsa_evaluation_results.json
```

---

## 🔧 Installation Variations

```bash
# Standard
pip install -r requirements.txt

# With user flag (no sudo needed)
pip install -r requirements.txt --user

# Using pip3
pip3 install scikit-learn numpy pandas

# On Debian/Ubuntu with externally managed Python
pip install scikit-learn numpy pandas --break-system-packages

# Using automated script
chmod +x install_dependencies.sh && ./install_dependencies.sh
```

---

## 📊 Running the Evaluator

```bash
# Basic usage
python fsa_evaluator.py predictions.json ground_truth.json

# With full paths
python fsa_evaluator.py /path/to/predictions.json /path/to/ground_truth.json

# Save output to a specific directory
cd /path/to/output/directory
python /path/to/fsa_evaluator.py /path/to/predictions.json /path/to/ground_truth.json

# Run and immediately view results
python fsa_evaluator.py pred.json truth.json && cat fsa_evaluation_results.json
```

---

## 🐛 Troubleshooting Commands

```bash
# Check if Python is installed
python --version
python3 --version

# Check if pip is installed
pip --version
pip3 --version

# Check if dependencies are installed
pip list | grep scikit-learn
pip list | grep numpy
pip list | grep pandas

# Verify script shows usage (not import error)
python fsa_evaluator.py

# Test with verbose output
python -v fsa_evaluator.py predictions.json ground_truth.json

# Check file permissions
ls -l fsa_evaluator.py

# Make script executable
chmod +x fsa_evaluator.py
```

---

## 📁 File Management

```bash
# List output files
ls -lh fsa_*.json fsa_*.csv

# View first few lines of CSV
head fsa_f1_heatmap.csv

# Count lines in JSON
wc -l fsa_evaluation_results.json

# Search for specific class in results
grep "fat-green" fsa_evaluation_results.json

# Copy results to another location
cp fsa_evaluation_results.json /path/to/backup/

# Archive results with timestamp
tar -czf fsa_results_$(date +%Y%m%d_%H%M%S).tar.gz fsa_*.json fsa_*.csv
```

---

## 🔍 Analyzing Results

```bash
# Extract just the overall F1 score
grep "overall_macro_f1" fsa_evaluation_results.json

# Get all F1 scores
grep "f1_score" fsa_evaluation_results.json

# View category summary
grep -A 20 "category_summary" fsa_evaluation_results.json

# Compare multiple results
diff fsa_results_1.json fsa_results_2.json

# Extract specific class metrics
python -c "import json; data=json.load(open('fsa_evaluation_results.json')); print(data['per_class_metrics']['fat-green'])"
```

---

## 🔄 Batch Processing

```bash
# Process multiple prediction files
for pred in predictions_*.json; do
    python fsa_evaluator.py "$pred" ground_truth.json
    mv fsa_evaluation_results.json "results_${pred%.json}.json"
done

# Compare multiple models
for model in model1 model2 model3; do
    python fsa_evaluator.py "${model}_predictions.json" ground_truth.json | tee "${model}_output.txt"
done
```

---

## 💾 Export & Visualization

```bash
# Convert CSV to other formats (requires additional tools)
# To Excel (requires pandas):
python -c "import pandas as pd; pd.read_csv('fsa_f1_heatmap.csv').to_excel('heatmap.xlsx')"

# Pretty print JSON with jq (if installed)
cat fsa_evaluation_results.json | jq '.'

# Extract to simple CSV (all classes)
python -c "
import json
data = json.load(open('fsa_evaluation_results.json'))
print('Class,Precision,Recall,F1-Score,Support')
for cls, metrics in data['per_class_metrics'].items():
    print(f\"{cls},{metrics['precision']},{metrics['recall']},{metrics['f1_score']},{metrics['support']}\")
" > all_classes.csv
```

---

## ⚡ One-Liners

```bash
# Full workflow
pip install scikit-learn numpy pandas && python fsa_evaluator.py pred.json truth.json && cat fsa_evaluation_results.json

# Quick check if it works
python fsa_evaluator.py 2>&1 | grep -q "Usage" && echo "✓ Script OK" || echo "✗ Script has issues"

# Get just the overall F1 score
python fsa_evaluator.py pred.json truth.json 2>&1 | grep "OVERALL MACRO F1"
```

---

## 📝 Help & Documentation

```bash
# Show script help
python fsa_evaluator.py

# View README
cat README.md
less README.md

# View quickstart
cat QUICKSTART.md

# View package summary
cat PACKAGE_SUMMARY.md

# Search documentation
grep -i "error" README.md
```

---

## 🎨 Custom Output Locations

```bash
# Run from specific directory
cd ~/my_results && python /path/to/fsa_evaluator.py /path/to/pred.json /path/to/truth.json

# Create dated output directory
mkdir results_$(date +%Y%m%d) && cd results_$(date +%Y%m%d) && python ../fsa_evaluator.py ../pred.json ../truth.json
```
