# Sionna Learning Examples

Personal hands-on examples for learning [NVIDIA Sionna](https://github.com/NVlabs/sionna) PHY / SYS / RT.

This repository is not a fork of Sionna. It is a small companion repository that contains runnable learning examples built on top of Sionna.

## Repository Structure

```text
sionna-learning/
├── examples/
│   └── qpsk_awgn_payload.py
├── requirements.txt
└── README.md
```

## How This Repository Is Used

My local workspace usually looks like this:

```text
~/sionna-workspace/
├── .venv/                # shared Python virtual environment
├── sionna/               # upstream NVlabs/sionna checkout
└── sionna-learning/      # this learning repository
```

I may prototype examples inside the upstream Sionna checkout, for example under `sionna/examples/`, while learning or debugging. Once an example is cleaned up and beginner-friendly, I move it into this repository under `examples/` and commit it here.

Users of this repository do not need to copy files into the Sionna source tree. The examples only require that `sionna` is importable from the active Python environment.

## Installing Sionna

Please install Sionna by following the official project resources:

- [NVlabs/sionna on GitHub](https://github.com/NVlabs/sionna)
- [Sionna documentation](https://nvlabs.github.io/sionna/)

For detailed installation steps, see my [Sionna Setup Guide: WSL2, Ubuntu 24.04, and CUDA 13.0](https://kim-junseok.github.io/posts/sionna-setup-guide/).

For an RTX 50-series GPU with CUDA 13.0, I used the PyTorch `cu130` index before installing Sionna:

```bash
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu130 --default-timeout=1000
pip install -r requirements.txt
```

## Running the Examples

If you are using the shared workspace virtual environment:

```bash
cd ~/sionna-workspace/sionna-learning
../.venv/bin/python examples/qpsk_awgn_payload.py
```

If your virtual environment is already activated:

```bash
python examples/qpsk_awgn_payload.py
```

Expected output:

```text
Backend: Sionna PHY
TX message: 'Hi'
RX message: 'Hi'
BER: 0 (0/16 bit errors)
```

## References

- [NVIDIA Sionna GitHub Repository](https://github.com/NVlabs/sionna)
- [NVIDIA Sionna Documentation](https://nvlabs.github.io/sionna/)

## Original Sionna License and Citation

Sionna is Apache-2.0 licensed, as found in the original Sionna `LICENSE` file.

If you use Sionna, please cite it as:

```bibtex
@software{sionna,
 title = {Sionna},
 author = {Hoydis, Jakob and Cammerer, Sebastian and {Ait Aoudia}, Fayçal and Nimier-David, Merlin and Maggi, Lorenzo and Marcus, Guillermo and Vem, Avinash and Keller, Alexander},
 note = {https://nvlabs.github.io/sionna/},
 year = {2022},
 version = {2.0.1}
}
```
