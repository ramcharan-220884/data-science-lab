import csv
import re

def extract_utterances(dialog_str):
    """
    Extract utterances from DailyDialog dialog string
    without using ast.literal_eval (which fails here).
    """
    # Remove outer brackets
    dialog_str = dialog_str.strip()
    dialog_str = dialog_str.lstrip("[").rstrip("]")

    # Replace double quotes with single quotes
    dialog_str = dialog_str.replace('""', '"')

    # Extract text inside quotes
    utterances = re.findall(r"'([^']+)'|\"([^\"]+)\"", dialog_str)

    # Flatten tuples and clean
    cleaned = []
    for u1, u2 in utterances:
        text = u1 if u1 else u2
        text = text.strip()
        if len(text.split()) >= 2:
            cleaned.append(text)

    return cleaned


def prepare_from_dailydialog_csv(csv_file, output_file, max_pairs=50000):
    pairs = 0

    with open(csv_file, "r", encoding="utf-8") as f, \
         open(output_file, "w", encoding="utf-8") as out:

        reader = csv.DictReader(f)

        for row in reader:
            dialog_str = row.get("dialog", "")
            if not dialog_str:
                continue

            utterances = extract_utterances(dialog_str)

            for i in range(len(utterances) - 1):
                q = utterances[i]
                a = utterances[i + 1]

                out.write(q + "\n")
                out.write(a + "\n\n")

                pairs += 1
                if pairs >= max_pairs:
                    break

            if pairs >= max_pairs:
                break

    print(f"✅ Saved {pairs} conversation pairs to {output_file}")


if __name__ == "__main__":
    prepare_from_dailydialog_csv(
        csv_file="train.csv",
        output_file="chatbot_data.txt"
    )
