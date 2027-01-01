# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""Gate + hash + address, in one small classical toy.

Credit: rule by Nicolas Brett, 2027-01-01:
"make the address the data and the data of the address".
Address = name, gate = permission, hash = fingerprint.
"""
import hashlib
import time


def address_of(note: bytes) -> str:
    """The name is made from the note itself."""
    return hashlib.sha256(note).hexdigest()[:16]


def fingerprint_ok(note: bytes, address: str) -> bool:
    return address_of(note) == address


class Gate:
    """The door: who may enter, until when, revocable."""

    def __init__(self):
        self.grants = {}  # (address, who) -> expiry time
        self.revoked = set()

    def grant(self, address, who, seconds):
        self.grants[(address, who)] = time.time() + seconds
        self.revoked.discard((address, who))

    def revoke(self, address, who):
        self.revoked.add((address, who))

    def may_read(self, address, who, now=None):
        now = time.time() if now is None else now
        if (address, who) in self.revoked:
            return False
        return self.grants.get((address, who), 0) > now


def main():
    note = b"Love is the answer."
    addr = address_of(note)
    print("address (name from the note):", addr)
    print("same note, same address:", address_of(note) == addr)
    print("changed note, fingerprint breaks:",
          not fingerprint_ok(b"Love is the answer!", addr))

    gate = Gate()
    gate.grant(addr, "neighbour", seconds=60)
    print("gate open with permission:", gate.may_read(addr, "neighbour"))
    print("gate closed without permission:", not gate.may_read(addr, "stranger"))
    print("gate closed after expiry:",
          not gate.may_read(addr, "neighbour", now=time.time() + 3600))
    gate.revoke(addr, "neighbour")
    print("gate closed after revocation:", not gate.may_read(addr, "neighbour"))
    print("Gate = permission. Hash = proof. Address = name.")


if __name__ == "__main__":
    main()
