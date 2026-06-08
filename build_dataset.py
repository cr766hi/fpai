import pandas as pd
from pathlib import Path

ROOT_FOLDER = "."

rows = []

for py_file in Path(ROOT_FOLDER).rglob("*.py"):

    # Skip script generator sendiri
    if py_file.name == "build_dataset.py":
        continue

    filename = py_file.stem.lower()

    with open(py_file, "r", encoding="utf-8") as f:
        code = f.read()

    if filename.startswith("human_"):
        llm = "Human"
        label = 0

    elif filename.startswith("gpt_"):
        llm = "GPT-4o"
        label = 1

    elif filename.startswith("gemini_"):
        llm = "Gemini"
        label = 1

    elif filename.startswith("claude_"):
        llm = "Claude"
        label = 1

    else:
        print(f"[SKIP] {py_file}")
        continue

    rows.append({
        "dataset_source": "self_constructed",
        "llm": llm,
        "code": code,
        "label": label
    })

df = pd.DataFrame(rows)

print(f"Total samples: {len(df)}")

print("\nDistribusi label:")
print(df["label"].value_counts())

print("\nDistribusi LLM:")
print(df["llm"].value_counts())

df.to_csv(
    "self_constructed_dataset.csv",
    index=False,
    encoding="utf-8"
)

print("\nSaved: self_constructed_dataset.csv")