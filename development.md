# D-IP-NFT Development Guide 🛡️

## Complete Build Documentation - From Zero to Production

**Project**: Decentralized Intellectual Property NFT Creator  
**Timeline**: 10 months (MVP in 3 months)  
**Status**: Pre-development  
**Last Updated**: October 20, 2025

---

## 📋 Table of Contents

1. [Project Overview](#project-overview)
2. [Pre-Development Checklist](#pre-development-checklist)
3. [Development Environment Setup](#development-environment-setup)
4. [Phase-by-Phase Build Guide](#phase-by-phase-build-guide)
5. [Smart Contract Development](#smart-contract-development)
6. [Backend Architecture](#backend-architecture)
7. [Frontend Development](#frontend-development)
8. [AI/ML Integration](#ai-ml-integration)
9. [Testing Strategy](#testing-strategy)
10. [Deployment Guide](#deployment-guide)
11. [Security Checklist](#security-checklist)
12. [API Keys & Credentials Management](#api-keys-credentials-management)
13. [UI/UX Design Principles](#ui-ux-design-principles)
14. [Performance Optimization](#performance-optimization)
15. [Monitoring & Maintenance](#monitoring-maintenance)
16. [Common Pitfalls & Solutions](#common-pitfalls-solutions)

---

## 🎯 Project Overview

### Vision Statement

D-IP-NFT enables creators to mint, protect, and monetize their AI-generated content through blockchain-based IP-NFTs with autonomous AI agent monitoring.

### Core Value Propositions

1. **One-click IP protection** for AI-generated assets
2. **Automated usage monitoring** across the web
3. **Smart contract licensing** with transparent royalty splits
4. **Decentralized marketplace** for IP rights trading

### Success Metrics

```yaml
Month 3 (MVP):
  users: 100
  ipnfts_minted: 500
  revenue: $500

Month 6:
  users: 1000
  ipnfts_minted: 5000
  mrr: $3000

Month 12:
  users: 10000
  ipnfts_minted: 50000
  mrr: $30000
  gmv: $200000
```

---

## ✅ Pre-Development Checklist

### Legal & Business Setup

**Week 0 - Before Writing Any Code:**

- [ ] **Business Entity**

  ```
  Recommended: Delaware C-Corp (if seeking VC funding)
  Alternative: LLC (if bootstrapping)
  Cost: $500-1000
  Timeline: 2-3 weeks
  Platform: Stripe Atlas or Clerky
  ```

- [ ] **Domain & Branding**

  - [ ] Register domain: `dipnft.xyz` or `dipnft.io` (Namecheap, $12-50/year)
  - [ ] Social handles:
    - Twitter: @dipnft
    - Discord: dipnft
    - GitHub org: github.com/dipnft
  - [ ] Email: founders@dipnft.xyz (Google Workspace, $6/user/mo)

- [ ] **Legal Documents** (Consult lawyer - $500-2000)

  - [ ] Terms of Service template
  - [ ] Privacy Policy (GDPR/CCPA compliant)
  - [ ] DMCA takedown policy
  - [ ] User IP disclaimer (critical!)
  - [ ] Cookie policy

- [ ] **Banking & Payments**
  - [ ] Business bank account (Mercury, Brex, or traditional bank)
  - [ ] Stripe account (for fiat payments)
  - [ ] Crypto wallet for treasury (Gnosis Safe multisig)

### Technical Accounts Setup

**Create accounts on these platforms:**

| Service    | Purpose             | Cost        | Critical?       |
| ---------- | ------------------- | ----------- | --------------- |
| GitHub     | Code hosting        | Free        | ✅ Yes          |
| Vercel     | Frontend hosting    | Free tier   | ✅ Yes          |
| Railway    | Backend hosting     | $5/mo       | ✅ Yes          |
| Supabase   | PostgreSQL database | Free tier   | ✅ Yes          |
| Alchemy    | Ethereum RPC        | Free tier   | ✅ Yes          |
| OpenAI     | AI models           | Pay-per-use | ✅ Yes          |
| Pinata     | IPFS storage        | Free tier   | ✅ Yes          |
| Sentry     | Error tracking      | Free tier   | ⚠️ Important    |
| PostHog    | Analytics           | Free tier   | ⚠️ Important    |
| Cloudflare | CDN + DNS           | Free tier   | ⚠️ Important    |
| Resend     | Transactional email | Free tier   | ⚠️ Important    |
| Upstash    | Redis hosting       | Free tier   | 💡 Nice to have |
| Doppler    | Secrets management  | Free tier   | 💡 Nice to have |

---

## 🖥️ Development Environment Setup

### Initial Project Structure

```bash
# Day 1 - 30 minutes
mkdir D-IP-NFT && cd D-IP-NFT

# Initialize Git
git init
git remote add origin https://github.com/dipnft/dipnft.git

# Create base structure
mkdir -p {apps/{web,backend,contracts},packages/{ui,config,types,utils},docs}

# Create essential files
touch README.md .gitignore .env.example
```

### Monorepo Setup with Turborepo

```bash
# Install pnpm (faster than npm/yarn)
npm install -g pnpm

# Initialize package.json
pnpm init

# Install Turborepo
pnpm add -D turbo

# Create turbo.json
cat > turbo.json << 'EOF'
{
  "$schema": "https://turbo.build/schema.json",
  "pipeline": {
    "build": {
      "dependsOn": ["^build"],
      "outputs": [".next/**", "dist/**"]
    },
    "dev": {
      "cache": false,
      "persistent": true
    },
    "test": {
      "dependsOn": ["^build"]
    },
    "lint": {}
  }
}
EOF
```

### Root package.json Configuration

```json
{
  "name": "dipnft",
  "private": true,
  "scripts": {
    "dev": "turbo run dev",
    "build": "turbo run build",
    "test": "turbo run test",
    "lint": "turbo run lint",
    "format": "prettier --write \"**/*.{ts,tsx,md}\"",
    "contracts:deploy": "cd apps/contracts && forge script script/Deploy.s.sol",
    "db:migrate": "cd apps/backend && alembic upgrade head",
    "db:seed": "cd apps/backend && python scripts/seed.py"
  },
  "devDependencies": {
    "turbo": "^2.0.0",
    "prettier": "^3.3.0",
    "eslint": "^8.57.0",
    "typescript": "^5.5.0"
  },
  "packageManager": "pnpm@8.15.0",
  "engines": {
    "node": ">=20.0.0",
    "pnpm": ">=8.0.0"
  }
}
```

### Environment Variables Template

```bash
# .env.example (copy to .env.local)

# ============================================
# BLOCKCHAIN & WEB3
# ============================================
NEXT_PUBLIC_CHAIN_ID=8453                    # Base mainnet
NEXT_PUBLIC_ALCHEMY_API_KEY=your_key_here
NEXT_PUBLIC_WALLETCONNECT_PROJECT_ID=your_id_here

# Contract Addresses (update after deployment)
NEXT_PUBLIC_IPNFT_CONTRACT_ADDRESS=0x...
NEXT_PUBLIC_LICENSE_CONTRACT_ADDRESS=0x...
NEXT_PUBLIC_ROYALTY_CONTRACT_ADDRESS=0x...

# ============================================
# AI & ML SERVICES
# ============================================
OPENAI_API_KEY=sk-...                        # GPT-4, Whisper, DALL-E
ANTHROPIC_API_KEY=sk-ant-...                 # Claude (for complex analysis)
REPLICATE_API_KEY=...                        # Stable Diffusion, CLIP
HUME_AI_API_KEY=...                          # Emotion detection (optional)

# ============================================
# STORAGE & IPFS
# ============================================
PINATA_JWT=eyJhbGc...                        # IPFS pinning
PINATA_GATEWAY_URL=https://gateway.pinata.cloud
AWS_ACCESS_KEY_ID=...                        # S3 backup storage
AWS_SECRET_ACCESS_KEY=...
AWS_REGION=us-east-1
AWS_S3_BUCKET=dipnft-assets

# ============================================
# DATABASE
# ============================================
DATABASE_URL=postgresql://user:pass@host:5432/dipnft
REDIS_URL=redis://default:pass@host:6379

# ============================================
# AUTHENTICATION & SECURITY
# ============================================
NEXTAUTH_SECRET=generate_with_openssl        # openssl rand -base64 32
NEXTAUTH_URL=http://localhost:3000
JWT_SECRET=another_random_secret

# For Web3 auth (Privy or similar)
NEXT_PUBLIC_PRIVY_APP_ID=...
PRIVY_APP_SECRET=...

# ============================================
# PAYMENTS
# ============================================
STRIPE_SECRET_KEY=sk_test_...
STRIPE_WEBHOOK_SECRET=whsec_...
NEXT_PUBLIC_STRIPE_PUBLISHABLE_KEY=pk_test_...

# ============================================
# EMAIL & NOTIFICATIONS
# ============================================
RESEND_API_KEY=re_...                        # Email service
DISCORD_WEBHOOK_URL=https://discord.com...   # Alert notifications

# ============================================
# MONITORING & ANALYTICS
# ============================================
SENTRY_DSN=https://...@sentry.io/...
NEXT_PUBLIC_POSTHOG_KEY=phc_...
NEXT_PUBLIC_POSTHOG_HOST=https://app.posthog.com

# ============================================
# EXTERNAL APIS (for usage monitoring)
# ============================================
GOOGLE_VISION_API_KEY=...                    # Reverse image search
TINEYE_API_KEY=...                           # Reverse image search
BING_SEARCH_API_KEY=...                      # Web scraping

# ============================================
# DEVELOPMENT
# ============================================
NODE_ENV=development
LOG_LEVEL=debug
ENABLE_API_RATE_LIMITING=false
```

### Git Configuration

```bash
# .gitignore
# Dependencies
node_modules/
.pnp/
.pnp.js

# Environment
.env
.env.local
.env.*.local
*.key
*.pem

# Build outputs
.next/
dist/
build/
out/

# Logs
*.log
npm-debug.log*

# IDE
.vscode/
.idea/
*.swp
*.swo

# OS
.DS_Store
Thumbs.db

# Testing
coverage/
.nyc_output/

# Blockchain
cache/
artifacts/
broadcast/

# Temporary
tmp/
temp/
```

### Development Tools Installation

```bash
# Install Node.js 20+ (via nvm)
curl -o- https://raw.githubusercontent.com/nvm-sh/nvm/v0.39.0/install.sh | bash
nvm install 20
nvm use 20

# Install pnpm
npm install -g pnpm

# Install Foundry (for smart contracts)
curl -L https://foundry.paradigm.xyz | bash
foundryup

# Install Python 3.11+ (for backend)
# macOS:
brew install python@3.11

# Linux:
sudo apt update && sudo apt install python3.11 python3.11-venv

# Verify installations
node --version    # Should be v20.x.x
pnpm --version    # Should be 8.x.x
forge --version   # Should show Foundry version
python3 --version # Should be 3.11.x
```

---

## 📅 Phase-by-Phase Build Guide

### PHASE 1: Foundation (Week 1-4)

**Goal**: Set up all infrastructure, deploy basic NFT contract, create simple UI

#### Week 1: Smart Contracts Basics

**Day 1-2: Learn Solidity**

```bash
# Complete these tutorials:
1. CryptoZombies (https://cryptozombies.io/) - Lessons 1-6
2. Solidity by Example (https://solidity-by-example.org/)
   - Read: Variables, Functions, Modifiers, Events
3. OpenZeppelin documentation
   - Understand ERC721, Ownable, ReentrancyGuard

# Practice exercises:
- Write a simple token contract
- Deploy to Remix IDE
- Test basic functionality
```

**Day 3-4: D-IP-NFT Base Contract**

```bash
cd apps/contracts
forge init

# Install dependencies
forge install OpenZeppelin/openzeppelin-contracts
forge install foundry-rs/forge-std

# Create contract structure
mkdir -p src/{core,interfaces,libraries} test script
```

**First Contract (src/core/DIPNFT.sol):**

```solidity
// SPDX-License-Identifier: MIT
pragma solidity ^0.8.25;

import "@openzeppelin/contracts/token/ERC721/ERC721.sol";
import "@openzeppelin/contracts/token/ERC721/extensions/ERC721URIStorage.sol";
import "@openzeppelin/contracts/access/Ownable.sol";
import "@openzeppelin/contracts/utils/Counters.sol";

/// @title D-IP-NFT Core Contract
/// @notice Represents intellectual property rights as NFTs
contract DIPNFT is ERC721, ERC721URIStorage, Ownable {
    using Counters for Counters.Counter;
    Counters.Counter private _tokenIds;

    /// @notice Metadata for each IP-NFT
    struct IPMetadata {
        string contentHash;      // IPFS CID of original content
        string perceptualHash;   // pHash for similarity detection
        uint256 mintedAt;
        address[] collaborators;
        uint16[] royaltySplits;  // In basis points (100 = 1%)
    }

    mapping(uint256 => IPMetadata) public ipMetadata;

    event IPNFTMinted(
        uint256 indexed tokenId,
        address indexed creator,
        string contentHash
    );

    constructor() ERC721("D-IP-NFT", "DIPNFT") {}

    /// @notice Mint a new IP-NFT
    function mintIPNFT(
        address to,
        string memory uri,
        string memory contentHash,
        string memory perceptualHash,
        address[] memory collaborators,
        uint16[] memory royaltySplits
    ) external returns (uint256) {
        require(collaborators.length == royaltySplits.length, "Length mismatch");

        uint256 totalSplit = 0;
        for (uint i = 0; i < royaltySplits.length; i++) {
            totalSplit += royaltySplits[i];
        }
        require(totalSplit == 10000, "Splits must equal 100%");

        _tokenIds.increment();
        uint256 newTokenId = _tokenIds.current();

        _safeMint(to, newTokenId);
        _setTokenURI(newTokenId, uri);

        ipMetadata[newTokenId] = IPMetadata({
            contentHash: contentHash,
            perceptualHash: perceptualHash,
            mintedAt: block.timestamp,
            collaborators: collaborators,
            royaltySplits: royaltySplits
        });

        emit IPNFTMinted(newTokenId, to, contentHash);
        return newTokenId;
    }

    // Required overrides
    function _burn(uint256 tokenId) internal override(ERC721, ERC721URIStorage) {
        super._burn(tokenId);
    }

    function tokenURI(uint256 tokenId)
        public
        view
        override(ERC721, ERC721URIStorage)
        returns (string memory)
    {
        return super.tokenURI(tokenId);
    }
}
```

**Test Contract (test/DIPNFT.t.sol):**

```solidity
// SPDX-License-Identifier: MIT
pragma solidity ^0.8.25;

import "forge-std/Test.sol";
import "../src/core/DIPNFT.sol";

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

        uint256 tokenId = dipnft.mintIPNFT(
            creator,
            "ipfs://metadata",
            "Qm...",
            "phash123",
            collabs,
            splits
        );

        assertEq(tokenId, 1);
        assertEq(dipnft.ownerOf(tokenId), creator);
    }

    function testFailInvalidRoyaltySplits() public {
        address[] memory collabs = new address[](1);
        collabs[0] = creator;

        uint16[] memory splits = new uint16[](1);
        splits[0] = 5000; // Only 50%, should fail

        dipnft.mintIPNFT(
            creator,
            "ipfs://metadata",
            "Qm...",
            "phash123",
            collabs,
            splits
        );
    }
}
```

**Run tests:**

```bash
forge test -vvv
# Should see all tests passing

# Deploy to testnet (Base Sepolia)
forge script script/Deploy.s.sol:DeployDIPNFT --rpc-url $BASE_SEPOLIA_RPC --broadcast --verify
```

#### Week 2: Frontend Foundation

**Day 1: Next.js Setup**

```bash
cd apps/web
pnpm create next-app@latest . --typescript --tailwind --app --src-dir

# Install core dependencies
pnpm add wagmi viem @rainbow-me/rainbowkit @tanstack/react-query
pnpm add zustand axios date-fns clsx tailwind-merge
pnpm add lucide-react @radix-ui/react-dialog @radix-ui/react-dropdown-menu

# Install dev dependencies
pnpm add -D @types/node prettier eslint-config-prettier
```

**Project structure:**

```
apps/web/
├── src/
│   ├── app/
│   │   ├── layout.tsx
│   │   ├── page.tsx
│   │   ├── mint/
│   │   │   └── page.tsx
│   │   ├── portfolio/
│   │   │   └── page.tsx
│   │   └── api/
│   │       └── auth/
│   ├── components/
│   │   ├── ui/            # shadcn components
│   │   ├── layout/
│   │   │   ├── Header.tsx
│   │   │   ├── Footer.tsx
│   │   │   └── Sidebar.tsx
│   │   ├── mint/
│   │   │   ├── UploadStep.tsx
│   │   │   ├── AnalysisStep.tsx
│   │   │   └── MintStep.tsx
│   │   └── common/
│   │       ├── WalletConnect.tsx
│   │       └── LoadingSpinner.tsx
│   ├── lib/
│   │   ├── wagmi.ts       # Web3 config
│   │   ├── utils.ts
│   │   └── api.ts
│   ├── hooks/
│   │   ├── useIPNFT.ts
│   │   └── useMint.ts
│   ├── store/
│   │   └── useStore.ts    # Zustand state
│   └── types/
│       └── index.ts
├── public/
├── package.json
└── tsconfig.json
```

**Day 2-3: Web3 Integration**

**lib/wagmi.ts:**

```typescript
import { getDefaultConfig } from "@rainbow-me/rainbowkit";
import { base, baseSepolia } from "wagmi/chains";

export const config = getDefaultConfig({
  appName: "D-IP-NFT",
  projectId: process.env.NEXT_PUBLIC_WALLETCONNECT_PROJECT_ID!,
  chains: [base, baseSepolia],
  ssr: true,
});
```

**app/layout.tsx:**

```typescript
"use client";

import "@rainbow-me/rainbowkit/styles.css";
import { QueryClient, QueryClientProvider } from "@tanstack/react-query";
import { WagmiProvider } from "wagmi";
import { RainbowKitProvider } from "@rainbow-me/rainbowkit";
import { config } from "@/lib/wagmi";

const queryClient = new QueryClient();

export default function RootLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  return (
    <html lang="en">
      <body>
        <WagmiProvider config={config}>
          <QueryClientProvider client={queryClient}>
            <RainbowKitProvider>{children}</RainbowKitProvider>
          </QueryClientProvider>
        </WagmiProvider>
      </body>
    </html>
  );
}
```

**Day 4-7: Basic UI Components**

Install shadcn/ui:

```bash
pnpm dlx shadcn-ui@latest init
pnpm dlx shadcn-ui@latest add button card input label dialog toast
```

**Create landing page (app/page.tsx):**

```typescript
import { Button } from "@/components/ui/button";
import Link from "next/link";

export default function Home() {
  return (
    <main className="min-h-screen bg-gradient-to-b from-slate-50 to-slate-100">
      {/* Hero Section */}
      <section className="container mx-auto px-4 py-20">
        <div className="max-w-3xl mx-auto text-center">
          <h1 className="text-6xl font-bold mb-6">
            Protect Your <span className="text-blue-600">AI-Generated</span>{" "}
            Content
          </h1>
          <p className="text-xl text-gray-600 mb-8">
            Mint IP-NFTs, monitor usage across the web, and enforce licensing
            automatically with AI agents.
          </p>
          <div className="flex gap-4 justify-center">
            <Link href="/mint">
              <Button size="lg">Mint Your First IP-NFT</Button>
            </Link>
            <Link href="/docs">
              <Button variant="outline" size="lg">
                Learn More
              </Button>
            </Link>
          </div>
        </div>
      </section>

      {/* Features Section */}
      <section className="container mx-auto px-4 py-20">
        <div className="grid md:grid-cols-3 gap-8">
          <FeatureCard
            icon="🛡️"
            title="One-Click Protection"
            description="Mint IP-NFTs with AI-extracted metadata in seconds"
          />
          <FeatureCard
            icon="🤖"
            title="AI Monitoring"
            description="Automated usage detection across 100M+ images daily"
          />
          <FeatureCard
            icon="💰"
            title="Smart Licensing"
            description="Enforce licenses and collect royalties automatically"
          />
        </div>
      </section>
    </main>
  );
}

function FeatureCard({
  icon,
  title,
  description,
}: {
  icon: string;
  title: string;
  description: string;
}) {
  return (
    <div className="p-6 bg-white rounded-lg shadow-sm">
      <div className="text-4xl mb-4">{icon}</div>
      <h3 className="text-xl font-semibold mb-2">{title}</h3>
      <p className="text-gray-600">{description}</p>
    </div>
  );
}
```

#### Week 3: Backend Setup

**Day 1-2: FastAPI Project Structure**

```bash
cd apps/backend
python3 -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Install dependencies
pip install fastapi uvicorn sqlalchemy alembic psycopg2-binary
pip install python-multipart pydantic pydantic-settings
pip install openai pinata-py redis python-jose passlib bcrypt

# Create requirements.txt
pip freeze > requirements.txt

# Project structure
mkdir -p src/{api,agents,services,db,utils,schemas}
touch src/__init__.py
```

**src/main.py:**

```python
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from src.api import auth, mint, ipnft, monitoring
from src.db.session import engine
from src.db import models

# Create database tables
models.Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="D-IP-NFT API",
    description="Backend for Decentralized IP-NFT Creator",
    version="0.1.0"
)

# CORS configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],  # Update for production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(auth.router, prefix="/api/auth", tags=["auth"])
app.include_router(mint.router, prefix="/api/mint", tags=["mint"])
app.include_router(ipnft.router, prefix="/api/ipnft", tags=["ipnft"])
app.include_router(monitoring.router, prefix="/api/monitoring", tags=["monitoring"])

@app.get("/")
def read_root():
    return {"message": "D-IP-NFT API is running"}

@app.get("/health")
def health_check():
    return {"status": "healthy"}
```

**src/db/models.py:**

```python
from sqlalchemy import Column, Integer, String, DateTime, Boolean, JSON, ForeignKey, Numeric
from sqlalchemy.orm import relationship
from datetime import datetime
from src.db.session import Base

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    wallet_address = Column(String, unique=True, index=True)
    email = Column(String, unique=True, nullable=True)
    username = Column(String, unique=True, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    subscription_tier = Column(String, default="free")  # free, indie, pro, enterprise

    ipnfts = relationship("IPNFT", back_populates="owner")

class IPNFT(Base):
    __tablename__ = "ipnfts"

    id = Column(Integer, primary_key=True, index=True)
    token_id = Column(Integer, unique=True, index=True)
    owner_id = Column(Integer, ForeignKey("users.id"))

    # Asset details
    asset_type = Column(String)  # image, video, audio, 3d, code
    content_hash = Column(String, unique=True)  # IPFS CID
    perceptual_hash = Column(String, index=True)  # For similarity search
    metadata_uri = Column(String)

    # AI-extracted metadata
    ai_metadata = Column(JSON)  # prompt, model, style, etc.

    # Licensing
    license_type = Column(String)  # commercial, personal, exclusive
    royalty_percentage = Column(Numeric(5, 2))  # e.g., 5.00 for 5%

    # Timestamps
    created_at = Column(DateTime, default=datetime.utcnow)
    minted_at = Column(DateTime, nullable=True)

    # Relationships
    owner = relationship("User", back_populates="ipnfts")
    usage_alerts = relationship("UsageAlert", back_populates="ipnft")

class UsageAlert(Base):
    __tablename__ = "usage_alerts"

    id = Column(Integer, primary_key=True, index=True)
    ipnft_id = Column(Integer, ForeignKey("ipnfts.id"))

    # Detection details
    found_url = Column(String)
    similarity_score = Column(Numeric(5, 4))  # 0.0000 to 1.0000
    has_license = Column(Boolean, default=False)

    # Status
    status = Column(String, default="pending")  # pending, approved, disputed, resolved

    # Timestamps
    detected_at = Column(DateTime, default=datetime.utcnow)
    resolved_at = Column(DateTime, nullable=True)

    # Relationship
    ipnft = relationship("IPNFT", back_populates="usage_alerts")
```

**Day 3-5: Database Setup & Migrations**

```bash
# Initialize Alembic
alembic init alembic

# Update alembic.ini with your DATABASE_URL

# Create first migration
alembic revision --autogenerate -m "Initial tables"

# Apply migration
alembic upgrade head
```

**Day 6-7: Basic API Endpoints**

**src/api/mint.py:**

```python
from fastapi import APIRouter, UploadFile, File, Depends, HTTPException
from sqlalchemy.orm import Session
from src.db.session import get_db
from src.services.ipfs_service import upload_to_ipfs
from src.agents.minting_agent import analyze_asset
from src.schemas.ipnft import IPNFTCreate, IPNFTResponse

router = APIRouter()

@router.post("/analyze", response_model=dict)
async def analyze_upload(
    file: UploadFile = File(...),
    db: Session = Depends(get_db)
):
    """
    Step 1: Analyze uploaded asset
    Returns AI-extracted metadata
    """
    try:
        # Read file
        contents = await file.read()

        # Analyze with AI
        analysis = await analyze_asset(contents, file.content_type)

        return {
            "success": True,
            "analysis": analysis
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/upload-ipfs", response_model=dict)
async def upload_asset(
    file: UploadFile = File(...),
    db: Session = Depends(get_db)
):
    """
    Step 2: Upload to IPFS
    """
    try:
        contents = await file.read()
        ipfs_cid = await upload_to_ipfs(contents, file.filename)

        return {
            "success": True,
            "ipfs_cid": ipfs_cid,
            "ipfs_url": f"ipfs://{ipfs_cid}"
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/mint", response_model=IPNFTResponse)
async def create_ipnft_record(
    ipnft_data: IPNFTCreate,
    db: Session = Depends(get_db)
):
    """
    Step 3: Create database record
    (Actual minting happens on frontend with smart contract)
    """
    try:
        # Create database record
        new_ipnft = IPNFT(
            token_id=ipnft_data.token_id,
            owner_id=ipnft_data.owner_id,
            asset_type=ipnft_data.asset_type,
            content_hash=ipnft_data.content_hash,
            perceptual_hash=ipnft_data.perceptual_hash,
            metadata_uri=ipnft_data.metadata_uri,
            ai_metadata=ipnft_data.ai_metadata,
            license_type=ipnft_data.license_type,
            royalty_percentage=ipnft_data.royalty_percentage
        )

        db.add(new_ipnft)
        db.commit()
        db.refresh(new_ipnft)

        return new_ipnft
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=str(e))
```

#### Week 4: AI Integration Foundation

**Day 1-3: AI Minting Agent**

**src/agents/minting_agent.py:**

```python
import os
import hashlib
import imagehash
from PIL import Image
from io import BytesIO
from openai import OpenAI

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

async def analyze_asset(file_bytes: bytes, content_type: str) -> dict:
    """
    Analyze uploaded asset and extract metadata
    """

    # Determine asset type
    asset_type = get_asset_type(content_type)

    if asset_type == "image":
        return await analyze_image(file_bytes)
    elif asset_type == "video":
        return await analyze_video(file_bytes)
    elif asset_type == "audio":
        return await analyze_audio(file_bytes)
    else:
        raise ValueError(f"Unsupported asset type: {asset_type}")

async def analyze_image(file_bytes: bytes) -> dict:
    """
    Extract metadata from image
    """
    # Generate hashes
    content_hash = hashlib.sha256(file_bytes).hexdigest()

    # Perceptual hash (for similarity detection)
    image = Image.open(BytesIO(file_bytes))
    phash = str(imagehash.phash(image))

    # AI analysis with GPT-4 Vision
    import base64
    base64_image = base64.b64encode(file_bytes).decode('utf-8')

    response = client.chat.completions.create(
        model="gpt-4o",
        messages=[
            {
                "role": "user",
                "content": [
                    {
                        "type": "text",
                        "text": """Analyze this image and extract:
1. Main subject/theme
2. Art style (e.g., photorealistic, anime, abstract)
3. Color palette (dominant colors)
4. Detected AI model (if any watermarks/signatures)
5. Likely generation prompt
6. Commercial viability score (0-100)
7. Potential copyright concerns

Return as JSON."""
                    },
                    {
                        "type": "image_url",
                        "image_url": {
                            "url": f"data:image/jpeg;base64,{base64_image}"
                        }
                    }
                ]
            }
        ],
        max_tokens=500,
        response_format={"type": "json_object"}
    )

    ai_analysis = response.choices[0].message.content

    # Get image dimensions and metadata
    width, height = image.size
    exif_data = extract_exif(image)

    return {
        "content_hash": content_hash,
        "perceptual_hash": phash,
        "asset_type": "image",
        "dimensions": {
            "width": width,
            "height": height
        },
        "file_size": len(file_bytes),
        "exif_data": exif_data,
        "ai_analysis": ai_analysis,
        "suggested_license": suggest_license_type(ai_analysis),
        "estimated_value": estimate_value(ai_analysis, width, height)
    }

def extract_exif(image: Image.Image) -> dict:
    """Extract EXIF metadata from image"""
    try:
        exif = image._getexif()
        if exif:
            # Extract relevant EXIF tags
            return {
                "software": exif.get(0x0131),  # Software tag
                "datetime": exif.get(0x0132),  # DateTime tag
                "artist": exif.get(0x013B),    # Artist tag
            }
    except:
        pass
    return {}

def suggest_license_type(ai_analysis: str) -> str:
    """Suggest appropriate license based on content"""
    # Simple rule-based system (can be improved with ML)
    analysis_lower = ai_analysis.lower()

    if "brand" in analysis_lower or "logo" in analysis_lower:
        return "exclusive"
    elif "commercial" in analysis_lower or "high quality" in analysis_lower:
        return "commercial"
    else:
        return "personal"

def estimate_value(ai_analysis: str, width: int, height: int) -> float:
    """Estimate asset value based on quality and dimensions"""
    base_value = 10.0  # Base price in USD

    # Quality multiplier from AI analysis
    try:
        import json
        analysis = json.loads(ai_analysis)
        quality_score = analysis.get("commercial_viability_score", 50)
        quality_multiplier = quality_score / 50  # 0.0 to 2.0
    except:
        quality_multiplier = 1.0

    # Resolution multiplier
    pixels = width * height
    if pixels > 4000000:  # 4K+
        resolution_multiplier = 3.0
    elif pixels > 2000000:  # 2K+
        resolution_multiplier = 2.0
    else:
        resolution_multiplier = 1.0

    return round(base_value * quality_multiplier * resolution_multiplier, 2)

def get_asset_type(content_type: str) -> str:
    """Determine asset type from MIME type"""
    if content_type.startswith("image/"):
        return "image"
    elif content_type.startswith("video/"):
        return "video"
    elif content_type.startswith("audio/"):
        return "audio"
    else:
        return "unknown"
```

**Day 4-5: IPFS Integration**

**src/services/ipfs_service.py:**

```python
import os
import requests
from pinata import Pinata

pinata = Pinata(
    api_key=os.getenv("PINATA_API_KEY"),
    api_secret=os.getenv("PINATA_API_SECRET")
)

async def upload_to_ipfs(file_bytes: bytes, filename: str) -> str:
    """
    Upload file to IPFS via Pinata
    Returns IPFS CID
    """
    try:
        # Upload to Pinata
        response = pinata.pin_file_to_ipfs(
            file_bytes,
            options={
                "pinataMetadata": {
                    "name": filename,
                    "keyvalues": {
                        "app": "dipnft",
                        "version": "1.0"
                    }
                },
                "pinataOptions": {
                    "cidVersion": 1
                }
            }
        )

        ipfs_hash = response['IpfsHash']

        # Pin to ensure persistence
        pinata.pin_by_hash(ipfs_hash)

        return ipfs_hash

    except Exception as e:
        raise Exception(f"IPFS upload failed: {str(e)}")

async def upload_metadata_to_ipfs(metadata: dict) -> str:
    """
    Upload JSON metadata to IPFS
    """
    import json
    metadata_json = json.dumps(metadata)

    response = pinata.pin_json_to_ipfs(metadata)
    return response['IpfsHash']

async def get_from_ipfs(cid: str) -> bytes:
    """
    Retrieve file from IPFS
    """
    gateway_url = os.getenv("PINATA_GATEWAY_URL", "https://gateway.pinata.cloud")
    response = requests.get(f"{gateway_url}/ipfs/{cid}")

    if response.status_code == 200:
        return response.content
    else:
        raise Exception(f"Failed to retrieve from IPFS: {response.status_code}")
```

**Day 6-7: Testing & Integration**

```bash
# Test the entire flow
python -m pytest tests/test_minting_flow.py -v

# Start development server
uvicorn src.main:app --reload --port 8000
```

---

## 🔐 Smart Contract Development

### Key Principles to Follow

**CRITICAL SECURITY RULES:**

1. **Never store sensitive data on-chain**

   - ❌ Don't: Store full prompts, personal info
   - ✅ Do: Store IPFS hashes, addresses only

2. **Always use SafeMath (built into Solidity 0.8+)**

   - Overflow/underflow protection automatic

3. **Implement Access Control**

   - Use OpenZeppelin's `Ownable`, `AccessControl`
   - Separate admin functions

4. **Guard against Reentrancy**

   - Use `ReentrancyGuard` for all payable functions
   - Follow Checks-Effects-Interactions pattern

5. **Gas Optimization**
   - Use `uint256` instead of smaller uints when possible
   - Pack storage variables efficiently
   - Avoid loops over dynamic arrays

### Contract Architecture

```
contracts/
├── core/
│   ├── DIPNFT.sol              # Main IP-NFT contract
│   ├── DIPNFTLicense.sol       # Licensing registry
│   └── DIPNFTRoyalty.sol       # Royalty distribution
├── interfaces/
│   ├── IDIPNFT.sol
│   └── IDIPNFTLicense.sol
├── libraries/
│   └── RoyaltyMath.sol         # Royalty calculations
└── utils/
    └── Pausable.sol            # Emergency pause
```

### Advanced Contract: Licensing System

**src/core/DIPNFTLicense.sol:**

```solidity
// SPDX-License-Identifier: MIT
pragma solidity ^0.8.25;

import "@openzeppelin/contracts/access/Ownable.sol";
import "@openzeppelin/contracts/security/ReentrancyGuard.sol";
import "@openzeppelin/contracts/security/Pausable.sol";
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

    constructor(address _dipnftContract) {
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
        licensePricing[tokenId][licenseType] = price;
    }

    /// @notice Purchase a license
    function purchaseLicense(
        uint256 tokenId,
        LicenseType licenseType,
        Duration duration
    ) external payable nonReentrant whenNotPaused {
        uint256 basePrice = licensePricing[tokenId][licenseType];
        require(basePrice > 0, "License not available");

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
        DIPNFT.IPMetadata memory metadata = dipnftContract.ipMetadata(tokenId);

        // Get royalty splits
        address[] memory collabs = metadata.collaborators;
        uint16[] memory splits = metadata.royaltySplits;

        // Distribute payments
        for (uint i = 0; i < collabs.length; i++) {
            uint256 share = (amount * splits[i]) / 10000;
            payable(collabs[i]).transfer(share);
        }
    }

    /// @notice Emergency pause
    function pause() external onlyOwner {
        _pause();
    }

    function unpause() external onlyOwner {
        _unpause();
    }
}
```

### Testing Strategy for Smart Contracts

**test/DIPNFTLicense.t.sol:**

```solidity
// SPDX-License-Identifier: MIT
pragma solidity ^0.8.25;

import "forge-std/Test.sol";
import "../src/core/DIPNFT.sol";
import "../src/core/DIPNFTLicense.sol";

contract DIPNFTLicenseTest is Test {
    DIPNFT public dipnft;
    DIPNFTLicense public license;

    address public creator = address(1);
    address public buyer = address(2);

    function setUp() public {
        dipnft = new DIPNFT();
        license = new DIPNFTLicense(address(dipnft));

        // Mint a test NFT
        vm.startPrank(creator);
        address[] memory collabs = new address[](1);
        collabs[0] = creator;
        uint16[] memory splits = new uint16[](1);
        splits[0] = 10000;

        dipnft.mintIPNFT(
            creator,
            "ipfs://test",
            "Qm...",
            "phash",
            collabs,
            splits
        );

        // Set license pricing
        license.setLicensePricing(
            1,
            DIPNFTLicense.LicenseType.COMMERCIAL,
            0.1 ether
        );
        vm.stopPrank();
    }

    function testPurchaseLicense() public {
        vm.deal(buyer, 1 ether);

        vm.prank(buyer);
        license.purchaseLicense{value: 0.1 ether}(
            1,
            DIPNFTLicense.LicenseType.COMMERCIAL,
            DIPNFTLicense.Duration.MONTH
        );

        bool hasLicense = license.hasActiveLicense(1, buyer);
        assertTrue(hasLicense);
    }

    function testLicenseExpiration() public {
        vm.deal(buyer, 1 ether);

        vm.prank(buyer);
        license.purchaseLicense{value: 0.1 ether}(
            1,
            DIPNFTLicense.LicenseType.COMMERCIAL,
            DIPNFTLicense.Duration.MONTH
        );

        // Fast forward 31 days
        vm.warp(block.timestamp + 31 days);

        bool hasLicense = license.hasActiveLicense(1, buyer);
        assertFalse(hasLicense);
    }

    function testRevokeLicense() public {
        vm.deal(buyer, 1 ether);

        vm.prank(buyer);
        license.purchaseLicense{value: 0.1 ether}(
            1,
            DIPNFTLicense.LicenseType.COMMERCIAL,
            DIPNFTLicense.Duration.MONTH
        );

        // Creator revokes license
        vm.prank(creator);
        license.revokeLicense(1, buyer);

        bool hasLicense = license.hasActiveLicense(1, buyer);
        assertFalse(hasLicense);
    }
}
```

**Run comprehensive tests:**

```bash
# Run all tests with gas report
forge test --gas-report

# Run specific test with verbosity
forge test --match-test testPurchaseLicense -vvvv

# Check test coverage
forge coverage

# Expected: >95% coverage before mainnet deployment
```

---

## 🎨 UI/UX Design Principles

### Design Philosophy

**Core Principles:**

1. **Clarity over cleverness** - Users should never be confused
2. **Speed is a feature** - Every action feels instant
3. **Progressive disclosure** - Show complexity only when needed
4. **Trust through transparency** - Always show what's happening

### Design System

**Color Palette (Tailwind Classes):**

```typescript
// theme/colors.ts
export const colors = {
  // Primary (Blue - trust, technology)
  primary: {
    50: "#eff6ff",
    100: "#dbeafe",
    500: "#3b82f6", // Main brand color
    600: "#2563eb",
    700: "#1d4ed8",
  },

  // Success (Green - verification, earnings)
  success: {
    50: "#f0fdf4",
    500: "#22c55e",
    600: "#16a34a",
  },

  // Warning (Yellow - alerts, pending)
  warning: {
    50: "#fefce8",
    500: "#eab308",
    600: "#ca8a04",
  },

  // Danger (Red - errors, disputes)
  danger: {
    50: "#fef2f2",
    500: "#ef4444",
    600: "#dc2626",
  },

  // Neutral (Gray - backgrounds, text)
  neutral: {
    50: "#f9fafb",
    100: "#f3f4f6",
    500: "#6b7280",
    900: "#111827",
  },
};
```

**Typography Scale:**

```css
/* globals.css */
:root {
  --font-display: "Cal Sans", "Inter", system-ui, sans-serif;
  --font-body: "Inter", system-ui, sans-serif;
  --font-mono: "JetBrains Mono", monospace;
}

.text-display-1 {
  font-size: 4.5rem;
  line-height: 1.1;
}
.text-display-2 {
  font-size: 3.75rem;
  line-height: 1.2;
}
.text-h1 {
  font-size: 3rem;
  line-height: 1.2;
}
.text-h2 {
  font-size: 2.25rem;
  line-height: 1.3;
}
.text-h3 {
  font-size: 1.875rem;
  line-height: 1.4;
}
.text-body {
  font-size: 1rem;
  line-height: 1.6;
}
.text-small {
  font-size: 0.875rem;
  line-height: 1.5;
}
```

### Component Library Structure

**Create reusable components with shadcn/ui:**

```bash
# Install all needed components
pnpm dlx shadcn-ui@latest add button card input label dialog \
  toast dropdown-menu tabs badge avatar skeleton progress \
  alert select slider switch textarea
```

**Custom components to build:**

**1. WalletConnectButton.tsx:**

```typescript
"use client";

import { ConnectButton } from "@rainbow-me/rainbowkit";
import { Button } from "@/components/ui/button";

export function WalletConnectButton() {
  return (
    <ConnectButton.Custom>
      {({
        account,
        chain,
        openAccountModal,
        openChainModal,
        openConnectModal,
        mounted,
      }) => {
        const ready = mounted;
        const connected = ready && account && chain;

        return (
          <div
            {...(!ready && {
              "aria-hidden": true,
              style: {
                opacity: 0,
                pointerEvents: "none",
                userSelect: "none",
              },
            })}
          >
            {(() => {
              if (!connected) {
                return (
                  <Button onClick={openConnectModal} size="lg">
                    Connect Wallet
                  </Button>
                );
              }

              if (chain.unsupported) {
                return (
                  <Button onClick={openChainModal} variant="destructive">
                    Wrong Network
                  </Button>
                );
              }

              return (
                <div className="flex gap-2">
                  <Button onClick={openChainModal} variant="outline" size="sm">
                    {chain.hasIcon && chain.iconUrl && (
                      <img
                        alt={chain.name ?? "Chain icon"}
                        src={chain.iconUrl}
                        className="w-4 h-4 mr-2"
                      />
                    )}
                    {chain.name}
                  </Button>

                  <Button onClick={openAccountModal} size="sm">
                    {account.displayName}
                  </Button>
                </div>
              );
            })()}
          </div>
        );
      }}
    </ConnectButton.Custom>
  );
}
```

**2. FileUpload.tsx (Drag & Drop):**

```typescript
"use client";

import { useCallback, useState } from "react";
import { useDropzone } from "react-dropzone";
import { Upload, File, X } from "lucide-react";
import { cn } from "@/lib/utils";

interface FileUploadProps {
  onFileSelect: (file: File) => void;
  acceptedTypes?: string[];
  maxSize?: number; // in MB
}

export function FileUpload({
  onFileSelect,
  acceptedTypes = ["image/*", "video/*", "audio/*"],
  maxSize = 100,
}: FileUploadProps) {
  const [file, setFile] = useState<File | null>(null);
  const [preview, setPreview] = useState<string | null>(null);

  const onDrop = useCallback(
    (acceptedFiles: File[]) => {
      const selectedFile = acceptedFiles[0];
      if (selectedFile) {
        setFile(selectedFile);
        onFileSelect(selectedFile);

        // Generate preview for images
        if (selectedFile.type.startsWith("image/")) {
          const reader = new FileReader();
          reader.onload = () => {
            setPreview(reader.result as string);
          };
          reader.readAsDataURL(selectedFile);
        }
      }
    },
    [onFileSelect]
  );

  const { getRootProps, getInputProps, isDragActive } = useDropzone({
    onDrop,
    accept: acceptedTypes.reduce((acc, type) => ({ ...acc, [type]: [] }), {}),
    maxSize: maxSize * 1024 * 1024,
    multiple: false,
  });

  const removeFile = () => {
    setFile(null);
    setPreview(null);
  };

  return (
    <div>
      {!file ? (
        <div
          {...getRootProps()}
          className={cn(
            "border-2 border-dashed rounded-lg p-12 text-center cursor-pointer transition-colors",
            isDragActive
              ? "border-blue-500 bg-blue-50"
              : "border-gray-300 hover:border-gray-400"
          )}
        >
          <input {...getInputProps()} />
          <Upload className="w-12 h-12 mx-auto mb-4 text-gray-400" />
          <p className="text-lg font-medium mb-2">
            {isDragActive
              ? "Drop your file here"
              : "Drag & drop your file here"}
          </p>
          <p className="text-sm text-gray-500">
            or click to browse (max {maxSize}MB)
          </p>
        </div>
      ) : (
        <div className="border rounded-lg p-4">
          {preview ? (
            <div className="relative">
              <img
                src={preview}
                alt="Preview"
                className="w-full h-64 object-contain rounded"
              />
              <button
                onClick={removeFile}
                className="absolute top-2 right-2 p-1 bg-red-500 text-white rounded-full hover:bg-red-600"
              >
                <X className="w-4 h-4" />
              </button>
            </div>
          ) : (
            <div className="flex items-center justify-between">
              <div className="flex items-center gap-3">
                <File className="w-8 h-8 text-blue-500" />
                <div>
                  <p className="font-medium">{file.name}</p>
                  <p className="text-sm text-gray-500">
                    {(file.size / 1024 / 1024).toFixed(2)} MB
                  </p>
                </div>
              </div>
              <button
                onClick={removeFile}
                className="p-2 hover:bg-gray-100 rounded"
              >
                <X className="w-5 h-5" />
              </button>
            </div>
          )}
        </div>
      )}
    </div>
  );
}
```

**3. LoadingState.tsx (Skeleton UI):**

```typescript
import { Skeleton } from "@/components/ui/skeleton";

export function IPNFTCardSkeleton() {
  return (
    <div className="border rounded-lg p-4 space-y-4">
      <Skeleton className="w-full h-48" />
      <Skeleton className="h-6 w-3/4" />
      <Skeleton className="h-4 w-1/2" />
      <div className="flex gap-2">
        <Skeleton className="h-8 w-20" />
        <Skeleton className="h-8 w-20" />
      </div>
    </div>
  );
}

export function DashboardSkeleton() {
  return (
    <div className="space-y-6">
      <div className="grid grid-cols-1 md:grid-cols-4 gap-4">
        {[...Array(4)].map((_, i) => (
          <Skeleton key={i} className="h-24 rounded-lg" />
        ))}
      </div>
      <Skeleton className="h-64 rounded-lg" />
      <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
        {[...Array(6)].map((_, i) => (
          <IPNFTCardSkeleton key={i} />
        ))}
      </div>
    </div>
  );
}
```

### Animation Guidelines

**Use Framer Motion for micro-interactions:**

```bash
pnpm add framer-motion
```

```typescript
// components/AnimatedCard.tsx
"use client";

import { motion } from "framer-motion";
import { ReactNode } from "react";

export function AnimatedCard({ children }: { children: ReactNode }) {
  return (
    <motion.div
      initial={{ opacity: 0, y: 20 }}
      animate={{ opacity: 1, y: 0 }}
      transition={{ duration: 0.3 }}
      whileHover={{ scale: 1.02 }}
      className="transition-shadow hover:shadow-lg"
    >
      {children}
    </motion.div>
  );
}
```

**Key Animation Principles:**

- Page transitions: 300ms duration
- Hover effects: 150ms duration
- Loading states: Use skeletons (not spinners)
- Success states: Green checkmark animation (500ms)
- Error states: Shake animation (400ms)

---

## 💳 Payment Integration Strategy

### Dual Payment System: Razorpay + Stripe

**Why Both?**

```yaml
Razorpay:
  - Primary for Indian users (98% of market)
  - Supports UPI, Cards, NetBanking
  - Lower fees (2% vs Stripe's 2.9%)
  - Better INR conversion rates
  - KYC compliant in India

Stripe:
  - Global standard for international users
  - Better fraud detection
  - Crypto integration (Stripe Connect)
  - Trusted by US/EU customers
  - Required for YC funding conversations
```

**Implementation Strategy:**

```typescript
// lib/payment.ts
export type PaymentProvider = "razorpay" | "stripe" | "crypto";

export function getPaymentProvider(userCountry: string): PaymentProvider {
  // Auto-detect based on user location
  if (userCountry === "IN") return "razorpay";
  if (userCountry === "US" || userCountry === "EU") return "stripe";
  return "crypto"; // Fallback
}

// User can override in settings
export function PaymentMethodSelector() {
  return (
    <div className="space-y-4">
      <h3>Preferred Payment Method</h3>
      <RadioGroup>
        <option value="razorpay">🇮🇳 Razorpay (UPI, Cards)</option>
        <option value="stripe">💳 Stripe (International Cards)</option>
        <option value="crypto">🪙 Crypto (ETH, USDC)</option>
      </RadioGroup>
    </div>
  );
}
```

**Backend Integration:**

```python
# src/services/payment_service.py

class PaymentService:
    def __init__(self):
        self.razorpay = razorpay.Client(
            auth=(settings.RAZORPAY_KEY_ID, settings.RAZORPAY_SECRET)
        )
        self.stripe = stripe
        stripe.api_key = settings.STRIPE_SECRET_KEY

    def create_checkout_session(
        self,
        amount: float,
        currency: str,
        provider: str,
        metadata: dict
    ):
        if provider == 'razorpay':
            return self._create_razorpay_order(amount, currency, metadata)
        elif provider == 'stripe':
            return self._create_stripe_session(amount, currency, metadata)
        else:
            raise ValueError("Invalid provider")

    def _create_razorpay_order(self, amount, currency, metadata):
        order = self.razorpay.order.create({
            "amount": int(amount * 100),  # Convert to paise
            "currency": currency,
            "receipt": f"dipnft_{metadata['user_id']}",
            "notes": metadata
        })
        return order

    def _create_stripe_session(self, amount, currency, metadata):
        session = stripe.checkout.Session.create(
            payment_method_types=['card'],
            line_items=[{
                'price_data': {
                    'currency': currency,
                    'product_data': {
                        'name': metadata['product_name'],
                    },
                    'unit_amount': int(amount * 100),
                },
                'quantity': 1,
            }],
            mode='payment',
            success_url=settings.FRONTEND_URL + '/success',
            cancel_url=settings.FRONTEND_URL + '/cancel',
            metadata=metadata
        )
        return session
```

**Environment Variables Needed:**

```bash
# Razorpay (India)
RAZORPAY_KEY_ID=rzp_test_...
RAZORPAY_KEY_SECRET=...
RAZORPAY_WEBHOOK_SECRET=...

# Stripe (Global)
STRIPE_SECRET_KEY=sk_test_...
STRIPE_PUBLISHABLE_KEY=pk_test_...
STRIPE_WEBHOOK_SECRET=whsec_...

# Crypto (Web3)
TREASURY_WALLET_ADDRESS=0x...
USDC_CONTRACT_ADDRESS=0x...
```

---

## 🔍 AI/ML Integration Deep Dive

### Phase 1: Using Pre-trained Models (Weeks 1-8)

**DO NOT train your own models initially.** Use APIs:

```python
# src/agents/vision_agent.py

class VisionAgent:
    """Handles all computer vision tasks"""

    def __init__(self):
        self.openai = OpenAI()
        self.clip_model = load_clip_model()  # From Replicate API

    async def analyze_image(self, image_bytes: bytes):
        """Full image analysis pipeline"""
        results = {
            "metadata": await self._extract_metadata(image_bytes),
            "similarity_hash": await self._generate_phash(image_bytes),
            "embedding": await self._generate_clip_embedding(image_bytes),
            "watermark": await self._add_invisible_watermark(image_bytes)
        }
        return results

    async def find_similar_images(self, embedding: list, threshold=0.92):
        """Search for similar images using vector DB"""
        # Query Pinecone for similar embeddings
        results = pinecone_index.query(
            vector=embedding,
            top_k=10,
            include_metadata=True
        )
        return [r for r in results if r.score > threshold]
```

### Phase 2: Usage Monitoring Agent (Weeks 9-12)

**Architecture:**

```
User uploads image → Generate embedding → Store in Pinecone
                                        ↓
Daily Cron Job → Scrape web → Compare embeddings → Alert user
```

**Scraping Strategy:**

```python
# src/agents/monitoring_agent.py

class MonitoringAgent:
    """Scans web for unauthorized usage"""

    SOURCES = [
        GoogleImageSearch,
        TinEyeAPI,
        BingVisualSearch,
        RedditImageScraper,
        TwitterImageScraper
    ]

    async def scan_for_usage(self, ipnft_id: int):
        """Daily scan for each IP-NFT"""
        ipnft = get_ipnft_from_db(ipnft_id)

        # Get original image embedding
        original_embedding = ipnft.clip_embedding

        # Search across sources
        for source in self.SOURCES:
            matches = await source.reverse_image_search(
                perceptual_hash=ipnft.perceptual_hash
            )

            for match in matches:
                # Check if user has license
                has_license = check_license_db(ipnft_id, match.url)

                if not has_license:
                    # Create alert
                    create_usage_alert(
                        ipnft_id=ipnft_id,
                        found_url=match.url,
                        similarity_score=match.score
                    )

                    # Notify user
                    send_email_alert(ipnft.owner_email, match)
```

**Rate Limiting Strategy:**

```yaml
Free Tier (3 IP-NFTs):
  - Scan frequency: Weekly
  - Sources: Google Images only

Indie Tier ($29/mo, 50 IP-NFTs):
  - Scan frequency: Daily
  - Sources: Google + TinEye

Pro Tier ($99/mo, Unlimited):
  - Scan frequency: Every 6 hours
  - Sources: All 5 sources
  - Priority queue
```

---

## 🧪 Testing Strategy

### Test Pyramid

```
        /\
       /  \  E2E Tests (10%)
      /____\
     /      \  Integration Tests (30%)
    /________\
   /          \  Unit Tests (60%)
  /__________\
```

### Critical Test Cases

**Smart Contracts (100% coverage required):**

```bash
# Must test:
- Minting with valid/invalid data
- Transfer restrictions
- Royalty distribution accuracy
- Reentrancy attacks
- Access control
- Gas optimization (<200K per mint)
- Pause/unpause mechanism
```

**Backend API:**

```python
# tests/test_mint_flow.py
def test_complete_mint_flow():
    # 1. Upload image
    response = client.post("/api/mint/analyze", files={"file": image})
    assert response.status_code == 200

    # 2. Upload to IPFS
    ipfs_response = client.post("/api/mint/upload-ipfs", ...)
    assert "ipfs_cid" in ipfs_response.json()

    # 3. Create DB record
    mint_response = client.post("/api/mint", json={...})
    assert mint_response.json()["id"] > 0
```

**Frontend E2E (Playwright):**

```typescript
// tests/e2e/mint.spec.ts
test("complete minting flow", async ({ page }) => {
  // Connect wallet
  await page.goto("/mint");
  await page.click("text=Connect Wallet");
  // ... wallet connection simulation

  // Upload file
  await page.setInputFiles('input[type="file"]', "test-image.png");
  await expect(page.locator("text=Analyzing")).toBeVisible();

  // Set terms
  await page.click("text=Next");
  await page.selectOption('select[name="license"]', "commercial");

  // Mint
  await page.click("text=Mint IP-NFT");
  await expect(page.locator("text=Success")).toBeVisible({ timeout: 60000 });
});
```

### Performance Benchmarks

```yaml
Page Load Times:
  Landing: <1.5s (LCP)
  Dashboard: <2s
  Mint flow: <3s

API Response Times:
  GET /api/ipnft: <200ms
  POST /api/mint/analyze: <5s
  POST /api/mint: <1s

Smart Contract Gas Costs:
  Mint IP-NFT: <150K gas
  Purchase license: <100K gas
  Transfer: <80K gas
```

---

## 🚀 Deployment Strategy

### Infrastructure Overview

```
                    [Cloudflare CDN]
                           |
                    [Vercel - Frontend]
                           |
                    [API Gateway]
                      /        \
            [Railway]            [Alchemy/QuickNode]
          /    |    \                    |
   [FastAPI] [Redis] [BullMQ]     [Smart Contracts]
        |                              on Base L2
   [Supabase]
   PostgreSQL
```

### Deployment Checklist

**Pre-Launch (Week Before):**

- [ ] All tests passing (100% critical paths)
- [ ] Smart contracts audited (Trail of Bits or OpenZeppelin)
- [ ] Bug bounty program announced ($10K pool)
- [ ] Load testing completed (1000 concurrent users)
- [ ] Monitoring setup (Sentry, PostHog, Datadog)
- [ ] Backup strategy tested (daily automated backups)
- [ ] Security scan (OWASP checklist)
- [ ] Legal docs reviewed by lawyer
- [ ] Customer support email setup (support@dipnft.xyz)
- [ ] Social media accounts created

**Launch Day:**

```bash
# 1. Deploy smart contracts to mainnet
cd apps/contracts
forge script script/Deploy.s.sol:DeployDIPNFT \
  --rpc-url $BASE_MAINNET_RPC \
  --broadcast \
  --verify \
  --ledger  # Use hardware wallet for security

# 2. Verify contracts on Basescan
forge verify-contract <CONTRACT_ADDRESS> DIPNFT \
  --chain base \
  --watch

# 3. Deploy backend
git push railway main

# 4. Deploy frontend
git push vercel main

# 5. Update DNS (Cloudflare)
# Point dipnft.xyz → Vercel

# 6. Enable monitoring
# Turn on Sentry error tracking
# Enable PostHog analytics
# Setup uptime monitoring (Better Uptime)
```

**Post-Launch (First 24 Hours):**

- [ ] Monitor error rates (should be <0.1%)
- [ ] Watch transaction success rate (>99%)
- [ ] Track user flow in PostHog
- [ ] Respond to support emails within 1 hour
- [ ] Post launch announcement on Twitter
- [ ] Share on ProductHunt
- [ ] Monitor smart contract events

### Rollback Plan

**If critical bug found:**

```bash
# 1. Pause smart contracts
cast send <CONTRACT_ADDRESS> "pause()" \
  --rpc-url $BASE_RPC \
  --private-key $ADMIN_KEY

# 2. Rollback frontend
vercel rollback

# 3. Rollback backend
railway rollback

# 4. Post status update
# "We're experiencing technical issues. All funds are safe. ETA: 2 hours"
```

---

## 🔐 Security Best Practices

### Critical Security Checklist

**Smart Contracts:**

- [ ] All functions have access control
- [ ] ReentrancyGuard on all payable functions
- [ ] No floating pragma versions
- [ ] All external calls use try/catch
- [ ] Events emitted for all state changes
- [ ] Emergency pause mechanism
- [ ] Timelocks on critical operations
- [ ] Multi-sig for admin operations (3/5)

**Backend:**

- [ ] All user inputs sanitized (SQL injection prevention)
- [ ] Rate limiting on all endpoints (100 req/min)
- [ ] CORS properly configured
- [ ] JWT tokens expire in 1 hour
- [ ] Passwords hashed with bcrypt (12 rounds)
- [ ] API keys stored in environment variables (never in code)
- [ ] Database backups encrypted
- [ ] Secrets rotation every 90 days

**Frontend:**

- [ ] XSS prevention (DOMPurify for user content)
- [ ] CSRF tokens on all forms
- [ ] HTTPS enforced everywhere
- [ ] Content Security Policy headers
- [ ] No sensitive data in localStorage
- [ ] Wallet signatures verified server-side

**Monitoring:**

- [ ] Failed login attempts tracked (lock after 5 attempts)
- [ ] Unusual transaction patterns detected
- [ ] Smart contract events monitored (Discord alerts)
- [ ] Error rate spikes trigger alerts

---

## 📊 Key Metrics to Track

### Product Metrics (PostHog)

```typescript
// Track these events:
trackEvent("ipnft_minted", {
  asset_type: "image",
  license_type: "commercial",
  royalty_percentage: 5,
  user_tier: "pro",
});

trackEvent("license_purchased", {
  ipnft_id: 123,
  license_type: "commercial",
  duration: "month",
  price_usd: 50,
});

trackEvent("usage_alert_created", {
  ipnft_id: 123,
  similarity_score: 0.95,
  source: "google_images",
});
```

**KPIs Dashboard:**

```yaml
User Acquisition:
  - Daily signups
  - Activation rate (% who mint first NFT)
  - Referral source

Engagement:
  - DAU/MAU ratio (target: >20%)
  - Avg NFTs per user (target: >3)
  - Time to first mint (target: <5 min)

Revenue:
  - MRR growth (target: +20% MoM)
  - ARPU (average revenue per user)
  - Churn rate (target: <5% monthly)
  - GMV (gross marketplace volume)

Technical:
  - API uptime (target: 99.9%)
  - Smart contract success rate (target: 99.9%)
  - Page load time (target: <2s)
  - Error rate (target: <0.1%)
```

---

## 🛠️ Essential Integrations

### Must-Have Integrations (MVP)

| Service        | Purpose             | Setup Time | Priority     |
| -------------- | ------------------- | ---------- | ------------ |
| **OpenAI API** | AI analysis, GPT-4V | 10 min     | 🔴 Critical  |
| **Alchemy**    | Ethereum RPC        | 15 min     | 🔴 Critical  |
| **Pinata**     | IPFS storage        | 20 min     | 🔴 Critical  |
| **Razorpay**   | India payments      | 2 hours    | 🔴 Critical  |
| **Stripe**     | Global payments     | 2 hours    | 🟡 Important |
| **Supabase**   | Database            | 30 min     | 🔴 Critical  |
| **Vercel**     | Frontend hosting    | 15 min     | 🔴 Critical  |
| **Railway**    | Backend hosting     | 30 min     | 🔴 Critical  |
| **Sentry**     | Error tracking      | 20 min     | 🟡 Important |
| **PostHog**    | Analytics           | 30 min     | 🟡 Important |
| **Resend**     | Transactional email | 15 min     | 🟡 Important |

### Nice-to-Have Integrations (Post-MVP)

- **Discord** - Community & support
- **Telegram** - Alerts & notifications
- **Twitter API** - Social monitoring
- **Zapier** - Workflow automation
- **Intercom** - Customer support chat
- **Cloudflare R2** - Cheaper file storage
- **Replicate** - More AI models

---

## ⚠️ Common Pitfalls & How to Avoid Them

### Technical Pitfalls

**1. Smart Contract Bugs**

```
❌ Problem: Deploy buggy contract, lose user funds
✅ Solution:
   - Write tests FIRST (TDD)
   - Get audit before mainnet
   - Start with testnet, 100 users minimum
   - Use OpenZeppelin libraries (battle-tested)
```

**2. IPFS Data Loss**

```
❌ Problem: Files unpinned, metadata lost forever
✅ Solution:
   - Use Pinata (reliable pinning service)
   - Backup to S3/Arweave (redundancy)
   - Monitor pin status daily
```

**3. AI Model Inaccuracy**

```
❌ Problem: False positives in usage detection
✅ Solution:
   - Require manual approval for first 100 alerts
   - Set high similarity threshold (>95%)
   - Allow users to dispute
```

**4. Gas Cost Explosion**

```
❌ Problem: Users refuse to mint ($50 gas fees)
✅ Solution:
   - Deploy on Base L2 (99% cheaper)
   - Batch operations where possible
   - Offer gasless minting (meta-transactions)
```

### Business Pitfalls

**1. Building Without Validation**

```
❌ Problem: 6 months coding, 0 users
✅ Solution:
   - Ship MVP in 12 weeks
   - Get 10 paying users BEFORE building agents
   - Talk to 50 creators about pain points
```

**2. Legal Landmines**

```
❌ Problem: Sued for IP infringement
✅ Solution:
   - Hire lawyer ($2K upfront, worth it)
   - Clear ToS: "We're a tool, not legal advice"
   - DMCA takedown process ready
   - User agreement checkbox before minting
```

**3. Customer Acquisition Failure**

```
❌ Problem: Great product, no users
✅ Solution:
   - Build in public (tweet daily progress)
   - Give 100 free mints to influencers
   - Partner with AI art communities
   - SEO content (blog about IP protection)
```

---

## 📚 Learning Resources

### Must-Read Before Building

**Smart Contracts:**

- [ ] Solidity Docs (official)
- [ ] CryptoZombies (interactive tutorial)
- [ ] Solidity by Example
- [ ] OpenZeppelin docs

**Web3 Frontend:**

- [ ] Wagmi documentation
- [ ] RainbowKit quickstart
- [ ] Viem (TypeScript Web3 library)

**AI/ML:**

- [ ] OpenAI API docs
- [ ] CLIP paper (understand similarity search)
- [ ] FastAI course (Practical Deep Learning)

**Business/Legal:**

- [ ] Y Combinator Startup School (free)
- [ ] "Zero to One" by Peter Thiel
- [ ] Copyright basics (US Copyright Office)

---

## 🎯 Success Milestones

### Month 1: Foundation

- [ ] All accounts created
- [ ] Smart contract deployed to testnet
- [ ] Basic minting UI working
- [ ] 10 test NFTs minted

### Month 2: Core Features

- [ ] AI analysis working
- [ ] IPFS storage integrated
- [ ] Database schema complete
- [ ] 50 testnet mints

### Month 3: MVP Launch

- [ ] Deploy to mainnet
- [ ] Launch landing page
- [ ] 100 real users
- [ ] 500 NFTs minted
- [ ] $500 revenue

### Month 6: Product-Market Fit

- [ ] Usage monitoring working
- [ ] Marketplace live
- [ ] 1000 users
- [ ] 5000 NFTs
- [ ] $3K MRR

### Month 12: Scale

- [ ] 10,000 users
- [ ] 50,000 NFTs
- [ ] $30K MRR
- [ ] Raise seed round ($500K)

---

## 🔄 Maintenance & Updates

### Weekly Tasks

- [ ] Review error logs (Sentry)
- [ ] Check smart contract events
- [ ] Monitor API performance
- [ ] Respond to support emails
- [ ] Post product updates

### Monthly Tasks

- [ ] Database optimization
- [ ] Security audit
- [ ] Dependency updates
- [ ] User feedback review
- [ ] Financial reporting

### Quarterly Tasks

- [ ] Major feature releases
- [ ] Smart contract upgrades (via proxy)
- [ ] Marketing campaigns
- [ ] Team retrospective

---

## 🚨 Emergency Procedures

### If Smart Contract Exploited

```bash
# 1. PAUSE IMMEDIATELY (within 5 minutes)
cast send <CONTRACT> "pause()" --private-key $ADMIN_KEY

# 2. Notify users (within 15 minutes)
# Post on Twitter, Discord, website banner

# 3. Assess damage
# Check all transactions in last 24 hours

# 4. Contact security firms
# Trail of Bits, OpenZeppelin, Dedaub

# 5. Plan fix
# Deploy new contract with fix
# Migrate user data
```

### If Database Compromised

```bash
# 1. Take offline immediately
# 2. Restore from latest backup
# 3. Change all credentials
# 4. Audit access logs
# 5. Notify affected users (GDPR requirement)
```

---

## 📝 Final Pre-Launch Checklist

### Legal

- [ ] Company incorporated
- [ ] Terms of Service live
- [ ] Privacy Policy live
- [ ] DMCA policy ready
- [ ] Business insurance purchased

### Technical

- [ ] All tests passing
- [ ] Smart contracts audited
- [ ] Production database setup
- [ ] Monitoring configured
- [ ] Backups automated
- [ ] SSL certificates installed

### Business

- [ ] Bank account opened
- [ ] Payment processors integrated
- [ ] Support email configured
- [ ] Social media accounts active
- [ ] Launch announcement drafted

### Marketing

- [ ] Landing page live
- [ ] Demo video created
- [ ] Press kit ready
- [ ] ProductHunt submission scheduled
- [ ] Email list setup (Resend)

---

## 🎓 Key Takeaways

### Development Principles

1. **Ship Fast, Iterate Faster**

   - MVP in 12 weeks, not 12 months
   - Launch with 80% quality, improve weekly

2. **Security First, Always**

   - One bug can kill entire project
   - Audit smart contracts before mainnet
   - Never compromise on security

3. **User Feedback is Gold**

   - Talk to 100 users before scaling
   - Fix top 3 complaints each week
   - Don't build features users don't want

4. **Technical Debt is OK (Early)**

   - Focus on product-market fit first
   - Refactor after you have revenue
   - Don't over-engineer MVP

5. **Build in Public**
   - Tweet daily progress
   - Share revenue numbers
   - Attract collaborators & investors

---

## 🤝 Getting Help

### When You're Stuck

**Smart Contracts:**

- OpenZeppelin Discord
- Stack Exchange (Ethereum)
- r/ethdev subreddit

**Web3 Frontend:**

- Wagmi GitHub Discussions
- RainbowKit Discord

**AI/ML:**

- OpenAI Community Forum
- Hugging Face Discord

**General Startup:**

- Indie Hackers
- Y Combinator Startup School
- Twitter (Web3 community)

### Finding Co-Founders

- ETHGlobal hackathons
- BuildSpace community
- YC Co-Founder matching
- Twitter DMs (seriously)

---

## 🎬 Conclusion

**This is your blueprint.** Follow it step-by-step, and in 10 months you'll have:

✅ A production-ready D-IP-NFT platform  
✅ 1000+ users protecting their content  
✅ $10K+ MRR  
✅ Deep knowledge of Web3 + AI  
✅ A portfolio project that stands out

**Remember:**

- Speed beats perfection
- Users beat features
- Revenue beats funding (initially)
- Learning beats knowing

**Now go build something that protects the future of creativity.** 🛡️

---

**Questions? Updates?**
Keep this document as your north star. Update it weekly with:

- What worked / didn't work
- New learnings
- Revised timelines
- Changed assumptions

**Good luck, founder. You've got this.** 🚀
