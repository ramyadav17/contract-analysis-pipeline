import sys
import os

RISK_RULES = {
    "Termination": {
        "keywords": ["terminate", "termination"],
        "risk": "Medium",
        "reason": "Early or easy termination clause detected"
    },
    "Confidentiality": {
        "keywords": ["confidential", "non-disclosure"],
        "risk": "Low",
        "reason": "Confidentiality obligation present"
    },
    "Governing Law": {
        "keywords": ["governed by", "laws of"],
        "risk": "Low",
        "reason": "Governing law clearly defined"
    },
    "Obligations": {
        "keywords": ["shall", "agrees to"],
        "risk": "Medium",
        "reason": "Binding obligations detected"
    }
}

def load_classified_clauses(file_path):
    clauses = []
    with open(file_path, "r", encoding="utf-8") as f:
        for line in f:
            if line.strip():
                clauses.append(line.strip())
    return clauses

def analyze_risk(clause):
    text = clause.lower()

    for clause_type, rule in RISK_RULES.items():
        for kw in rule["keywords"]:
            if kw in text:
                return rule["risk"], rule["reason"]

    return "Low", "No significant risk detected"

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python risk_analysis.py <classified_clauses_file>")
        sys.exit(1)

    input_file = sys.argv[1]

    if not os.path.exists(input_file):
        print("File not found:", input_file)
        sys.exit(1)

    clauses = load_classified_clauses(input_file)

    output_file = input_file.replace("_classified.txt", "_risk_report.txt")
    with open(output_file, "w", encoding="utf-8") as f:
        for clause in clauses:
            risk, reason = analyze_risk(clause)
            f.write(f"Clause: {clause}\n")
            f.write(f"Risk Level: {risk}\n")
            f.write(f"Reason: {reason}\n")
            f.write("-" * 60 + "\n")

    print("Risk analysis complete!")
    print("Saved to:", output_file)

    print("\n--- Sample Risk Flags ---\n")
    for clause in clauses[:5]:
        risk, reason = analyze_risk(clause)
        print("Risk:", risk, "|", reason)
        print("Clause:", clause[:100], "...\n")
