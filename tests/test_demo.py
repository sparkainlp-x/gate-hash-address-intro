# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
import os
import sys
import time

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from demo import Gate, address_of, fingerprint_ok


def test_same_note_same_address():
    assert address_of(b"a") == address_of(b"a")
    assert address_of(b"a") != address_of(b"b")


def test_fingerprint_catches_change():
    addr = address_of(b"hello")
    assert fingerprint_ok(b"hello", addr)
    assert not fingerprint_ok(b"hell0", addr)


def test_gate_expiry_and_revocation():
    gate = Gate()
    gate.grant("addr", "who", seconds=60)
    assert gate.may_read("addr", "who")
    assert not gate.may_read("addr", "who", now=time.time() + 3600)
    gate.revoke("addr", "who")
    assert not gate.may_read("addr", "who")
    assert not gate.may_read("addr", "stranger")


if __name__ == "__main__":
    test_same_note_same_address()
    test_fingerprint_catches_change()
    test_gate_expiry_and_revocation()
    print("3/3 tests pass")
