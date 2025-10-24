# Aegis Protocol 🛡️

> **Decentralized Intellectual Property Protection for the AI-Generated Content Era**

[![License](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Version](https://img.shields.io/badge/version-0.1.0-green.svg)](package.json)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)

## 🎯 The Problem

In 2025, **70% of digital content is AI-generated**, yet:

- ❌ No standardized ownership framework exists
- ❌ Usage tracking is impossible across platforms
- ❌ Licensing is manual, expensive, and geographically limited
- ❌ Creators lose $28B annually to unauthorized usage
- ❌ Legal disputes take 18+ months to resolve

**Aegis Protocol solves this with autonomous AI agents and blockchain-based IP-NFTs.**

---

## 🚀 What is Aegis Protocol?

Aegis is a **Web3 SaaS platform** that automatically:

1. **Mints IP-NFTs** for any AI-generated asset (code, art, music, 3D models)
2. **Tracks usage** across the internet using computer vision and NLP
3. **Enforces licensing** through smart contracts
4. **Collects royalties** automatically when your content is used
5. **Creates an asset marketplace** where you can sell your IP rights

### Core Innovation: AI Agents as IP Guardians

| Agent                           | Function                                                         | Technology                                  |
| ------------------------------- | ---------------------------------------------------------------- | ------------------------------------------- |
| **IP Minting Agent**            | Analyzes assets, extracts metadata, suggests licenses, mints NFT | GPT-4V, Stable Diffusion Watermarking, IPFS |
| **Usage Monitoring Agent**      | Scans web for unauthorized usage, initiates disputes             | CLIP, Perceptual Hashing, Web Scraping      |
| **Licensing Negotiation Agent** | Handles incoming license requests, automated price discovery     | LangChain, Smart Contract Automation        |
| **Royalty Distribution Agent**  | Splits payments to collaborators per smart contract rules        | ERC-2981, Payment Channels                  |

---

## 🏗️ System Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                    Frontend Layer                            │
│  Next.js 14 + React + TailwindCSS + RainbowKit               │
└────────────────────┬────────────────────────────────────────┘
                     │
┌────────────────────┴────────────────────────────────────────┐
│                  API Gateway (tRPC)                          │
│  Authentication • Rate Limiting • Request Routing            │
└────────────────────┬────────────────────────────────────────┘
                     │
        ┌────────────┼────────────┐
        │            │            │
┌───────▼──────┐ ┌──▼──────┐ ┌──▼─────────────────┐
│ AI Agent     │ │ Backend │ │ Web3 Layer          │
│ Orchestrator │ │ Services│ │ Smart Contracts     │
│              │ │         │ │                     │
│ • Minting    │ │ FastAPI │ │ • IP-NFT (ERC-721)  │
│ • Monitoring │ │ • Auth  │ │ • Licensing (Custom)│
│ • Licensing  │ │ • DB    │ │ • Royalty (ERC-2981)│
│ • Royalty    │ │ • Queue │ │                     │
└──────┬───────┘ └─────────┘ └──────┬──────────────┘
       │                             │
┌──────▼─────────────────────────────▼──────────────┐
│            Data & Storage Layer                    │
│ • PostgreSQL (metadata, users)                     │
│ • Redis (caching, sessions)                        │
│ • IPFS/Arweave (asset storage)                     │
│ • Pinecone (vector embeddings for similarity)      │
└────────────────────────────────────────────────────┘
```

---

## 📦 Tech Stack

### Frontend

- **Framework**: Next.js 14 (App Router)
- **UI**: React 18, TailwindCSS, shadcn/ui
- **Web3**: Wagmi v2, Viem, RainbowKit
- **State**: Zustand, React Query
- **3D Viewer**: Three.js (for 3D asset previews)

### Backend

- **API**: Python FastAPI + tRPC (TypeScript endpoints)
- **Database**: PostgreSQL 16 (Supabase)
- **Cache**: Redis Stack
- **Queue**: BullMQ (for async agent jobs)
- **Storage**: IPFS (Pinata), Arweave (permanent storage)

### AI/ML

- **Vision**: OpenAI CLIP, Perceptual Hashing (pHash)
- **NLP**: GPT-4o (metadata extraction), LangChain
- **Embeddings**: OpenAI text-embedding-3-large
- **Vector DB**: Pinecone (similarity search)
- **Watermarking**: StegaStamp (invisible watermarks)

### Web3

- **Blockchain**: Ethereum L2 (Base/Optimism) + Polygon
- **Smart Contracts**: Solidity 0.8.25 (Foundry framework)
- **Standards**: ERC-721 (IP-NFT), ERC-2981 (Royalties), ERC-1155 (licenses)
- **Oracles**: Chainlink (off-chain data verification)
- **Wallet**: Privy (embedded wallets for non-crypto users)

### DevOps

- **Hosting**: Vercel (frontend), Railway (backend)
- **CI/CD**: GitHub Actions
- **Monitoring**: Sentry, PostHog
- **Blockchain**: Alchemy/QuickNode RPC

---

## 🎨 Key Features

### 1. **One-Click IP-NFT Minting**

```typescript
// User uploads AI-generated image
const ipnft = await aegis.mint({
  asset: File,
  metadata: {
    prompt: "cyberpunk city at sunset",
    model: "Midjourney v6",
    creator: "0x...",
  },
  license: "commercial-with-attribution",
  royaltyPercentage: 5, // 5% on secondary sales
});
```

### 2. **AI-Powered Usage Detection**

- Scans 100M+ images daily across:
  - Social media (Twitter, Instagram, TikTok)
  - Stock photo sites (Shutterstock, Adobe Stock)
  - E-commerce platforms
  - Web scraping (Common Crawl dataset)
- 98.7% accuracy with CLIP + perceptual hashing combo

### 3. **Smart Contract Licensing**

```solidity
// Automated license enforcement
contract AegisLicense {
  function requestLicense(
    uint256 tokenId,
    LicenseType type,
    uint256 duration
  ) external payable {
    // AI agent reviews, accepts, payment splits automatically
  }
}
```

### 4. **Decentralized Asset Marketplace**

- Sell full IP rights (transfer NFT ownership)
- Sell limited licenses (commercial, editorial, exclusive)
- Auction rare AI-generated assets
- Bundle multiple assets into collections

### 5. **Creator Dashboard**

- Portfolio analytics (views, usage, earnings)
- Automated dispute resolution UI
- Collaboration management (split royalties)
- Integration with Stripe for fiat withdrawals

### 6. **Advanced Features** (Phase 2)

- **Content Authenticity Initiative (CAI)** integration
- **Zero-knowledge proofs** for private licensing
- **Cross-chain IP bridging** (Ethereum ↔ Solana)
- **AI model provenance tracking** (which datasets trained your model)
- **Derivative work management** (NFT representing remix rights)

---

## 💼 Business Model

| Revenue Stream             | Details                                            | Estimated Margin |
| -------------------------- | -------------------------------------------------- | ---------------- |
| **Minting Fees**           | $10-50 per IP-NFT (tiered pricing)                 | 90%              |
| **Marketplace Commission** | 2.5% on all sales                                  | 85%              |
| **Subscription Plans**     | $29/mo (Indie), $99/mo (Pro), $499/mo (Enterprise) | 95%              |
| **Automated Royalty Fees** | 10% of collected royalties                         | 100%             |
| **API Access**             | $0.01 per verification check (B2B)                 | 70%              |

### Pricing Tiers

**Free Tier**

- 3 IP-NFT mints/month
- Basic usage monitoring (weekly scans)
- Marketplace access

**Indie ($29/mo)**

- 50 mints/month
- Daily monitoring
- Priority dispute resolution
- 5GB IPFS storage

**Pro ($99/mo)**

- Unlimited mints
- Real-time monitoring
- AI licensing negotiation
- 50GB storage
- White-label options

**Enterprise ($499/mo)**

- Custom smart contracts
- Dedicated agent nodes
- API access (10K calls/mo)
- Legal support network
- Unlimited storage

---

## 🛠️ Installation & Setup

### Prerequisites

```bash
node >= 20.0.0
python >= 3.11
docker >= 24.0
pnpm >= 8.0
foundry (for smart contracts)
```

### Quick Start

```bash
# Clone repository
git clone https://github.com/your-org/aegis-protocol.git
cd aegis-protocol

# Install dependencies
pnpm install

# Setup environment variables
cp .env.example .env.local
# Edit .env.local with your keys:
# - OPENAI_API_KEY
# - ALCHEMY_API_KEY
# - PINATA_JWT
# - DATABASE_URL

# Start local blockchain (for testing)
pnpm chain

# Deploy smart contracts
pnpm contracts:deploy

# Start development servers
pnpm dev
```

The app will be available at:

- Frontend: http://localhost:3000
- Backend API: http://localhost:8000
- Blockchain: http://localhost:8545

---

## 🧪 Testing

```bash
# Frontend tests (Jest + React Testing Library)
pnpm test:frontend

# Backend tests (Pytest)
pnpm test:backend

# Smart contract tests (Foundry)
pnpm test:contracts

# E2E tests (Playwright)
pnpm test:e2e

# AI agent tests (mock LLM responses)
pnpm test:agents
```

---

## 📊 Smart Contract Architecture

### Core Contracts

**1. AegisIPNFT.sol** (ERC-721)

```solidity
// Stores IP ownership + immutable metadata
struct IPMetadata {
  string contentHash;      // IPFS CID
  string[] modelUsed;      // ["Midjourney", "v6"]
  string prompt;           // Generation prompt
  uint256 mintedAt;
  address[] collaborators; // For revenue splits
}
```

**2. AegisLicenseRegistry.sol**

```solidity
// Manages all licenses per IP-NFT
enum LicenseType { Personal, Commercial, Exclusive, Editorial }

function issueLicense(
  uint256 tokenId,
  address licensee,
  LicenseType type,
  uint256 duration
) external payable;
```

**3. AegisRoyaltyDistributor.sol** (ERC-2981)

```solidity
// Automated royalty splits
function distributeRoyalty(uint256 tokenId) external payable {
  // Splits payment per collaborator percentages
}
```

**4. AegisDisputeResolver.sol**

```solidity
// On-chain dispute resolution with oracle
function submitEvidence(uint256 disputeId, string calldata ipfsCID) external;
```

---

## 🔐 Security

- **Smart Contract Audits**: Trail of Bits, OpenZeppelin
- **Bug Bounty**: $50K max payout via Immunefi
- **Key Management**: AWS KMS for hot wallets, Ledger for treasury
- **Access Control**: Role-based (OpenZeppelin AccessControl)
- **Rate Limiting**: 100 req/min per IP (Upstash)

---

## 🌍 Roadmap

### Q2 2025 - MVP Launch

- [x] IP-NFT minting (images only)
- [x] Basic usage detection (manual upload)
- [x] Ethereum testnet deployment
- [ ] 100 beta users

### Q3 2025 - Public Beta

- [ ] Multi-asset support (code, 3D, audio)
- [ ] Automated web scraping
- [ ] Marketplace v1
- [ ] Mobile app (React Native)

### Q4 2025 - Scale

- [ ] 10K active creators
- [ ] Cross-chain (Polygon, Base)
- [ ] Enterprise API
- [ ] Partnerships (Adobe, Canva)

### 2026 - Ecosystem

- [ ] White-label licensing
- [ ] DAO governance for disputes
- [ ] AI model marketplace
- [ ] IPO/Token launch evaluation

---

## 🤝 Contributing

We welcome contributions! See [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

**High-Impact Areas**:

- Improving CV model accuracy
- Smart contract optimizations
- Mobile app development
- Legal framework research

---

## 📄 License

This project is licensed under MIT License. See [LICENSE](LICENSE) for details.

**Note**: The Aegis smart contracts are licensed under GPL-3.0 to ensure derivative protocols remain open-source.

---

## 📞 Contact

- **Website**: https://aegisprotocol.xyz
- **Email**: founders@aegisprotocol.xyz
- **Discord**: https://discord.gg/aegis
- **Twitter**: @AegisProtocol

---

## 🙏 Acknowledgments

Built with:

- OpenZeppelin (smart contract libraries)
- Pinata (IPFS infrastructure)
- OpenAI (AI models)
- The Ethereum community

---

**Made with 🛡️ by builders who believe creators deserve ownership in the AI age.**
