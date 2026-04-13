import hashlib
import json


class Block:
    def __init__(self, index: int, timestamp: float, transactions: list, previous_hash: str = ""):
        self.index = index
        self.timestamp = timestamp
        self.transactions = transactions
        self.previous_hash = previous_hash
        self.nonce = 0
        self.hash = self.calculate_hash()

    def calculate_hash(self) -> str:
        block_data = {
            "index": self.index,
            "timestamp": self.timestamp,
            "transactions": self.transactions_to_dict(),
            "previous_hash": self.previous_hash,
            "nonce": self.nonce
        }

        block_string = json.dumps(block_data, sort_keys=True).encode()
        return hashlib.sha256(block_string).hexdigest()

    def transactions_to_dict(self) -> list:
        result = []
        for tx in self.transactions:
            if hasattr(tx, "to_dict"):
                result.append(tx.to_dict())
            else:
                result.append(tx)
        return result

    def mine_block(self, difficulty: int) -> None:
        target = "0" * difficulty

        while self.hash[:difficulty] != target:
            self.nonce += 1
            self.hash = self.calculate_hash()

        print(f"Block mined: {self.hash}")

    def to_dict(self) -> dict:
        return {
            "index": self.index,
            "timestamp": self.timestamp,
            "transactions": self.transactions_to_dict(),
            "previous_hash": self.previous_hash,
            "nonce": self.nonce,
            "hash": self.hash
        }