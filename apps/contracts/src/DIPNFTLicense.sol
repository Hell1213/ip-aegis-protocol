// SPDX-License-Identifier: MIT
pragma solidity ^0.8.25;

import "@openzeppelin/contracts/access/Ownable.sol";
import "@openzeppelin/contracts/utils/ReentrancyGuard.sol";
import "@openzeppelin/contracts/utils/Pausable.sol";
import "./DIPNFT.sol";

/// @title D-IP-NFT Licensing Contract
/// @notice Manages licenses for IP-NFTs
contract DIPNFTLicense is Ownable, ReentrancyGuard, Pausable {
    DIPNFT public dipnftContract;

    enum LicenseType { PERSONAL, COMMERCIAL, EXCLUSIVE, EDITORIAL }
    enum Duration { MONTH, YEAR, PERPETUAL }

    struct License {
        uint256 tokenId;
        address licensee;
        LicenseType licenseType;
        Duration duration;
        uint256 price;
        uint256 issuedAt;
        uint256 expiresAt;
        bool isActive;
    }

    // tokenId => licensee => License
    mapping(uint256 => mapping(address => License)) public licenses;

    // tokenId => LicenseType => base price
    mapping(uint256 => mapping(LicenseType => uint256)) public licensePricing;

    event LicenseIssued(
        uint256 indexed tokenId,
        address indexed licensee,
        LicenseType licenseType,
        uint256 price
    );

    event LicenseRevoked(
        uint256 indexed tokenId,
        address indexed licensee
    );

    event LicensePricingSet(
        uint256 indexed tokenId,
        LicenseType licenseType,
        uint256 price
    );

    constructor(address _dipnftContract) Ownable(msg.sender) {
        dipnftContract = DIPNFT(_dipnftContract);
    }

    /// @notice Set pricing for a license type
    function setLicensePricing(
        uint256 tokenId,
        LicenseType licenseType,
        uint256 price
    ) external {
        require(
            dipnftContract.ownerOf(tokenId) == msg.sender,
            "Not token owner"
        );
        require(price > 0, "Price must be greater than 0");
        
        licensePricing[tokenId][licenseType] = price;
        emit LicensePricingSet(tokenId, licenseType, price);
    }

    /// @notice Purchase a license
    function purchaseLicense(
        uint256 tokenId,
        LicenseType licenseType,
        Duration duration
    ) external payable nonReentrant whenNotPaused {
        uint256 basePrice = licensePricing[tokenId][licenseType];
        require(basePrice > 0, "License not available");
        require(dipnftContract.ownerOf(tokenId) != address(0), "Token does not exist");

        uint256 finalPrice = calculatePrice(basePrice, duration);
        require(msg.value >= finalPrice, "Insufficient payment");

        // Calculate expiration
        uint256 expiresAt;
        if (duration == Duration.MONTH) {
            expiresAt = block.timestamp + 30 days;
        } else if (duration == Duration.YEAR) {
            expiresAt = block.timestamp + 365 days;
        } else {
            expiresAt = type(uint256).max; // Perpetual
        }

        // Create license
        licenses[tokenId][msg.sender] = License({
            tokenId: tokenId,
            licensee: msg.sender,
            licenseType: licenseType,
            duration: duration,
            price: finalPrice,
            issuedAt: block.timestamp,
            expiresAt: expiresAt,
            isActive: true
        });

        // Pay IP owner (with royalty distribution)
        _distributePayment(tokenId, finalPrice);

        emit LicenseIssued(tokenId, msg.sender, licenseType, finalPrice);
    }

    /// @notice Check if address has valid license
    function hasActiveLicense(
        uint256 tokenId,
        address user
    ) external view returns (bool) {
        License memory license = licenses[tokenId][user];

        if (!license.isActive) return false;
        if (block.timestamp > license.expiresAt) return false;

        return true;
    }

    /// @notice Get license details
    function getLicense(
        uint256 tokenId,
        address licensee
    ) external view returns (License memory) {
        return licenses[tokenId][licensee];
    }

    /// @notice Revoke a license (only by IP owner or admin)
    function revokeLicense(
        uint256 tokenId,
        address licensee
    ) external {
        require(
            dipnftContract.ownerOf(tokenId) == msg.sender || msg.sender == owner(),
            "Not authorized"
        );

        licenses[tokenId][licensee].isActive = false;
        emit LicenseRevoked(tokenId, licensee);
    }

    /// @notice Calculate price based on duration
    function calculatePrice(
        uint256 basePrice,
        Duration duration
    ) public pure returns (uint256) {
        if (duration == Duration.MONTH) {
            return basePrice;
        } else if (duration == Duration.YEAR) {
            return basePrice * 10; // 10 months price for yearly
        } else {
            return basePrice * 100; // 100 months for perpetual
        }
    }

    /// @notice Distribute payment to IP owner and collaborators
    function _distributePayment(uint256 tokenId, uint256 amount) internal {
        DIPNFT.IPMetadata memory metadata = dipnftContract.getIPMetadata(tokenId);

        // Get royalty splits
        address[] memory collabs = metadata.collaborators;
        uint16[] memory splits = metadata.royaltySplits;

        // Distribute payments
        for (uint i = 0; i < collabs.length; i++) {
            uint256 share = (amount * splits[i]) / 10000;
            if (share > 0) {
                payable(collabs[i]).transfer(share);
            }
        }
    }

    /// @notice Emergency pause
    function pause() external onlyOwner {
        _pause();
    }

    function unpause() external onlyOwner {
        _unpause();
    }

    /// @notice Withdraw contract balance (emergency only)
    function withdraw() external onlyOwner {
        payable(owner()).transfer(address(this).balance);
    }
}
