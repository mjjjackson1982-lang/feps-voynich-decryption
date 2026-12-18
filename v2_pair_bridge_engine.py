# ==============================================================================
# FEPS VOYNICH MANUSCRIPT — V2 PAIR & BRIDGE ENGINE (Google Colab Ready)
# ==============================================================================
# Replaces hardcoded 26-letter ASCII sums with:
#   1. Data-driven single-symbol inventory & midpoint split
#   2. Top-54 Binary Pair (digraph) layer & 27|27 split
#   3. Two-layer coordinates: Binary Pair (a, b) + Base-9 Digital Root
#   4. Directional Bridge Rungs: Pair A -> Spacer -> Pair B (one-way gates)
#   5. Shuffled-text control to verify real order-sensitivity
# ==============================================================================

import urllib.request
import random
from collections import Counter

DATASET_URL = "https://raw.githubusercontent.com/richardfirth/voynich-eva/master/voynich_takahashi_eva.txt"
DATA_FILE = "voynich_takahashi_eva.txt"
TOP_PAIR_LIMIT = 54   # 27 | 27 paired-unit field
RANDOM_SEED = 42

# 1. FETCH DATASET
print("[1/5] Downloading Takahashi EVA transcription dataset...")
try:
    urllib.request.urlretrieve(DATASET_URL, DATA_FILE)
    print("      Dataset downloaded successfully.\n")
except Exception as e:
    print(f"      Download failed ({e}). Using synthetic fallback buffer...")
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        f.write(
            "<f1r>\nfachys ykal ar ataiin shory cthres y kor sholdy\n"
            "<f1v>\nchol chol chol cthaiin chol cthaiin shol cthy\n"
            "<f2r>\nchedy qokeedy chol cthaiin daiin shol cthey\n"
        )


def parse_words(file_path):
    """Extracts lowercase alphabetic Voynich tokens from EVA file."""
    words = []
    with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
        for line in f:
            if line.startswith("<") or line.startswith("#"):
                continue
            clean = "".join(c.lower() if c.isalpha() or c == " " else " " for c in line)
            words.extend(w for w in clean.split() if w)
    return words


def digital_root(n):
    """Base-9 digital root (1..9, or 0 for 0)."""
    if n == 0:
        return 0
    r = n % 9
    return 9 if r == 0 else r


def build_layers(words, top_k=TOP_PAIR_LIMIT):
    """Builds single-glyph inventory and top-K binary pair table."""
    char_counts = Counter()
    pair_counts = Counter()

    for w in words:
        for c in w:
            char_counts[c] += 1
        for i in range(len(w) - 1):
            pair_counts[w[i : i + 2]] += 1

    # Single-unit layer sorted by frequency
    singles = [ch for ch, _ in char_counts.most_common()]
    single_id = {ch: idx + 1 for idx, ch in enumerate(singles)}

    # Paired-unit (binary) layer: top K recurring adjacent pairs
    top_pairs = pair_counts.most_common(top_k)
    pair_table = {}
    for rank, (pair, count) in enumerate(top_pairs, start=1):
        a, b = single_id[pair[0]], single_id[pair[1]]
        root = digital_root(a + b)
        pair_table[pair] = {
            "rank": rank,
            "count": count,
            "binary_coord": (a, b),
            "root": root,
        }

    return singles, single_id, pair_table, pair_counts


def find_bridge_transitions(words, pair_set):
    """
    Finds directional 3-step bridges inside words:
        (Pair A) -> [single spacer] -> (Pair B)
    """
    bridges = Counter()
    for w in words:
        # Slide a 5-char window: [p1:2][spacer:1][p2:2]
        for i in range(len(w) - 4):
            p1 = w[i : i + 2]
            spacer = w[i + 2]
            p2 = w[i + 3 : i + 5]
            if p1 in pair_set and p2 in pair_set:
                bridges[(p1, spacer, p2)] += 1
    return bridges


