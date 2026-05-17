from web3 import Web3
from solcx import compile_source, install_solc

install_solc('0.8.0')

with open('blockchain/Storage.sol', 'r') as file:
    contract_source_code = file.read()

compiled_sol = compile_source(
    contract_source_code,
    solc_version='0.8.0'
)

contract_id, contract_interface = compiled_sol.popitem()

bytecode = contract_interface['bin']
abi = contract_interface['abi']

ganache_url = "http://127.0.0.1:7545"

web3 = Web3(Web3.HTTPProvider(ganache_url))

account = web3.eth.accounts[0]

Storage = web3.eth.contract(
    abi=abi,
    bytecode=bytecode
)

tx_hash = Storage.constructor().transact({
    'from': account
})

tx_receipt = web3.eth.wait_for_transaction_receipt(tx_hash)

print("Contract Deployed Successfully")

print("Contract Address:", tx_receipt.contractAddress)