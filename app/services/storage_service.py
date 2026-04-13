import json
import os

from app.core.blockchain import Blockchain


class StorageService:
    @staticmethod
    def save_blockchain(blockchain: Blockchain, file_path: str) -> None:
        os.makedirs(os.path.dirname(file_path), exist_ok=True)

        with open(file_path, "w", encoding="utf-8") as file:
            json.dump(blockchain.to_dict(), file, indent=4)

        print(f"Blockchain saved to {file_path}")

    @staticmethod
    def load_blockchain(file_path: str) -> Blockchain:
        if not os.path.exists(file_path):
            return Blockchain()

        with open(file_path, "r", encoding="utf-8") as file:
            data = json.load(file)

        print(f"Blockchain loaded from {file_path}")
        return Blockchain.from_dict(data)