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
    wallets = ["StarterWallet", "AliceWallet", "BobWallet", "MinerWallet"]

    for wallet in wallets:
        confirmed = blockchain.get_balance(wallet)
        available = blockchain.get_available_balance(wallet)
        pending_incoming = blockchain.get_pending_incoming(wallet)

        print(f"{wallet}:")
        print(f"  Confirmed Balance : {confirmed}")
        print(f"  Available Balance : {available}")
        print(f"  Pending Incoming  : {pending_incoming}")


def main():
    blockchain = StorageService.load_blockchain(DATA_FILE)

    # Comment this out after first successful run if you want
    print("Funding StarterWallet...")
    blockchain.create_transaction(Transaction("SYSTEM", "StarterWallet", 100))
    blockchain.mine_pending_transactions("MinerWallet")

    print("Mining again to confirm miner reward...")
    blockchain.mine_pending_transactions("MinerWallet")

    print("\nCreating pending transactions from StarterWallet...")
    blockchain.create_transaction(Transaction("StarterWallet", "AliceWallet", 30))
    blockchain.create_transaction(Transaction("StarterWallet", "BobWallet", 40))

    print_balances(blockchain)

    print("\nTrying overspending transaction...")
    try:
        blockchain.create_transaction(Transaction("StarterWallet", "AliceWallet", 50))
    except ValueError as error:
        print("Validation Error:", error)

    print("\nMining current pending transactions...")
    blockchain.mine_pending_transactions("MinerWallet")

    print_chain(blockchain)
    print_balances(blockchain)

    print("\nIs blockchain valid?", blockchain.is_chain_valid())

    StorageService.save_blockchain(blockchain, DATA_FILE)


if __name__ == "__main__":
    main()