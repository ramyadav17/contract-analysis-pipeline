import sys
import os
import spacy

# Load spaCy English model
nlp = spacy.load("en_core_web_sm")

def load_clauses(file_path):
    clauses = []
    with open(file_path, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line and not line[0].isdigit():
                clauses.append(line)
    return clauses

def extract_entities(text):
    doc = nlp(text)
    entities = []
    for ent in doc.ents:
        entities.append((ent.text, ent.label_))
    return entities

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python extract_entities.py <classified_clauses_file>")
        sys.exit(1)

    input_file = sys.argv[1]

    if not os.path.exists(input_file):
        print("File not found:", input_file)
        sys.exit(1)

    clauses = load_clauses(input_file)

    output_file = input_file.replace("_classified.txt", "_entities.txt")
    with open(output_file, "w", encoding="utf-8") as f:
        for clause in clauses:
            ents = extract_entities(clause)
            if ents:
                f.write(f"Clause: {clause}\n")
                f.write("Entities:\n")
                for text, label in ents:
                    f.write(f"  - {text} ({label})\n")
                f.write("\n")

    print("Entity extraction complete!")
    print("Saved to:", output_file)

    print("\n--- Sample Entities ---\n")
    for clause in clauses[:5]:
        ents = extract_entities(clause)
        if ents:
            print("Clause:", clause[:80], "...")
            print("Entities:", ents)
