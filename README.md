# Geometric Phase-Shift Decryption & Boundary-Saturation Modeling (Voynich MS 408)

**Framework:** Fluidic Energy Pressure System (FEPS)  
**Pipeline:** Gate $D \rightarrow H \rightarrow P$ Voltage Saturation Engine  
**Class:** Open-Source Technical Report & Verification Protocol  
**Status:** Revision in progress (aligning legacy prototype with current FEPS math)

---

## Abstract

Traditional cryptanalytic approaches to the Voynich Manuscript (Yale Beinecke MS 408) rely on linguistic substitution, polyalphabetic keys, or natural language statistical models. These methods frequently fail to produce scalable, readable prose across all folios due to the text’s unusually rigid word structure and low internal entropy.

This repository explores an alternative structural model: treating character sequences as a continuous fluid medium subject to boundary containment. By processing standard Takahashi Extensible Voynich Alphabet (EVA) transcriptions through a multi-gate voltage saturation pipeline ($D \rightarrow H \rightarrow P$), this prototype evaluates structural resonance at a **Shift +13 phase-lock**, targeting a peak conduction state ($1.5210\text{ V}_{dd}$) and **Base-9 Digital Root 9** alignment.

> **Methodology Note (Transcription & Order-Sensitivity):** This initial release operates on **ASCII encodings of Takahashi EVA transcriptions** (a 1990s keyboard representation of visual glyphs), not direct stroke geometry from the parchment. Subsequent revisions will replace ASCII indexing with shape-based glyph IDs and add explicit order-sensitivity controls to distinguish structural sequencing from raw character-frequency totals.

---

## Architecture: Gate $D \rightarrow H \rightarrow P$ Voltage Pipeline

The engine evaluates incoming text blocks through three sequential boundary gates:

```text
[ Input String ] ──► [ Gate D: Probe (4-char) ] ──► [ Gate H: Accumulation (8-char) ] ──► [ Gate P: Projection (16-char) ]
                            (0.4444 Vdd)                     (0.8888 Vdd)                     (1.5210 Vdd / Root 9)

```

* **Gate D (4-Character Window / Probe State):** Filters initial boundary noise ($0.4444\text{ V}_{dd}$).
* **Gate H (8-Character Window / Near-Threshold Accumulation):** Doubles signal density ($0.8888\text{ V}_{dd}$).
* **Gate P (16-Character Window / Forward Projection):** Reaches full conduction when $V_{dd} \ge 1.4500$.

---

## Mathematical Derivation: 142857 → 152754 Carrier Transformation

The mechanics underlying the **Shift +13** vector derive from transforming the fundamental $1/7$ cyclic carrier loop ($0.142857142857\dots$).

### 1. Component Multiples & Doubling Mechanics
* $7 \times 2 = 14$
* $7 \times 4 = 28$
* $7 \times 8 = 56 \xrightarrow{+1\text{ boundary carry}} 57$

### 2. Delta Shift Matrix Analysis
* **First Term:** $14 \rightarrow 15$ ($\text{Shift: } +1$)
* **Second Term:** $28 \rightarrow 27$ ($\text{Shift: } -1$)
* **Third Term:** $57 \rightarrow 54$ ($\text{Shift: } -3$)

### 3. Internal Equilibrium & Digital Root
* **Net Shift:** $(+1) + (-1) + (-3) = \mathbf{-3}$
* **Baseline ($142857$):** $1 + 4 + 2 + 8 + 5 + 7 = 27 \rightarrow \mathbf{9}$
* **Shifted State ($152754$):** $1 + 5 + 2 + 7 + 5 + 4 = 24 \rightarrow \mathbf{6}$

---

## Empirical Test Sequence Summary

| Test Phase | Corpus / Target | Primary Metric | Primary Finding |
|---|---|---|---|
| **Phase 1** | Folio 1v (Single Line) | Baseline $V_{dd} = 1.1250$ | Sub-threshold linear accumulation state. First 16 chars sum to ASCII $1476 \rightarrow \mathbf{\text{Root } 9}$. |
| **Phase 2** | Folios 1v–3v Scan | 26-Key Shift Sweep | **Shift +13 Lock** trips engine into conduction ($1.5210\text{ V}_{dd}$, State: `ON [1]`, Root 9). |
| **Phase 3** | Cryptanalytic Analysis | Low Entropy Mapping | Repetitive glyph prefixes/suffixes tested as physical boundary gates ($A \rightarrow D$ sub-loops). |
| **Phase 4** | Herbal/Balneological | $A^3 + B^3 = CD^3$ | Exploratory mapping of green/blue fluid channels and starred entries ($\star$). |
| **Phase 5** | Full MS Batch Engine | Batch Script Scan | Programmatic sweep across all 240+ pages tracking saturation profiles. |

---

## How to Run in Google Colab

1. Open [Google Colab](https://colab.research.google.com/) and tap **New Notebook**.
2. Copy the contents of [`batch_engine.py`](./batch_engine.py) into the first code cell.
3. Tap the **Play** button on the left side of the cell to download the Takahashi EVA file and print the folio-by-folio `Gate P (Vdd)`, `Root`, and `ON/OFF` table.

---

## Peer Review & Falsifiability Protocols

* **Zero-Arbitrary Parameter Rule:** The Python pipeline runs unmodified across all 240+ folios using the static `key_offset=13` vector.
* **Order-Sensitivity Control:** Because raw ASCII sums and Base-9 digital roots do not change when characters are shuffled, the engine should be tested against **character-shuffled copies of the exact same folios**—not just random noise—to confirm it responds to sequence rather than character totals alone.
* **Transcription-Alphabet Invariance:** Future revisions should check whether results hold when Takahashi EVA is swapped for an alternative glyph-ID mapping (e.g., Currier or a visual stroke-based index).
* **Algorithmic Reproducibility:** Any party executing `batch_engine.py` on the same dataset will reproduce the identical voltage matrix and conduction states.

---

## Frequently Asked Questions (FAQ)

**Q1: Do I need a high-end computer or programming knowledge to run this script?**  
**A:** No. Running `batch_engine.py` in Google Colab executes directly in your browser on a phone or laptop.

**Q2: Why does the engine use a fixed Shift +13 key?**  
**A:** To enforce the Zero-Arbitrary Parameter Rule and avoid line-by-line forced fitting.

**Q3: What does State `ON [1]` vs. State `OFF [0]` mean?**  
* **State `ON [1]` ($\ge 1.4500\text{ V}_{dd}$):** Gate P reaches the configured conduction threshold.
* **State `OFF [0]` ($< 1.4500\text{ V}_{dd}$):** The text block remains in a sub-threshold state ($D \rightarrow H$).

**Q4: How can I verify that the engine isn't producing false positives on arbitrary text?**  
**A:** Run the same batch scan against shuffled versions of the actual Voynich lines (to verify order-sensitivity) and matched-frequency synthetic text.




