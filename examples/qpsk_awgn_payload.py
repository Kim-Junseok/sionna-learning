#!/usr/bin/env python3
"""Tiny QPSK-over-AWGN payload example for learning Sionna PHY."""

import os
import sys


MESSAGE = "Hi"
NO = 0.01  # AWGN variance per complex symbol. Smaller means cleaner channel.


def text_to_bits(text):
    return [(byte >> i) & 1 for byte in text.encode("utf-8") for i in range(7, -1, -1)]


def bits_to_text(bits):
    payload = bytes(
        sum(bits[8 * k + i] << (7 - i) for i in range(8)) for k in range(len(bits) // 8)
    )
    return payload.decode("utf-8", errors="replace")


def run_with_sionna(bits):
    os.environ.setdefault("MPLCONFIGDIR", "/tmp/matplotlib")

    import torch
    from sionna.phy.channel import AWGN
    from sionna.phy.mapping import Demapper, Mapper
    from sionna.phy.utils import hard_decisions

    torch.manual_seed(1)
    b = torch.tensor([bits], dtype=torch.float32)
    mapper = Mapper("qam", 2)
    awgn = AWGN()
    demapper = Demapper("app", "qam", 2)

    x = mapper(b)
    y = awgn(x, NO)
    llr = demapper(y, torch.tensor(NO, dtype=torch.float32))
    rx_bits = hard_decisions(llr).to(torch.int32).flatten().tolist()

    return rx_bits, {
        "bits": tuple(b.shape),
        "symbols": tuple(x.shape),
        "rx_symbols": tuple(y.shape),
        "llrs": tuple(llr.shape),
    }


def main():
    bits = text_to_bits(MESSAGE)

    try:
        rx_bits, shapes = run_with_sionna(bits)
    except ImportError as err:
        print("ERROR: Could not import Sionna PHY or one of its dependencies.")
        print(f"Missing module: {err.name}")
        print("Install the project dependencies and run again.")
        sys.exit(1)

    rx_message = bits_to_text(rx_bits)
    errors = sum(a != b for a, b in zip(bits, rx_bits))
    ber = errors / len(bits)

    print("Backend: Sionna PHY")
    print(f"TX message: {MESSAGE!r}")
    print(f"RX message: {rx_message!r}")
    print(f"BER: {ber:.3g} ({errors}/{len(bits)} bit errors)")
    print("Tensor shapes:")
    for name, shape in shapes.items():
        print(f"  {name}: {shape}")


if __name__ == "__main__":
    main()
