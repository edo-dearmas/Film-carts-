"""The reference configs build and land near their known numbers."""
from pathlib import Path

import yaml

from cartlab.checks import run_all
from cartlab.generator import build

ROOT = Path(__file__).resolve().parent.parent


def load(name):
    return yaml.safe_load(open(ROOT / "configs" / name, encoding="utf-8"))


def test_edo_issue01_tare_and_tip():
    cfg = load("edo_issue01.yaml")
    cart = build(cfg)
    assert abs(cart.tare - 86.2) / 86.2 < 0.05          # design record 86.2 kg
    rows = run_all(cart, cfg)
    lat = next(r for r in rows if r[1] == "lateral tip, laden")
    assert 13.5 < float(lat[2].split()[0]) < 15.0        # design record: about 14 deg laden


def test_edo_issue01_envelope():
    cart = build(load("edo_issue01.yaml"))
    assert cart.dims["height_overall"] == 1733
    assert cart.dims["length_loaded"] == 1445            # flags pushed back, catalogue pins


def test_all_configs_build():
    for p in (ROOT / "configs").glob("*.yaml"):
        cfg = yaml.safe_load(open(p, encoding="utf-8"))
        cart = build(cfg)
        assert cart.tare > 0 and run_all(cart, cfg)
