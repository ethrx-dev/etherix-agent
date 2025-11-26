from web3 import Web3

# Example connecting to local Ganache/Hardhat node
w3 = Web3(Web3.HTTPProvider("http://127.0.0.1:8545"))

assert w3.is_connected(), "Web3 connection failed"

# Simplest contract deploy template
with open('BasicContract.sol', 'r') as file:
    contract_source_code = file.read()

# Install py-solc-x to compile Solidity contracts on-device
# Use the agent to automate contract writes/interactions!