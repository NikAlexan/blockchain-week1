import hashlib
import json
import time


class Block:
    def __init__(self, index, timestamp, data, previous_hash, nonce=0):
        self.index = index
        self.timestamp = timestamp
        self.data = data
        self.previous_hash = previous_hash
        self.nonce = nonce
        self.hash = self.calculate_hash()

    def calculate_hash(self):
        payload = json.dumps(
            {
                "index": self.index,
                "timestamp": self.timestamp,
                "data": self.data,
                "previous_hash": self.previous_hash,
                "nonce": self.nonce,
            },
            sort_keys=True,
        )
        return hashlib.sha256(payload.encode()).hexdigest()

    def mine(self, difficulty):
        # nonce is the only field we're free to vary to hit the target prefix
        target = "0" * difficulty
        while not self.hash.startswith(target):
            self.nonce += 1
            self.hash = self.calculate_hash()


class Blockchain:
    def __init__(self, difficulty=2):
        self.difficulty = difficulty
        self.chain = [self._create_genesis_block()]

    def _create_genesis_block(self):
        genesis = Block(0, time.time(), {"info": "genesis"}, "0")
        genesis.mine(self.difficulty)
        return genesis

    def add_block(self, data):
        previous = self.chain[-1]
        block = Block(len(self.chain), time.time(), data, previous.hash)
        block.mine(self.difficulty)
        self.chain.append(block)
        return block

    def is_valid(self):
        for i in range(len(self.chain)):
            block = self.chain[i]
            # tampered data invalidates the stored hash; a broken link invalidates the chain
            if block.hash != block.calculate_hash():
                return False
            if i > 0 and block.previous_hash != self.chain[i - 1].hash:
                return False
        return True
