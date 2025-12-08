# FoodBench-QA: Shared Task on Grounded Food & Nutrition Question Answering

## 📋 Overview

This repository contains datasets and evaluation tools for multiple food-related NLP tasks, including named entity linking, nutritional assessment, and food safety classification.

---

## 📁 Dataset Structure

### 1. Additional Datasets
Supporting resources shared across tasks (optional):
- **Household_Cooking_Measurements_Conversion** - Cooking unit conversions
- **Ingredient_Nutrient_Assessment** - Nutritional data for ingredients
- **Ingredient_Synonyms_Identification** - Alternative ingredient names

---

### 2. Artificial NEL (Named Entity Linking)
Artificially generated Named Entity Linking datasets for three ontologies:

**Ontology Subfolders:**
- `foodon/` - FoodOn ontology
- `hansard/` - Hansard ontology  
- `snomedct/` - SNOMED CT ontology

**Each subfolder contains:**
- `artificial_NEL_train.txt` - Training prompts
- `artificial_NEL_train_predictions.json` - Expected structured output for training data

**`Evaluation/`**
- `evaluate_ner_nel.py` - Main evaluation script
- `test_multi_tag_evaluation.py` - Multi-tag testing
- Reference files and documentation
- **Metrics:** Macro-F1 for NER, NEL, and joint multi-tag evaluation

**Goal:** Link food entities to ontology identifiers

---

### 3. FSA (Food Safety / Traffic-Light Assessment)
Classify recipes using the FSA traffic-light system for healthiness assessment.

#### Subfolders:

**`ingredients/`**
- Prompts contain:
  - Ingredient list
  - Quantities

**`title/`**
- Prompts contain:
  - Recipe title
  - Ingredients + quantities

**`Evaluation/`**
- Evaluation scripts
- Test examples
- **Metrics:** Macro-Averaged and Weighted F1 per FSA class (green/amber/red)

---

### 4. NER+NEL (Named Entity Recognition + Linking)
Joint task combining entity recognition and ontology linking.

#### Subfolders:

**`CafeteriaFCD/`** - Recipe descriptions
- `NER_NEL_train.txt`
- `NER_NEL_train_predictions.json`

**`CafeteriaSA/`** - Scientific abstracts
- Similar structure to CafeteriaFCD

**`Evaluation/`**
- `evaluate_ner_nel.py` - Main evaluation script
- `test_multi_tag_evaluation.py` - Multi-tag testing
- Reference files and documentation
- **Metrics:** Macro-F1 for NER, NEL, and joint multi-tag evaluation

---

### 5. Recipe Nutrient Assessment
Predict nutrient values (calories, fat, carbs, sugars, protein, salt) from recipe information.

Evaluation follows **EU Regulation 1169/2011** tolerance standards, producing accuracy scores based on whether predictions fall within accepted deviation ranges per nutrient.

#### Subfolders:

**`ingredients/`**
- `dataset_training_nutrient_estimation.json`
- `dataset_training_nutrient_estimation.txt`

**`title/`**
- Includes recipe title + ingredients + quantities
- **Purpose:** Compare whether adding recipe title improves nutrient estimation

**`Evaluation/`**
- `nutrient_accuracy_parser.py` - Basic parser
- `nutrient_accuracy_parser_enhanced.py` - Enhanced parser
- `example_usage.py` - Usage examples
- `QUICKSTART.md` - Quick start guide
- `README.md` - Detailed documentation
- Test examples folder
- **Evaluation Result:** Accuracy per nutrient based on tolerance-aware scoring

---

## 📝 Data Format Example

Datasets are provided in TXT format with instruction-response pairs:

```
[INST] Gauge the nutritional content per 100 g in a recipe made with these ingredients: 1 cup water, bottled, generic, 1 tablespoon oil, olive, salad or cooking, 3/4 teaspoon salt, table, 3 cup wheat flours, bread, unenriched, 2 teaspoon sugars, granulated, 1 teaspoon wheat flours, bread, unenriched, 2 teaspoon spices, parsley, dried, 1 teaspoon semolina, unenriched [/INST] Nutritional values for each 100 g: energy - 188.51, fat - 2.32, protein - 5.71, salt - 22.44, saturates - 0.33, sugars - 1.10.
```

---

## 🎯 Evaluation

Model performance is evaluated across three complementary tasks, each with task-specific metrics:

### Nutrient Estimation
- **Protocol:** EU Regulation 1169/2011 (Bairati, 2017)
- **Metric:** Accuracy based on whether predictions fall within legally accepted tolerance intervals
- **Not a numerical regression task** - uses tolerance-based classification

### FSA Traffic-Light Prediction
- **Task:** Assign traffic-light labels (green/amber/red) for nutrients (fat, saturated fat, sugar, salt)
- **Metric:** F1 score for each combination of label and nutrient

### NER/NEL
- **Standard:** Entity-centric evaluation (food and biomedical NLP)
- **Metrics:** Macro-Averaged and Weighted F1 across all entity types

---

## 🚀 Implementation Notes

1. **Task-specific parsers:** Each task has its own evaluation parser
2. **Submission format:** Upload results as separate JSON files per task
3. **Flexible participation:** Teams may report results for all tasks or focus on one
4. **Consistent evaluation:** The same parsers used for testing will be used for final evaluation

---

## 📧 Contact

For questions or clarifications, please contact the organizers by email.

---

## 📂 Quick Start

1. **Choose your task(s)** from the available datasets
2. **Download the training data** from the respective folders
3. **Develop your model** using the provided examples
4. **Test locally** using the evaluation scripts in `Evaluation/` folders
5. **Submit predictions** as JSON files for each completed task

Good luck! 🎉
