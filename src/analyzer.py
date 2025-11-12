from collections import Counter
import os

def analyze_file(file_path):
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"{file_path} not found")
    
    with open(file_path, "r", encoding="utf-8") as f:
        lines = f.readlines()
    
    word_count = 0
    words = []

    for line in lines:
        tokens = line.strip().split()
        word_count += len(tokens)
        words.extend(tokens)

    line_count = len(lines)
    avg_words = word_count/line_count if line_count else 0
    common_words = Counter(words).most_common(5)

    result = {
        "lines":line_count,
        "words":word_count,
        "avg_words_per_line":round(avg_words, 2),
        "common_words":common_words
    }

    return result

if __name__ == "__main__":
    file_path = "E:\\Projects\\text-analyzer\\data\\Sample.txt"
    analysis = analyze_file(file_path)
    print("File Analysis Summary: ")
    print(analysis)