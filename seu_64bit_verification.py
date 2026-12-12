"""
===============================================================================
METODO INRI — DEMO ESEGUIBILE: RILEVAMENTO BIT-FLIP (SEU) NEI REGISTRI A 64 BIT
Autore: Geometra Bruno Montanari | ORCID: 0009-0003-0537-1003
Inquadramento: Modello Matematico Discreto Deterministico in Ring Z/9Z
===============================================================================
"""

import struct
import random


class INRIRegister64:
    """
    Emulatore Hardware di Registro a 64 Bit con Protezione Modulare INRI.
    Lavora direttamente sugli 8 ottetti (byte) del silicio senza conversione in testo.
    """

    # Pesi posizionali non-standard derivati da Pi Greco (W_pi)
    # Colonna 8 -> Colonna 1: [18, 6, 18, 15, 3, 12, 3, 9]
    PI_WEIGHTS = [18, 6, 18, 15, 3, 12, 3, 9]

    # Pesi binario-decimali tradizionali (128..1) per il calcolo intra-byte
    BYTE_BIT_WEIGHTS = [128, 64, 32, 16, 8, 4, 2, 1]

    def __init__(self, value_uint64: int):
        """Inizializza il registro a 64 bit a partire da un intero uint64."""
        self.raw_value = value_uint64 & 0xFFFFFFFFFFFFFFFF
        self.bytes_array = list(struct.pack('>Q', self.raw_value))  # 8 ottetti (big-endian)

    @staticmethod
    def digital_root_z9z(val: int) -> int:
        """Calcola la riduzione teosofica stazionaria nell'anello Z/9Z (1..9)."""
        if val == 0:
            return 9
        remainder = val % 9
        return 9 if remainder == 0 else remainder

    def compute_inri_checksum_pi(self) -> int:
        """
        Calcola il checksum modulare INRI applicando i pesi posizionali W_pi
        sugli 8 ottetti del registro.
        """
        weighted_sum = sum(b * w for b, w in zip(self.bytes_array, self.PI_WEIGHTS))
        return self.digital_root_z9z(weighted_sum)

    def compute_byte_saturation_invariant(self) -> int:
        """
        Calcola l'invariante di saturazione degli 8 ottetti in Z/9Z.
        Ogni byte ha valore max 255 -> 2+5+5 = 12 -> 3.
        L'invariante di registro completo vale 8 * 3 = 24 -> 6 (mod 9).
        """
        bytes_reduced = [self.digital_root_z9z(b) for b in self.bytes_array]
        total_reduced_sum = sum(bytes_reduced)
        return self.digital_root_z9z(total_reduced_sum)

    def inject_single_event_upset(self, byte_idx: int, bit_idx: int):
        """
        Simula l'impatto di una radiazione cosmica (SEU): inverte un singolo bit (bit-flip).
        byte_idx: indice dell'ottetto (0..7)
        bit_idx: posizione del bit da invertire nell'ottetto (0..7)
        """
        mask = 1 << bit_idx
        original_byte = self.bytes_array[byte_idx]
        corrupted_byte = original_byte ^ mask
        self.bytes_array[byte_idx] = corrupted_byte

        # Ricalcola il valore grezzo uint64 aggiornato
        self.raw_value = struct.unpack('>Q', bytes(self.bytes_array))[0]


def run_seu_fault_injection_benchmark():
    print("=" * 80)
    print("METODO INRI — BENCHMARK HARDWARE: RILEVAMENTO SEU A LATENZA ZERO (64-BIT)")
    print("=" * 80)

    # Stato Iniziale del Registro (es. Valore Esadecimale Arbitrario a 64 Bit)
    initial_val = 0x1F2A3B4C5D6E7F80
    reg = INRIRegister64(initial_val)

    # 1. Calcolo Invarianti e Checksum Iniziali
    sig_pi_init = reg.compute_inri_checksum_pi()
    sig_sat_init = reg.compute_byte_saturation_invariant()

    print("\n[STATO NOMINALE SENZA ERRORI]")
    print(f" • Registro 64-Bit (Hex) : 0x{reg.raw_value:016X}")
    print(f" • Ottetti (8 Byte)       : {reg.bytes_array}")
    print(f" • Sigillo INRI (W_pi)    : {sig_pi_init} (mod 9)")
    print(f" • Invariante Saturazione  : {sig_sat_init} (mod 9)")

    # 2. Iniezione Guasto: Single Event Upset (Bit-Flip su Ottetto 3, Bit 4)
    target_byte = 3
    target_bit = 4
    print(f"\n[INIEZIONE GUASTO SEU] -> Inversione Bit-Flip su Ottetto {target_byte}, Bit {target_bit}...")
    reg.inject_single_event_upset(byte_idx=target_byte, bit_idx=target_bit)

    # 3. Verifica Post-Corruzione
    sig_pi_fault = reg.compute_inri_checksum_pi()
    sig_sat_fault = reg.compute_byte_saturation_invariant()

    print("\n[STATO CORROTTO DA RADIAZIONE]")
    print(f" • Registro 64-Bit (Hex) : 0x{reg.raw_value:016X}")
    print(f" • Ottetti (8 Byte)       : {reg.bytes_array}")
    print(f" • Sigillo Post-SEU       : {sig_pi_fault} (mod 9)")
    print(f" • Invariante Post-SEU    : {sig_sat_fault} (mod 9)")

    # 4. Verifica della Rottura dell'Invariante
    is_detected_pi = (sig_pi_init != sig_pi_fault) or (sig_sat_init != sig_sat_fault)

    print("\n[ESITO RILEVAMENTO HARDWARE]")
    if is_detected_pi:
        print(" ✅ GUASTO SINGLE EVENT UPSET INTERCETTATO ISTANTANEAMENTE (LATENZA ZERO O(1))")
        print(f"   La variazione di stato da {sig_sat_init} a {sig_sat_fault} ha rotto la congruenza modulare.")
    else:
        print(" ❌ Guasto non rilevato.")

    print("\n" + "=" * 80)


if __name__ == "__main__":
    run_seu_fault_injection_benchmark()
