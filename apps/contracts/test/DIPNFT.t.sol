// SPDX-License-Identifier: MIT
pragma solidity ^0.8.25;

import "forge-std/Test.sol";
import "../src/DIPNFT.sol";

contract DIPNFTTest is Test {
    DIPNFT public dipnft;
    address public creator = address(1);
    address public collaborator = address(2);

    function setUp() public {
        dipnft = new DIPNFT();
    }

    function testMintIPNFT() public {
        address[] memory collabs = new address[](2);
        collabs[0] = creator;
        collabs[1] = collaborator;

        uint16[] memory splits = new uint16[](2);
        splits[0] = 7000; // 70%
        splits[1] = 3000; // 30%

        vm.prank(creator);
        uint256 tokenId = dipnft.mintIPNFT(
            creator,
            "ipfs://metadata",
            "QmTestContentHash",
            "phash123",
            collabs,
            splits,
            "image",
            "Midjourney v6",
            "cyberpunk city at sunset"
        );

        assertEq(tokenId, 1);
        assertEq(dipnft.ownerOf(tokenId), creator);
        assertEq(dipnft.totalSupply(), 1);

        // Check metadata
        DIPNFT.IPMetadata memory metadata = dipnft.getIPMetadata(tokenId);
        assertEq(metadata.contentHash, "QmTestContentHash");
        assertEq(metadata.perceptualHash, "phash123");
        assertEq(metadata.assetType, "image");
        assertEq(metadata.aiModel, "Midjourney v6");
        assertEq(metadata.prompt, "cyberpunk city at sunset");
        assertEq(metadata.collaborators.length, 2);
        assertEq(metadata.royaltySplits.length, 2);
        assertEq(metadata.royaltySplits[0], 7000);
        assertEq(metadata.royaltySplits[1], 3000);
    }

    function test_RevertWhen_InvalidRoyaltySplits() public {
        address[] memory collabs = new address[](1);
        collabs[0] = creator;

        uint16[] memory splits = new uint16[](1);
        splits[0] = 5000; // Only 50%, should fail

        vm.prank(creator);
        vm.expectRevert("Splits must equal 100%");
        dipnft.mintIPNFT(
            creator,
            "ipfs://metadata",
            "QmTestContentHash",
            "phash123",
            collabs,
            splits,
            "image",
            "Midjourney v6",
            "test prompt"
        );
    }

    function test_RevertWhen_DuplicateContentHash() public {
        address[] memory collabs = new address[](1);
        collabs[0] = creator;

        uint16[] memory splits = new uint16[](1);
        splits[0] = 10000;

        // First mint should succeed
        vm.prank(creator);
        dipnft.mintIPNFT(
            creator,
            "ipfs://metadata1",
            "QmTestContentHash",
            "phash123",
            collabs,
            splits,
            "image",
            "Midjourney v6",
            "test prompt"
        );

        // Second mint with same content hash should fail
        vm.prank(creator);
        vm.expectRevert("Content already minted");
        dipnft.mintIPNFT(
            creator,
            "ipfs://metadata2",
            "QmTestContentHash", // Same content hash
            "phash456",
            collabs,
            splits,
            "image",
            "Midjourney v6",
            "test prompt"
        );
    }

    function testUpdateTokenURI() public {
        address[] memory collabs = new address[](1);
        collabs[0] = creator;

        uint16[] memory splits = new uint16[](1);
        splits[0] = 10000;

        vm.prank(creator);
        uint256 tokenId = dipnft.mintIPNFT(
            creator,
            "ipfs://metadata",
            "QmTestContentHash",
            "phash123",
            collabs,
            splits,
            "image",
            "Midjourney v6",
            "test prompt"
        );

        // Update URI
        vm.prank(creator);
        dipnft.updateTokenURI(tokenId, "ipfs://new-metadata");

        assertEq(dipnft.tokenURI(tokenId), "ipfs://new-metadata");
    }

    function test_RevertWhen_UpdateTokenURINotOwner() public {
        address[] memory collabs = new address[](1);
        collabs[0] = creator;

        uint16[] memory splits = new uint16[](1);
        splits[0] = 10000;

        vm.prank(creator);
        uint256 tokenId = dipnft.mintIPNFT(
            creator,
            "ipfs://metadata",
            "QmTestContentHash",
            "phash123",
            collabs,
            splits,
            "image",
            "Midjourney v6",
            "test prompt"
        );

        // Try to update URI as non-owner
        vm.prank(address(3));
        vm.expectRevert("Not token owner");
        dipnft.updateTokenURI(tokenId, "ipfs://new-metadata");
    }

    function testPauseUnpause() public {
        assertFalse(dipnft.paused());

        // Pause
        dipnft.pause();
        assertTrue(dipnft.paused());

        // Unpause
        dipnft.unpause();
        assertFalse(dipnft.paused());
    }

    function test_RevertWhen_MintWhenPaused() public {
        address[] memory collabs = new address[](1);
        collabs[0] = creator;

        uint16[] memory splits = new uint16[](1);
        splits[0] = 10000;

        // Pause contract
        dipnft.pause();

        // Try to mint while paused
        vm.prank(creator);
        vm.expectRevert();
        dipnft.mintIPNFT(
            creator,
            "ipfs://metadata",
            "QmTestContentHash",
            "phash123",
            collabs,
            splits,
            "image",
            "Midjourney v6",
            "test prompt"
        );
    }
}
