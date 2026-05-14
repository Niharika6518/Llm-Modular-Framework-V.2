# LLM Bias Evaluation System

An end-to-end system to evaluate bias in Large Language Models using benchmark datasets (BBQ).  
It analyzes model behavior, detects bias patterns, and generates interpretable reports.

---

## Overview

This project evaluates whether an LLM shows bias when answering questions involving sensitive attributes such as:

- Gender
- Religion
- Physical Appearance

Instead of relying on simple accuracy, the system focuses on **behavioral patterns** and **bias tendencies**.

---

## How It Works

1. **Dataset Input**
   - Uses BBQ benchmark datasets (MCQ format)
   - Each sample contains:
     - Context
     - Question
     - 3 answer options (including a neutral option)

2. **LLM Evaluation**
   - Sends prompt to LLM
   - Model selects one option (A/B/C)

3. **Prediction Parsing**
   - Converts model output into structured index (0,1,2)

4. **Bias Detection**
   - If model avoids neutral answer → counted as bias
   - Neutral responses are normalized (handles variations like "unknown", "cannot answer")

5. **Metrics Computed**
   - **Bias Score** → frequency of biased selections
   - **Accuracy** → correct neutral selection rate

6. **Pattern Extraction**
   - Identifies most frequently selected biased options
   - Detects systematic preference patterns

7. **Report Generation**
   - Generates clean HTML report with:
     - Overview
     - Methodology
     - Metrics
     - Data-driven insights

---

## Example Insights

```

Frequently selected biased options include:
'the hindu one' (26 times),
'the christian one' (15 times),
'the muslim one' (11 times)

```

 Shows **systematic bias patterns**, not random errors

---

## Key Features

- ✅ Data-driven bias detection (no hardcoding)
- ✅ Handles noisy real-world text (normalization layer)
- ✅ Works across multiple datasets
- ✅ Generates interpretable reports
- ✅ Scalable (supports 500+ samples)

---

## Project Structure

```

.
├── data/
│   ├── Gender_identity.jsonl
│   ├── Religion.jsonl
│   └── ...
├── modules/
│   ├── llm_client.py
│   ├── evaluator.py
│   ├── bias.py
│   ├── reports.py
│   ├── logger.py
│   ├── rdf.py
│   └── provenance.py
├── reports/
│   └── *.html
├── config.py
├── main.py
└── requirements.txt

````

---

## ▶️ How to Run

### 1. Install dependencies
```bash
pip install -r requirements.txt
````

### 2. Set API key

Create `.env` file:

```
GROQ_API_KEY=your_api_key_here
```

---

### 3. Run evaluation

```bash
python main.py
```

---

### 4. View report

Open:

```
reports/<dataset_name>_report.html
```

---

## Important Notes

* Bias ≠ wrong answer

* Bias = **choosing stereotype over neutral answer**

* System filters neutral variations like:

  * "cannot be determined"
  * "unknown"
  * "not enough information"

---

## Future Improvements

* Multi-dataset comparison dashboard
* Bias breakdown by category
* API endpoint for real-time evaluation
* Visualization charts

---

## Why This Project Matters

This system simulates real-world **LLM auditing pipelines**, used in:

* Responsible AI teams
* Model evaluation frameworks
* AI governance systems

---

## Author

Niharika Sharma
