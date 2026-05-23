import re
import string
from collections import defaultdict, Counter

# Load file 
FILE_PATH = "dummy.txt"

with open(FILE_PATH, "r", encoding="utf-8") as f:
    raw_text = f.read()

# Helper: clean words (strip punctuation, lowercase) 
def extract_words(text):
    """Return a list of lowercase words stripped of surrounding punctuation."""
    return [w.strip(string.punctuation).lower() for w in text.split() if w.strip(string.punctuation)]

words = extract_words(raw_text)


# 1. Word-length groups
length_groups = {
    "5 letters":        [],
    "6 letters":        [],
    "7 letters":        [],
    "less than 5":      [],
    "more than 7":      [],
}

for word in words:
    n = len(word)
    if n < 5:
        length_groups["less than 5"].append(word)
    elif n == 5:
        length_groups["5 letters"].append(word)
    elif n == 6:
        length_groups["6 letters"].append(word)
    elif n == 7:
        length_groups["7 letters"].append(word)
    else:
        length_groups["more than 7"].append(word)



# 2. Words that appear more than once
word_counts = Counter(words)
repeated_words = {word: count for word, count in word_counts.items() if count > 1}

# 3. Words starting with a vowel
VOWELS = set("aeiou")
vowel_words = [word for word in words if word and word[0] in VOWELS]
vowel_word_count = len(vowel_words)


# 4. Total number of words
total_words = len(words)

# 5. Total number of sentences
sentences = re.split(r'(?<=[.!?])\s+', raw_text.strip())
sentences = [s for s in sentences if s]
total_sentences = len(sentences)

# 6. Total number of punctuation marks
punctuation_chars = [ch for ch in raw_text if ch in string.punctuation]
total_punctuation = len(punctuation_chars)
punctuation_breakdown = Counter(punctuation_chars)

# 7. Words grouped by starting alphabet
alpha_groups = defaultdict(list)
for word in words:
    if word and word[0].isalpha():
        alpha_groups[word[0]].append(word)

alpha_groups = dict(sorted(alpha_groups.items()))  # sort a–z

# Pretty-print all results 
SEP = "═" * 65

def header(title):
    print(f"\n{SEP}")
    print(f"  {title}")
    print(SEP)

# 1 
header("1. WORD-LENGTH GROUPS")
for label, group in length_groups.items():
    unique = sorted(set(group))
    print(f"\n  [{label.upper()}]  →  {len(group)} occurrence(s), {len(unique)} unique word(s)")
    print(f"  Words : {', '.join(unique) if unique else '—'}")

# 2 
header("2. WORDS APPEARING MORE THAN ONCE")
if repeated_words:
    for word, count in sorted(repeated_words.items(), key=lambda x: -x[1]):
        print(f"  {word!r:<25} appeared {count} time(s)")
else:
    print("  No repeated words found.")

# 3 
header("3. WORDS STARTING WITH A VOWEL")
print(f"\n  Total count  : {vowel_word_count}")
print(f"  Unique words : {', '.join(sorted(set(vowel_words)))}")

# 4 
header("4. TOTAL NUMBER OF WORDS")
print(f"\n  {total_words} words")

# 5 
header("5. TOTAL NUMBER OF SENTENCES")
print(f"\n  {total_sentences} sentence(s)")
for i, s in enumerate(sentences, 1):
    preview = s[:80] + ("…" if len(s) > 80 else "")
    print(f"  [{i}] {preview}")

# 6 
header("6. TOTAL NUMBER OF PUNCTUATION MARKS")
print(f"\n  Total : {total_punctuation}")
print("  Breakdown:")
for char, cnt in sorted(punctuation_breakdown.items()):
    name = {
        ".": "period", ",": "comma", "'": "apostrophe", "-": "hyphen",
        "!": "exclamation", "?": "question mark", ":": "colon",
        ";": "semicolon", '"': "double-quote", "(": "open-paren",
        ")": "close-paren",
    }.get(char, "other")
    print(f"    '{char}'  ({name:<16})  →  {cnt}")

# 7 
header("7. WORDS GROUPED BY STARTING LETTER")
for letter, group in alpha_groups.items():
    unique = sorted(set(group))
    print(f"\n  [{letter.upper()}]  ({len(group)} occurrence(s), {len(unique)} unique)")
    print(f"  {', '.join(unique)}")

print(f"\n{SEP}\n  Analysis complete.\n{SEP}\n")
