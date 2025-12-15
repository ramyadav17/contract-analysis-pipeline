import sys
import os
import joblib

# Load trained ML model
model = joblib.load("ml_clause_classifier.pkl")

def load_clauses(file_path):
    clauses = []
    with open(file_path, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()

            # Must start with a number (from segmentation)
            if not line or not line[0].isdigit():
                continue

            clause = line.split(".", 1)[1].strip()

            # ❗ Filter headings: ignore very short lines
            if len(clause.split()) < 6:
                continue

            clauses.append(clause)

    return clauses


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python ml_classify_clauses.py <clauses_file>")
        sys.exit(1)

    input_file = sys.argv[1]

    clauses = load_clauses(input_file)

    output_file = input_file.replace("_clauses.txt", "_ml_classified.txt")
    with open(output_file, "w", encoding="utf-8") as f:
        for i, clause in enumerate(clauses, 1):
            label = model.predict([clause])[0]
            f.write(f"{i}. [{label}] {clause}\n\n")

    print("ML-based clause classification complete!")
    print("Saved to:", output_file)
