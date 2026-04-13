from time import time

from app.core.block import Block
from app.core.transaction import Transaction


class Blockchain:
    def __init__(self, difficulty: int = 3, mining_reward: float = 10):
        self.difficulty = difficulty
        self.mining_reward = mining_reward
        self.pending_transactions: list[Transaction] = []
        self.chain: list[Block] = [self.create_genesis_block()]

    def create_genesis_block(self) -> Block:
        return Block(
            index=0,
            timestamp=time(),
            transactions=[],
            previous_hash="0"
        )

    def get_latest_block(self) -> Block:
        return self.chain[-1]

    def create_transaction(self, transaction: Transaction) -> None:
        self.validate_transaction(transaction)
        self.pending_transactions.append(transaction)

    def validate_transaction(self, transaction: Transaction) -> None:
        if not transaction.sender or not transaction.sender.strip():
            raise ValueError("Sender is required")

        if not transaction.receiver or not transaction.receiver.strip():
            raise ValueError("Receiver is required")

        if transaction.amount <= 0:
            raise ValueError("Transaction amount must be greater than 0")

        if transaction.sender == transaction.receiver:
            raise ValueError("Sender and receiver cannot be the same")

        # SYSTEM can create reward/funding transactions
        if transaction.sender == "SYSTEM":
            return

        sender_available_balance = self.get_available_balance(transaction.sender)

        if sender_available_balance < transaction.amount:
            raise ValueError(
                f"Insufficient available balance. {transaction.sender} has "
                f"{sender_available_balance}, but tried to send {transaction.amount}"
            )

    def mine_pending_transactions(self, miner_address: str) -> Block | None:
        if not self.pending_transactions:
            print("No pending transactions to mine.")
            return None

        block = Block(
            index=len(self.chain),
            timestamp=time(),
            transactions=self.pending_transactions.copy(),
            previous_hash=self.get_latest_block().hash
        )

        block.mine_block(self.difficulty)
        self.chain.append(block)

        # Reward goes into the next block
        self.pending_transactions = [
            Transaction("SYSTEM", miner_address, self.mining_reward)
        ]

        return block

    def get_balance(self, wallet_address: str) -> float:
        """
        Confirmed balance from mined blocks only.
        """
        balance = 0

        for block in self.chain:
            for tx in block.transactions:
                if tx.sender == wallet_address:
                    balance -= tx.amount
                if tx.receiver == wallet_address:
                    balance += tx.amount

        return balance

    def get_available_balance(self, wallet_address: str) -> float:
        """
        Spendable balance = confirmed balance - pending outgoing transactions.
        """
        balance = self.get_balance(wallet_address)

        for tx in self.pending_transactions:
            if tx.sender == wallet_address:
                balance -= tx.amount

        return balance

    def get_pending_incoming(self, wallet_address: str) -> float:
        """
        Optional helper: shows pending incoming transactions not mined yet.
        """
        incoming = 0

        for tx in self.pending_transactions:
            if tx.receiver == wallet_address:
                incoming += tx.amount

        return incoming

    def is_chain_valid(self) -> bool:
        for i in range(1, len(self.chain)):
            current_block = self.chain[i]
            previous_block = self.chain[i - 1]

            if current_block.hash != current_block.calculate_hash():
                return False

            if current_block.previous_hash != previous_block.hash:
                return False

        return True

    def to_dict(self) -> dict:
        return {
            "difficulty": self.difficulty,
            "mining_reward": self.mining_reward,
            "pending_transactions": [tx.to_dict() for tx in self.pending_transactions],
            "chain": [block.to_dict() for block in self.chain]
        }

    @staticmethod
    def from_dict(data: dict) -> "Blockchain":
        blockchain = Blockchain(
            difficulty=data.get("difficulty", 3),
            mining_reward=data.get("mining_reward", 10)
        )

        blockchain.pending_transactions = [
            Transaction.from_dict(tx) for tx in data.get("pending_transactions", [])
        ]

        chain_data = data.get("chain", [])

        if not chain_data:
            blockchain.chain = [blockchain.create_genesis_block()]
            return blockchain

        blockchain.chain = []
        for block_data in chain_data:
            transactions = [
                Transaction.from_dict(tx) for tx in block_data.get("transactions", [])
            ]

            block = Block(
                index=block_data["index"],
                timestamp=block_data["timestamp"],
                transactions=transactions,
                previous_hash=block_data["previous_hash"]
            )
            block.nonce = block_data["nonce"]
            block.hash = block_data["hash"]
            blockchain.chain.append(block)

        return blockchain