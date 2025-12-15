import re
import sys
import os

def segment_clauses(text):
    text = text.replace("\r", "")

    # Remove numbering like "1.", "2.", "3."
    text = re.sub(r"\n?\s*\d+\.\s*", " ", text)

    # Known clause headings
    headings = [
        "Confidential Information",
        "Obligations of Receiving Party",
        "Exclusions",
        "Term",
        "Termination",
        "Governing Law",
        "IN WITNESS WHEREOF"
    ]

    # Insert sentence breaks before headings
    for h in headings:
        text = text.replace(h, f"\n{h}")

    lines = [line.strip() for line in text.split("\n") if line.strip()]

    clauses = []
    buffer = ""

    for line in lines:
        lower = line.lower()

        # Skip pure headings
        if lower in [h.lower() for h in headings]:
            continue

        if not buffer:
            buffer = line
        elif buffer.endswith((".", ")", ";")):
            clauses.append(buffer)
            buffer = line
        else:
            buffer += " " + line

    if buffer:
        clauses.append(buffer)

    # Keep only meaningful clauses
    final_clauses = []
    for clause in clauses:
        if len(clause.split()) >= 8:
            final_clauses.append(clause)

    return final_clauses



def main():
    if len(sys.argv) < 2:
        print("Usage: python segment_clauses.py <extracted_text_file>")
        sys.exit(1)

    input_file = sys.argv[1]

    if not os.path.exists(input_file):
        print("File not found:", input_file)
        sys.exit(1)

    with open(input_file, "r", encoding="utf-8") as f:
        text = f.read()

    clauses = segment_clauses(text)

    output_file = input_file.replace("_extracted.txt", "_clauses.txt")
    with open(output_file, "w", encoding="utf-8") as f:
        for i, clause in enumerate(clauses, 1):
            f.write(f"{i}. {clause}\n\n")

    print("Clause segmentation complete!")
    print("Total clauses:", len(clauses))
    print("Saved to:", output_file)


if __name__ == "__main__":
    main()
