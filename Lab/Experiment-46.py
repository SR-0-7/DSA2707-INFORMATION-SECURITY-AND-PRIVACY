# Experiment 46: Verify Blockchain Chain Integrity

import hashlib

DIFFICULTY = 2

class Block:
    def __init__(self, index, data, prev_hash):
        self.index, self.data, self.prev_hash, self.nonce = index, data, prev_hash, 0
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

def is_valid(chain):
    for i, b in enumerate(chain):
        if b.hash != b.compute_hash():
            return False, f"block {i}: stored hash does not match contents"
        if not b.hash.startswith("0" * DIFFICULTY):
            return False, f"block {i}: proof of work missing"
        if i > 0 and b.prev_hash != chain[i - 1].hash:
            return False, f"block {i}: previous-hash link is broken"
    return True, "chain is valid"

chain = [Block(0, "Genesis", "0" * 64)]
for tx in ["Asha pays Ravi 50", "Ravi pays Meena 20", "Meena pays Kumar 5"]:
    chain.append(Block(len(chain), tx, chain[-1].hash))
print("Original chain          :", is_valid(chain))

chain[1].data = "Asha pays Ravi 5000"
print("After editing block 1   :", is_valid(chain))

chain[1].nonce = 0
chain[1].hash = chain[1].mine()                 # attacker re-mines only block 1
print("After re-mining block 1 :", is_valid(chain))