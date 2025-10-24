// SPDX-License-Identifier: MIT
pragma solidity ^0.8.25;

import "@openzeppelin/contracts/token/ERC721/ERC721.sol";
import "@openzeppelin/contracts/token/ERC721/extensions/ERC721URIStorage.sol";
import "@openzeppelin/contracts/access/Ownable.sol";
import "@openzeppelin/contracts/utils/ReentrancyGuard.sol";
import "@openzeppelin/contracts/utils/Pausable.sol";

/// @title D-IP-NFT Core Contract
/// @notice Represents intellectual property rights as NFTs
contract DIPNFT is ERC721, ERC721URIStorage, Ownable, ReentrancyGuard, Pausable {
    uint256 private _tokenIds;

    /// @notice Metadata for each IP-NFT
    struct IPMetadata {
        string contentHash;      // IPFS CID of original content
        string perceptualHash;   // pHash for similarity detection
        uint256 mintedAt;
        address[] collaborators; // For revenue splits
        uint16[] royaltySplits;  // In basis points (100 = 1%)
        string assetType;        // image, video, audio, 3d, code
        string aiModel;          // Midjourney, DALL-E, etc.
        string prompt;           // Generation prompt
    }

    mapping(uint256 => IPMetadata) public ipMetadata;
    mapping(string => bool) public usedContentHashes; // Prevent duplicate content

    event IPNFTMinted(
        uint256 indexed tokenId,
        address indexed creator,
        string contentHash,
        string assetType
    );

    event MetadataUpdated(
        uint256 indexed tokenId,
        string newURI
    );

    constructor() ERC721("D-IP-NFT", "DIPNFT") Ownable(msg.sender) {}

    /// @notice Mint a new IP-NFT
    function mintIPNFT(
        address to,
        string memory uri,
        string memory contentHash,
        string memory perceptualHash,
        address[] memory collaborators,
        uint16[] memory royaltySplits,
        string memory assetType,
        string memory aiModel,
        string memory prompt
    ) external whenNotPaused nonReentrant returns (uint256) {
        require(collaborators.length == royaltySplits.length, "Length mismatch");
        require(!usedContentHashes[contentHash], "Content already minted");
        require(bytes(contentHash).length > 0, "Invalid content hash");
        require(bytes(perceptualHash).length > 0, "Invalid perceptual hash");

        // Validate royalty splits sum to 100%
        uint256 totalSplit = 0;
        for (uint i = 0; i < royaltySplits.length; i++) {
            totalSplit += royaltySplits[i];
        }
        require(totalSplit == 10000, "Splits must equal 100%");

        _tokenIds++;
        uint256 newTokenId = _tokenIds;

        _safeMint(to, newTokenId);
        _setTokenURI(newTokenId, uri);

        // Mark content hash as used
        usedContentHashes[contentHash] = true;

        ipMetadata[newTokenId] = IPMetadata({
            contentHash: contentHash,
            perceptualHash: perceptualHash,
            mintedAt: block.timestamp,
            collaborators: collaborators,
            royaltySplits: royaltySplits,
            assetType: assetType,
            aiModel: aiModel,
            prompt: prompt
        });

        emit IPNFTMinted(newTokenId, to, contentHash, assetType);
        return newTokenId;
    }

    /// @notice Update token URI (only by owner)
    function updateTokenURI(uint256 tokenId, string memory newURI) external {
        require(ownerOf(tokenId) != address(0), "Token does not exist");
        require(ownerOf(tokenId) == msg.sender, "Not token owner");
        
        _setTokenURI(tokenId, newURI);
        emit MetadataUpdated(tokenId, newURI);
    }

    /// @notice Get metadata for a token
    function getIPMetadata(uint256 tokenId) external view returns (IPMetadata memory) {
        require(ownerOf(tokenId) != address(0), "Token does not exist");
        return ipMetadata[tokenId];
    }

    /// @notice Check if content hash is already used
    function isContentHashUsed(string memory contentHash) external view returns (bool) {
        return usedContentHashes[contentHash];
    }

    /// @notice Get total supply
    function totalSupply() external view returns (uint256) {
        return _tokenIds;
    }

    /// @notice Emergency pause
    function pause() external onlyOwner {
        _pause();
    }

    function unpause() external onlyOwner {
        _unpause();
    }

    // Required overrides - _burn is handled by ERC721URIStorage

    function tokenURI(uint256 tokenId)
        public
        view
        override(ERC721, ERC721URIStorage)
        returns (string memory)
    {
        return super.tokenURI(tokenId);
    }

    function supportsInterface(bytes4 interfaceId)
        public
        view
        override(ERC721, ERC721URIStorage)
        returns (bool)
    {
        return super.supportsInterface(interfaceId);
    }
}
