import re

def remove_english(s):
    eng_pattern = r'[\s,."\'!?;:()\-]*\b(?:[A-Za-z]+\b[\s,."\'!?;:()\-]*){20,}'
    english_free = re.sub(eng_pattern, ' ', s)
    english_free = re.sub(r'\s+', ' ', english_free).strip()
    return english_free

def extract_content_child_directed(s):
    s = s.replace("[PLACEHOLDER]", "")
    clean_lines = []
    for line in s.split("\n"):
        line = "".join(line.split(":\t")[1:]).strip()
        line = re.sub(r"\b[x*]+\b", '...', line).strip() ## removes xxx style placeholders
        if not re.search(r"[a-z0-9^\u4e00-\u9fff]+", line): ## ensures hanzi (and not pinyin) in original doc
            if re.search(r"[\w\u4e00-\u9fff]", line): ## ensures meaningfully non-empty line
                if len(clean_lines) == 0:
                    clean_lines.append(line)
                elif line != clean_lines[-1]: ##ensures no sequential line repetitions (common in child speech)
                    clean_lines.append(line)

    return "\n".join(clean_lines)


def apply_to_category(row):
    results = {column: row[column] for column in zho_data.column_names}
    if row["category"] == "child-directed-speech":
        results["text"] = extract_content_child_directed(row["text"])
    else:
         results["text"] = remove_english(row["text"])

def data_cleaning(zho_data):
    return zho_data.map(apply_to_category)