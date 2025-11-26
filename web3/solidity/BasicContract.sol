// SPDX-License-Identifier: MIT
pragma solidity ^0.8.0;

contract BasicStorage {
    uint256 private data;

    function store(uint256 _data) public {
        data = _data;
    }

    function retrieve() public view returns (uint256) {
        return data;
    }
}