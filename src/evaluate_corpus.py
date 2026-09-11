# ==============================================================================
# FEPS VOYNICH MANUSCRIPT BATCH VOLTAGE ENGINE
# ==============================================================================
# Automated pipeline using Shift +13 Phase Lock and Base-9 Digital Root logic.
# Processes standard Takahashi EVA transcriptions to calculate Saturation Voltage (Vdd).
# ==============================================================================

import urllib.request

DATASET_URL = "https://raw.githubusercontent.com/richardfirth/voynich-eva/master/voynich_takahashi_eva.txt"
DATA_FILE = "voynich_takahashi_eva.txt"

def fetch_dataset():
    """Downloads the standard Takahashi EVA transcription file if missing."""
    print("[1/3] Fetching Takahashi EVA dataset...")
    try:
        urllib.request.urlretrieve(DATASET_URL, DATA_FILE)
        print("      Dataset acquired successfully.\n")
    except Exception as e:
        print(f"      Download failed ({e}). Using fallback buffer for execution check...")
        with open(DATA_FILE, "w", encoding="utf-8") as f:
            f.write("<f1v>\n combination fachys ykal ar ataiin shory xkey fcholdy\n")

def evaluate_gate_voltage(text_block, key_offset=13):
    """
    Evaluates text through Gate D -> H -> P pipeline using Shift +13 vector logic.
    """
    cleaned = [c for c in text_block.lower() if c.isalpha()]
    if not cleaned:
        return 0.0

    # Apply Shift +13 transformation
    shifted_ascii = [(ord(c) - 97 + key_offset) % 26 + 97 for c in cleaned[:16]]
    ascii_sum = sum(shifted_ascii)
    
    # Base-9 Digital Root Calculation
    digital_root = ascii_sum % 9
    if digital_root == 0 and ascii_sum > 0:
        digital_root = 9

    # Multi-gate boundary voltage evaluation
    gate_d = 0.4444 if len(cleaned) >= 4 else (len(cleaned) / 4) * 0.4444
    gate_h = 0.8888 if len(cleaned) >= 8 else (len(cleaned) / 8) * 0.8888
    
    if len(cleaned) >= 16:
        harmonic_boost = 1.14075 if digital_root in [6, 9] else 1.0
        gate_p = (1.3333 * harmonic_boost)
    else:
        gate_p = (len(cleaned) / 16) * 1.3333

    return (gate_d * 0.2) + (gate_h * 0.3) + (gate_p * 0.5)

def run_full_corpus_scan(eva_file_path):
    """Parses folios and outputs the global voltage saturation profile."""
    print("[2/3] Executing corpus batch scan...")
    
    with open(eva_file_path, 'r', encoding='utf-8', errors='ignore') as f:
        lines = f.readlines()
       
    results = []
    current_folio = "f1r"
    folio_buffer = []

    for line in lines:
        if line.startswith("<f"):
            if folio_buffer:
                text_block = " ".join(folio_buffer)
                v_score = evaluate_gate_voltage(text_block, key_offset=13)
                results.append((current_folio, v_score))
                folio_buffer = []
            current_folio = line.split(">")[0].replace("<", "")
        else:
            clean_line = "".join([c for c in line if c.isalpha() or c == ' '])
            if clean_line.strip():
                folio_buffer.append(clean_line)

    if folio_buffer:
        text_block = " ".join(folio_buffer)
        v_score = evaluate_gate_voltage(text_block, key_offset=13)
        results.append((current_folio, v_score))

    print("\n[3/3] GLOBAL SATURATION PROFILE OUTPUT:")
    print("=" * 48)
    print(f"{'FOLIO':<8} | {'SATURATION VOLTAGE (Vdd)':<24} | {'STATE':<6}")
    print("-" * 48)
    
    on_count = 0
    for folio, v_score in results:
        state = "ON [1]" if v_score >= 1.4500 else "OFF [0]"
        if state == "ON [1]":
            on_count += 1
        print(f"{folio:<8} | {v_score:.4f} Vdd                 | {state}")

    print("=" * 48)
    print(f"Total Folios Analyzed : {len(results)}")
    print(f"Conduction Spikes     : {on_count} folios tripped State ON [1]")

if __name__ == "__main__":
    fetch_dataset()
    run_full_corpus_scan(DATA_FILE)
  
