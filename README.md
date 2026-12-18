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



