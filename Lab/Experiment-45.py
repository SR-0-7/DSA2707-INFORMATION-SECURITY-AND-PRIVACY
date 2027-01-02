# Experiment 45: Build a Simple Blockchain Ledger

import hashlib

DIFFICULTY = 3

class Block:
    def __init__(self, index, data, prev_hash):
        self.index, self.data, self.prev_hash = index, data, prev_hash
        self.nonce = 0
        self.hash = self.mine()

    def compute_hash(self):
        text = f"{self.index}|{self.data}|{self.prev_hash}|{self.nonce}"
        return hashlib.sha256(text.encode()).hexdigest()

    def mine(self):
        h = self.compute_hash()
        while not h.startswith("0" * DIFFICULTY):
            self.nonce += 1
            h = self.compute_hash()
        return h

chain = [Block(0, "Genesis block", "0" * 64)]
for tx in ["Asha pays Ravi 50", "Ravi pays Meena 20", "Meena pays Kumar 5"]:
    chain.append(Block(len(chain), tx, chain[-1].hash))

for b in chain:
    print(f"Block {b.index}: data = {b.data!r}")
    print(f"   nonce     = {b.nonce}")
    print(f"   prev hash = {b.prev_hash[:20]}...")
    print(f"   hash      = {b.hash[:20]}...")