def shuffle_words(words, seed=RANDOM_SEED):
    """Shuffles characters inside each word to destroy sequence order."""
    rng = random.Random(seed)
    shuffled = []
    for w in words:
        chars = list(w)
        rng.shuffle(chars)
        shuffled.append("".join(chars))
    return shuffled


# 2. LOAD CORPUS
words = parse_words(DATA_FILE)
print(f"[2/5] Parsed {len(words):,} words across the corpus.")

# 3. BUILD SINGLE & BINARY-PAIR LAYERS
singles, single_id, pair_table, real_pair_counts = build_layers(words, TOP_PAIR_LIMIT)
pair_set = set(pair_table.keys())

n_single = len(singles)
n_pairs = len(pair_table)
print(f"[3/5] Single-Symbol Inventory : {n_single} symbols (midpoint split: {n_single/2:.1f} | {n_single/2:.1f})")
print(f"      Top Binary-Pair Field   : {n_pairs} pairs   (midpoint split: {n_pairs/2:.1f} | {n_pairs/2:.1f})")

print("\n      TOP 15 LOCKED BINARY PAIRS (Binary Coord -> Base-9 Root):")
print("      " + "-" * 60)
print(f"      {'RANK':<5} | {'PAIR':<5} | {'COUNT':<8} | {'COORD (a,b)':<12} | {'ROOT':<4}")
print("      " + "-" * 60)
for pair, info in list(pair_table.items())[:15]:
    print(
        f"      {info['rank']:<5} | {pair:<5} | {info['count']:<8,} | "
        f"{str(info['binary_coord']):<12} | {info['root']:<4}"
    )

# 4. MAP DIRECTIONAL BRIDGE RUNGS (Real vs. Shuffled Control)
print("\n[4/5] Mapping directional bridge rungs: (Pair A) -> [Spacer] -> (Pair B)...")
real_bridges = find_bridge_transitions(words, pair_set)

shuf_words = shuffle_words(words)
_, _, _, shuf_pair_counts = build_layers(shuf_words, TOP_PAIR_LIMIT)
shuf_bridges = find_bridge_transitions(shuf_words, pair_set)

print(f"      Total real bridge hits     : {sum(real_bridges.values()):,}")
print(f"      Total shuffled bridge hits : {sum(shuf_bridges.values()):,}")

# 5. DETECT ONE-WAY (DIRECTIONAL) GATES
print("\n[5/5] TOP 10 DIRECTIONAL BRIDGE RUNGS (Forward vs. Reverse):")
print("      " + "-" * 64)
print(f"      {'BRIDGE (A -> s -> B)':<22} | {'FWD':<6} | {'REV':<6} | {'SHUF FWD':<8}")
print("      " + "-" * 64)
for (p1, s, p2), fwd in real_bridges.most_common(10):
    rev = real_bridges.get((p2, s, p1), 0)
    shuf_fwd = shuf_bridges.get((p1, s, p2), 0)
    label = f"{p1} -> [{s}] -> {p2}"
    print(f"      {label:<22} | {fwd:<6,} | {rev:<6,} | {shuf_fwd:<8,}")
print("      " + "-" * 64)

# Quick order-sensitivity check on top 10 pairs
top_10_pairs = list(pair_table.keys())[:10]
real_top10_sum = sum(real_pair_counts[p] for p in top_10_pairs)
shuf_top10_sum = sum(shuf_pair_counts[p] for p in top_10_pairs)
ratio = real_top10_sum / max(shuf_top10_sum, 1)

print(f"\nORDER-SENSITIVITY CHECK (Top 10 Pairs):")
print(f"  Real Voynich count : {real_top10_sum:,}")
print(f"  Shuffled control   : {shuf_top10_sum:,}")
print(f"  Lock-in Ratio      : {ratio:.2f}x (values well above 1.0x confirm real sequence locking)")
