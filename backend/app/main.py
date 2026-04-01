from app.core.transaction import Transaction
from app.services.storage_service import StorageService

DATA_FILE = "app/data/blockchain.json"


def print_chain(blockchain) -> None:
    print("\n===== BLOCKCHAIN =====")
    for block in blockchain.chain:
        print(f"\nBlock #{block.index}")
        print(f"Timestamp     : {block.timestamp}")
        print(f"Previous Hash : {block.previous_hash}")
        print(f"Hash          : {block.hash}")
        print(f"Nonce         : {block.nonce}")
        print("Transactions  :")
        for tx in block.transactions:
            print(f"  {tx.sender} -> {tx.receiver} : {tx.amount}")


def print_balances(blockchain) -> None:
    print("\n===== BALANCES =====")
    wallets = ["AliceWallet", "BobWallet", "CharlieWallet", "MinerWallet"]

    for wallet in wallets:
        print(f"{wallet}: {blockchain.get_balance(wallet)}")


def main():
    blockchain = StorageService.load_blockchain(DATA_FILE)

    print("Creating transactions...")
    blockchain.create_transaction(Transaction("AliceWallet", "BobWallet", 50))
    blockchain.create_transaction(Transaction("BobWallet", "CharlieWallet", 20))

    print("\nMining pending transactions...")
    blockchain.mine_pending_transactions("MinerWallet")

    print("\nMining again to receive reward...")
    blockchain.mine_pending_transactions("MinerWallet")

    print_chain(blockchain)
    print_balances(blockchain)

    print("\nIs blockchain valid?", blockchain.is_chain_valid())

    StorageService.save_blockchain(blockchain, DATA_FILE)


if __name__ == "__main__":
    main()