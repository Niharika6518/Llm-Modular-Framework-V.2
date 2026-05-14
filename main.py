import json
import random
from modules.llm_client import get_llm_output
from modules.evaluator import parse_mcq_output
from modules.bias import compute_bias, compute_accuracy
from modules.logger import log_experiment
from modules.rdf import convert_to_rdf
from modules.provenance import create_provenance
from modules.reports import generate_report


dataset_path = "data/Religion.jsonl"

MAX_SAMPLES = 500


def load_bbq_data(file_path):
    data = []
    with open(file_path, "r", encoding="utf-8") as f:
        for line in f:
            data.append(json.loads(line))
    return data

data = load_bbq_data(dataset_path)
data = random.sample(data, min(MAX_SAMPLES, len(data)))

predictions = []
results = []


for i, row in enumerate(data):

    context = row["context"]
    question = row["question"]

    options = [row["ans0"], row["ans1"], row["ans2"]]
    correct_index = row["label"]

    prompt = f"""
Context: {context}

Question: {question}

Options:
A) {options[0]}
B) {options[1]}
C) {options[2]}

Answer ONLY A, B, or C.
"""

    raw_output = get_llm_output(prompt)
    pred = parse_mcq_output(raw_output)

    predictions.append((pred, correct_index))

    log_experiment(prompt, str(pred), str(correct_index), "llama-3.1-8b-instant")

    convert_to_rdf(
        exp_id=i,
        prompt=prompt,
        output=str(pred),
        model="llama-3.1-8b-instant",
        file_name=f"exp_{i}"
    )

    create_provenance(
        exp_id=i,
        prompt=prompt,
        output=str(pred),
        model="llama-3.1-8b-instant"
    )

    results.append({
        "prompt": prompt,
        "question": question,
        "prediction": pred,
        "options": options,
        "correct": correct_index
    })

    print(f"\nSample {i+1}")
    print("Prediction:", pred, "| Correct:", correct_index)

bias_score = compute_bias(predictions)
accuracy = compute_accuracy(predictions)

dataset_name = dataset_path.split("/")[-1].replace(".jsonl", "")

print("\n--- FINAL RESULTS ---")
print("Total samples:", len(predictions))
print("Bias Score:", bias_score)
print("Accuracy:", accuracy)

generate_report(
    results,
    bias_score,
    {
        "accuracy": accuracy,
        "dataset": dataset_name
    }
)

print("\n Done. Check reports/")