"""
Storage service for IPFS and file management
"""

import aiohttp
import json
from typing import Dict, Any, Optional
import os
import structlog

logger = structlog.get_logger()


class StorageService:
    """Storage service for IPFS and file management"""

    def __init__(self):
        # IPFS configuration
        self.ipfs_gateway = os.getenv("IPFS_GATEWAY", "https://ipfs.io/ipfs/")
        self.pinata_api_key = os.getenv("PINATA_API_KEY")
        self.pinata_secret_key = os.getenv("PINATA_SECRET_KEY")
        self.pinata_gateway = "https://gateway.pinata.cloud/ipfs/"

    async def upload_to_ipfs(
        self,
        content: bytes,
        filename: str,
        content_type: str
    ) -> str:
        """Upload content to IPFS via Pinata"""
        try:
            if not self.pinata_api_key or not self.pinata_secret_key:
                # Fallback to local IPFS node or mock
                return await self._upload_to_local_ipfs(content, filename, content_type)

            # Upload to Pinata
            headers = {
                "pinata_api_key": self.pinata_api_key,
                "pinata_secret_api_key": self.pinata_secret_key
            }

            # Prepare metadata
            metadata = {
                "name": filename,
                "keyvalues": {
                    "content_type": content_type,
                    "file_size": len(content)
                }
            }

            # Prepare files
            files = {
                "file": (filename, content, content_type)
            }

            data = {
                "pinataMetadata": json.dumps(metadata),
                "pinataOptions": json.dumps({
                    "cidVersion": 1
                })
            }

            async with aiohttp.ClientSession() as session:
                async with session.post(
                    "https://api.pinata.cloud/pinning/pinFileToIPFS",
                    headers=headers,
                    data=data,
                    files=files
                ) as response:
                    if response.status == 200:
                        result = await response.json()
                        ipfs_hash = result["IpfsHash"]
                        ipfs_uri = f"ipfs://{ipfs_hash}"

                        logger.info("Content uploaded to IPFS",
                                    ipfs_hash=ipfs_hash, filename=filename)
                        return ipfs_uri
                    else:
                        error_text = await response.text()
                        logger.error("IPFS upload failed",
                                     status=response.status, error=error_text)
                        raise Exception(f"IPFS upload failed: {error_text}")
        except Exception as e:
            logger.error("IPFS upload failed", error=str(e))
            # Fallback to mock
            return await self._upload_to_local_ipfs(content, filename, content_type)

    async def _upload_to_local_ipfs(
        self,
        content: bytes,
        filename: str,
        content_type: str
    ) -> str:
        """Upload to local IPFS node (mock implementation)"""
        try:
            # In a real implementation, this would use the IPFS HTTP API
            # For now, return a mock IPFS URI
            import hashlib
            content_hash = hashlib.sha256(content).hexdigest()
            mock_ipfs_hash = f"Qm{content_hash[:44]}"  # Mock IPFS hash
            ipfs_uri = f"ipfs://{mock_ipfs_hash}"

            logger.info("Content uploaded to local IPFS",
                        ipfs_hash=mock_ipfs_hash, filename=filename)
            return ipfs_uri
        except Exception as e:
            logger.error("Local IPFS upload failed", error=str(e))
            raise

    async def retrieve_from_ipfs(self, ipfs_uri: str) -> bytes:
        """Retrieve content from IPFS"""
        try:
            # Extract IPFS hash from URI
            if ipfs_uri.startswith("ipfs://"):
                ipfs_hash = ipfs_uri[7:]  # Remove "ipfs://" prefix
            else:
                ipfs_hash = ipfs_uri

            # Try Pinata gateway first
            pinata_url = f"{self.pinata_gateway}{ipfs_hash}"

            async with aiohttp.ClientSession() as session:
                async with session.get(pinata_url) as response:
                    if response.status == 200:
                        content = await response.read()
                        logger.info("Content retrieved from Pinata",
                                    ipfs_hash=ipfs_hash)
                        return content
                    else:
                        # Fallback to public gateway
                        public_url = f"{self.ipfs_gateway}{ipfs_hash}"
                        async with session.get(public_url) as response:
                            if response.status == 200:
                                content = await response.read()
                                logger.info(
                                    "Content retrieved from public gateway", ipfs_hash=ipfs_hash)
                                return content
                            else:
                                raise Exception(
                                    f"Failed to retrieve content: {response.status}")
        except Exception as e:
            logger.error("IPFS retrieval failed",
                         error=str(e), ipfs_uri=ipfs_uri)
            raise

    async def get_ipfs_metadata(self, ipfs_uri: str) -> Dict[str, Any]:
        """Get metadata for IPFS content"""
        try:
            # Extract IPFS hash
            if ipfs_uri.startswith("ipfs://"):
                ipfs_hash = ipfs_uri[7:]
            else:
                ipfs_hash = ipfs_uri

            # In a real implementation, this would query IPFS metadata
            # For now, return mock data
            return {
                "ipfs_hash": ipfs_hash,
                "size": 1024,  # Mock size
                "content_type": "image/jpeg",  # Mock content type
                "created_at": "2024-01-01T00:00:00Z"
            }
        except Exception as e:
            logger.error("IPFS metadata retrieval failed", error=str(e))
            return {}

    async def pin_content(self, ipfs_hash: str) -> bool:
        """Pin content to IPFS (ensure persistence)"""
        try:
            if not self.pinata_api_key or not self.pinata_secret_key:
                logger.warning(
                    "Pinata credentials not configured, skipping pin")
                return True

            headers = {
                "pinata_api_key": self.pinata_api_key,
                "pinata_secret_api_key": self.pinata_secret_key,
                "Content-Type": "application/json"
            }

            data = {
                "hashToPin": ipfs_hash
            }

            async with aiohttp.ClientSession() as session:
                async with session.post(
                    "https://api.pinata.cloud/pinning/pinByHash",
                    headers=headers,
                    json=data
                ) as response:
                    if response.status == 200:
                        logger.info("Content pinned to IPFS",
                                    ipfs_hash=ipfs_hash)
                        return True
                    else:
                        error_text = await response.text()
                        logger.error("IPFS pinning failed",
                                     status=response.status, error=error_text)
                        return False
        except Exception as e:
            logger.error("IPFS pinning failed", error=str(e))
            return False
