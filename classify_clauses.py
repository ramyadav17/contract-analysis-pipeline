import sys
import os

CLAUSE_KEYWORDS = {
    "Confidentiality": [
        "confidential", "non-disclosure", "nda", "secret", "proprietary"
    ],
    "Termination": [
        "terminate", "termination", "terminate this agreement", "notice"
    ],
    "Governing Law": [
        "governed by", "laws of", "jurisdiction"
    ],
    "Obligations": [
        "shall", "agrees to", "responsibility", "obligation"
    ],
}

def classify_clause(clause_text):
    text = clause_text.lower()

    for label, keywords in CLAUSE_KEYWORDS.items():
        for kw in keywords:
            if kw in text:
                return label

    return "Other"

def load_clauses(file_path):
    clauses = []
    with open(file_path, "r", encoding="utf-8") as f:
        buffer = ""
        for line in f:
            line = line.strip()
            if not line:
                if buffer:
                    clauses.append(buffer)
                    buffer = ""
            else:
                buffer += " " + line
        if buffer:
            clauses.append(buffer)
    return clauses

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python classify_clauses.py <clauses_file>")
        sys.exit(1)

    input_file = sys.argv[1]

    if not os.path.exists(input_file):
        print("File not found:", input_file)
        sys.exit(1)

    clauses = load_clauses(input_file)

    output_file = input_file.replace("_clauses.txt", "_classified.txt")
    with open(output_file, "w", encoding="utf-8") as f:
        for i, clause in enumerate(clauses, 1):
            label = classify_clause(clause)
            f.write(f"{i}. [{label}] {clause}\n\n")

    print("Clause classification complete!")
    print("Saved to:", output_file)

    print("\n--- Sample Classified Clauses ---\n")
    for clause in clauses[:5]:
        print(f"[{classify_clause(clause)}]", clause[:120], "...")
