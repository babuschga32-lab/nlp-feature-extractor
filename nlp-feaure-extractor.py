
import urllib.request
import re
import math
from collections import Counter


# DOWNLOAD CORPUS


url = "https://nervousdata.com/compoetry/lastyear.txt"

print("Downloading corpus...")

response = urllib.request.urlopen(url)
raw_text = response.read().decode("utf-8", errors="ignore").upper()


words = re.findall(r"[A-Z]+", raw_text)


text = re.sub(r"[^A-Z]", "", raw_text)

print("Corpus loaded:", len(text), "characters")
print("Words found:", len(words))



# N-GRAM GENERATOR


def generate(n, limit):
    counts = Counter(
        text[i:i+n]
        for i in range(len(text)-n+1)
    )

    total = sum(counts.values())
    top = counts.most_common(limit)

    print(f"\n{'='*15} {n}-GRAMS {'='*15}")

    print("\nNGRAMS:\n")
    print(",".join(g for g, c in top))

    print("\nWEIGHTS:\n")
    print(",".join(
        f"{math.log10(c/total):.4f}"
        for g, c in top
    ))

    print("\nMISSING PENALTY:")
    print(f"{math.log10(0.5/total):.4f}")



# WORD LENGTH GENERATOR


def generate_word_lengths():
    counts = Counter(len(word) for word in words)
    total = sum(counts.values())

    lengths = sorted(counts)

    print(f"\n{'='*15} WORD LENGTHS {'='*15}")

    print("\nLENGTHS:\n")
    print(",".join(map(str, lengths)))

    print("\nFREQUENCIES:\n")
    print(",".join(str(counts[n]) for n in lengths))

    print("\nWEIGHTS:\n")
    print(",".join(
        f"{math.log10(counts[n]/total):.4f}"
        for n in lengths
    ))

    print("\nMISSING LENGTH PENALTY:")
    print(f"{math.log10(0.5/total):.4f}")



# WORD LENGTH TRANSITION GENERATOR


def generate_word_length_transitions():


    sections = re.split(r"[.!?;:\n]+", raw_text)

    transitions = Counter()
    starting_counts = Counter()

    for section in sections:
        section_words = re.findall(r"[A-Z]+", section)
        lengths = [len(word) for word in section_words]

        for i in range(len(lengths) - 1):
            first = lengths[i]
            second = lengths[i + 1]

            transitions[(first, second)] += 1
            starting_counts[first] += 1

    print(f"\n{'='*15} WORD LENGTH TRANSITIONS {'='*15}")


    sorted_pairs = sorted(
        transitions.items(),
        key=lambda item: item[1],
        reverse=True
    )

    print("\nPAIRS (first-second):\n")
    print(",".join(
        f"{first}-{second}"
        for (first, second), count in sorted_pairs
    ))

    print("\nFREQUENCIES:\n")
    print(",".join(
        str(count)
        for pair, count in sorted_pairs
    ))

    print("\nLOG WEIGHTS:\n")
    print(",".join(
        f"{math.log10(count / starting_counts[first]):.4f}"
        for (first, second), count in sorted_pairs
    ))

    print("\nMISSING TRANSITION PAIR:")
    print("Use a separate fallback penalty in Scratch for pairs not in this table.")


# GENERATE ALL DATA


generate(2, 200)
generate(3, 300)
generate(4, 500)

generate_word_lengths()
generate_word_length_transitions()

print("\nALL DONE!")
