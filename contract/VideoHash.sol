// SPDX-License-Identifier: MIT
pragma solidity ^0.8.0;

contract VideoHash {

    struct FileData {
        string fileHash;
        string fileName;
        uint256 timestamp;
    }

    FileData[] public files;

    // 🔥 Add new file hash
    function addFile(string memory _hash, string memory _name) public {
        files.push(FileData(_hash, _name, block.timestamp));
    }

    // 🔍 Verify file hash
    function verifyFile(string memory _hash) public view returns (bool) {
        for (uint i = 0; i < files.length; i++) {
            if (keccak256(bytes(files[i].fileHash)) == keccak256(bytes(_hash))) {
                return true;
            }
        }
        return false;
    }

    // 📄 Get total files stored
    function getFileCount() public view returns (uint) {
        return files.length;
    }
}