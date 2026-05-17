from web3 import Web3

ganache_url = "http://127.0.0.1:7545"

web3 = Web3(Web3.HTTPProvider(ganache_url))

contract_address = "PASTE_YOUR_CONTRACT_ADDRESS"

abi = [
    {
        "inputs": [
            {
                "internalType": "string",
                "name": "_hash",
                "type": "string"
            }
        ],
        "name": "storeHash",
        "outputs": [],
        "stateMutability": "nonpayable",
        "type": "function"
    },
    {
        "inputs": [],
        "name": "getHash",
        "outputs": [
            {
                "internalType": "string",
                "name": "",
                "type": "string"
            }
        ],
        "stateMutability": "view",
        "type": "function"
    }
]

contract = web3.eth.contract(
    address=contract_address,
    abi=abi
)

account = web3.eth.accounts[0]

def store_file_hash(file_hash):

    tx_hash = contract.functions.storeHash(file_hash).transact({
        'from': account
    })

    web3.eth.wait_for_transaction_receipt(tx_hash)

    return "Hash Stored in Blockchain"