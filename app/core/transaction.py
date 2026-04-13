class Transaction:
    def __init__(self, sender: str, receiver: str, amount: float):
        self.sender = sender
        self.receiver = receiver
        self.amount = amount

    def to_dict(self) -> dict:
        return {
            "sender": self.sender,
            "receiver": self.receiver,
            "amount": self.amount
        }

    @staticmethod
    def from_dict(data: dict) -> "Transaction":
        return Transaction(
            sender=data["sender"],
            receiver=data["receiver"],
            amount=data["amount"]
        )