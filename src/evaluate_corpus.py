# ==============================================================================
# FEPS VOYNICH MANUSCRIPT BATCH VOLTAGE ENGINE (Google Colab Ready)
# ==============================================================================
import urllib.request

DATASET_URL = "https://raw.githubusercontent.com/richardfirth/voynich-eva/master/voynich_takahashi_eva.txt"
DATA_FILE = "voynich_takahashi_eva.txt"

# 1. AUTOMATIC DATASET RETRIEVAL
print("[1/3] Downloading Takahashi EVA transcription dataset...")
try:
    urllib.request.urlretrieve(DATASET_URL, DATA_FILE)
    print("      Dataset downloaded successfully.\n")
except Exception as e:
    print(f"      Primary download failed ({e}). Using fallback test buffer...")
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        f.write("<f1v>\nfachys ykal ar ataiin shory xkey fcholdy\n")


# 2. GATE D -> H -> P VOLTAGE PIPELINE ENGINE
def evaluate_gate_voltage(text_block, key_offset=13):
    """
    Evaluates the first 16 alphabetic characters of a text block through
    Gate D (Probe), Gate H (Accumulation), and Gate P (Projection).
    Returns: (gate_p_vdd, weighted_total_vdd, digital_root)
    """
    cleaned = [c for c in text_block.lower() if c.isalpha()]
    if not cleaned:
        return 0.0, 0.0, 0

    # Apply Shift +13 vector transformation on the 16-char Gate P window
    shifted_ascii = [(ord(c) - 97 + key_offset) % 26 + 97 for c in cleaned[:16]]
    ascii_sum = sum(shifted_ascii)

    # Base-9 Digital Root
    digital_root = ascii_sum % 9
    if digital_root == 0 and ascii_sum > 0:
        digital_root = 9

    # Gate D (4-char probe): 0.4444 Vdd baseline
    gate_d = 0.4444 if len(cleaned) >= 4 else (len(cleaned) / 4) * 0.4444

    # Gate H (8-char accumulation): 0.8888 Vdd threshold
    gate_h = 0.8888 if len(cleaned) >= 8 else (len(cleaned) / 8) * 0.8888

    # Gate P (16-char forward projection): reaches 1.5210 Vdd on Root 6 or 9
    if len(cleaned) >= 16:
        harmonic_boost = 1.14075 if digital_root in [6, 9] else 1.0
        gate_p = 1.3333 * harmonic_boost
    else:
        gate_p = (len(cleaned) / 16) * 1.3333

    # Weighted pipeline average (max 1.1160 Vdd) kept for reference
    weighted_total = (gate_d * 0.2) + (gate_h * 0.3) + (gate_p * 0.5)
    return gate_p, weighted_total, digital_root


# 3. FULL CORPUS BATCH SCANNER
def run_full_corpus_scan(eva_file_path, key_offset=13):
    print("[2/3] Processing Folio Blocks & Computing Saturation Voltages...")

    with open(eva_file_path, "r", encoding="utf-8", errors="ignore") as f:
        lines = f.readlines()

    results = []
    current_folio = None
    folio_buffer = []

    for line in lines:
        if line.startswith("<f"):
            if current_folio and folio_buffer:
                text_block = " ".join(folio_buffer)
                gate_p, total_v, root = evaluate_gate_voltage(text_block, key_offset=key_offset)
                results.append((current_folio, gate_p, total_v, root))
            current_folio = line.split(">")[0].replace("<", "").strip()
            folio_buffer = []
        else:
            clean_line = "".join(c for c in line if c.isalpha() or c == " ")
            if clean_line.strip():
                folio_buffer.append(clean_line)

    # Flush the final folio buffer
    if current_folio and folio_buffer:
        text_block = " ".join(folio_buffer)
        gate_p, total_v, root = evaluate_gate_voltage(text_block, key_offset=key_offset)
        results.append((current_folio, gate_p, total_v, root))

    # 4. OUTPUT RESULTS MATRIX
    print("\n[3/3] SCAN COMPLETE. GLOBAL VOLTAGE SATURATION PROFILE:")
    print("=" * 64)
    print(f"{'FOLIO':<8} | {'GATE P (Vdd)':<14} | {'ROOT':<4} | {'STATE':<8}")
    print("-" * 64)

    on_count = 0
    for folio, gate_p, _, root in results:
        state = "ON [1]" if gate_p >= 1.4500 else "OFF [0]"
        if state == "ON [1]":
            on_count += 1
        print(f"{folio:<8} | {gate_p:.4f} Vdd     | {root:<4} | {state}")

    print("=" * 64)
    print(f"Total Folios Analyzed : {len(results)}")
    print(f"Conduction Spikes     : {on_count} folios tripped State ON [1]")


if __name__ == "__main__":
    run_full_corpus_scan(DATA_FILE, key_offset=13)
