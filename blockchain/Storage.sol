pragma solidity ^0.8.0;

contract Storage {

    string public fileHash;

    function storeHash(string memory _hash) public {

        fileHash = _hash;
    }

    function getHash() public view returns (string memory) {

        return fileHash;
    }
}