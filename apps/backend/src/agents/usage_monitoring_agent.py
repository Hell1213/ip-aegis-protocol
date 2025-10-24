"""
Usage Monitoring Agent - Automated detection of unauthorized content usage
"""

import asyncio
import aiohttp
import hashlib
import imagehash
from PIL import Image
import io
import json
from typing import Dict, Any, List, Optional
import structlog
from datetime import datetime, timedelta
import re
from urllib.parse import urlparse, urljoin

logger = structlog.get_logger()


class UsageMonitoringAgent:
    """AI agent for monitoring IP-NFT usage across the web"""

    def __init__(self):
        self.session = None
        self.monitoring_cache = {}
        self.detection_threshold = 0.8
        self.max_concurrent_requests = 10

    async def start_monitoring(
        self,
        ipnft_id: int,
        content_hash: str,
        perceptual_hash: str,
        search_urls: List[str],
        monitoring_config: Dict[str, Any] = None
    ) -> Dict[str, Any]:
        """Start monitoring an IP-NFT for unauthorized usage"""
        try:
            logger.info("Starting usage monitoring", ipnft_id=ipnft_id)

            # Initialize HTTP session
            if not self.session:
                self.session = aiohttp.ClientSession(
                    timeout=aiohttp.ClientTimeout(total=30),
                    headers={
                        'User-Agent': 'Mozilla/5.0 (compatible; D-IP-NFT-Bot/1.0)'
                    }
                )

            # Configure monitoring
            config = monitoring_config or {
                "detection_methods": ["perceptual_hash", "ai_vision", "content_similarity"],
                "search_depth": 3,
                "check_frequency": "daily",
                "alert_threshold": 0.8
            }

            # Start monitoring tasks
            tasks = []
            for url in search_urls:
                task = asyncio.create_task(
                    self._monitor_url(
                        url, ipnft_id, content_hash, perceptual_hash, config)
                )
                tasks.append(task)

            # Wait for all monitoring tasks to complete
            results = await asyncio.gather(*tasks, return_exceptions=True)

            # Process results
            detections = []
            for result in results:
                if isinstance(result, dict) and result.get("detections"):
                    detections.extend(result["detections"])

            logger.info("Monitoring completed", ipnft_id=ipnft_id,
                        detections=len(detections))

            return {
                "monitoring_id": f"mon_{ipnft_id}_{int(datetime.now().timestamp())}",
                "ipnft_id": ipnft_id,
                "status": "active",
                "detections": detections,
                "monitored_urls": len(search_urls),
                "started_at": datetime.now().isoformat()
            }

        except Exception as e:
            logger.error("Usage monitoring failed", error=str(e))
            raise

    async def _monitor_url(
        self,
        url: str,
        ipnft_id: int,
        content_hash: str,
        perceptual_hash: str,
        config: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Monitor a specific URL for content usage"""
        try:
            logger.info("Monitoring URL", url=url)

            # Fetch page content
            page_content = await self._fetch_page_content(url)
            if not page_content:
                return {"url": url, "detections": []}

            # Extract images and media
            media_urls = await self._extract_media_urls(page_content, url)

            # Check each media item
            detections = []
            for media_url in media_urls:
                detection = await self._check_media_usage(
                    media_url, content_hash, perceptual_hash, config
                )
                if detection:
                    detections.append(detection)

            return {
                "url": url,
                "detections": detections,
                "media_count": len(media_urls)
            }

        except Exception as e:
            logger.error("URL monitoring failed", url=url, error=str(e))
            return {"url": url, "detections": [], "error": str(e)}

    async def _fetch_page_content(self, url: str) -> Optional[str]:
        """Fetch and parse page content"""
        try:
            async with self.session.get(url) as response:
                if response.status == 200:
                    content = await response.text()
                    return content
                else:
                    logger.warning("Failed to fetch URL",
                                   url=url, status=response.status)
                    return None
        except Exception as e:
            logger.error("Failed to fetch page content", url=url, error=str(e))
            return None

    async def _extract_media_urls(self, page_content: str, base_url: str) -> List[str]:
        """Extract media URLs from page content"""
        try:
            media_urls = []

            # Extract image URLs
            img_pattern = r'<img[^>]+src=["\']([^"\']+)["\']'
            img_matches = re.findall(img_pattern, page_content, re.IGNORECASE)

            for img_url in img_matches:
                full_url = urljoin(base_url, img_url)
                media_urls.append(full_url)

            # Extract video URLs
            video_pattern = r'<video[^>]+src=["\']([^"\']+)["\']'
            video_matches = re.findall(
                video_pattern, page_content, re.IGNORECASE)

            for video_url in video_matches:
                full_url = urljoin(base_url, video_url)
                media_urls.append(full_url)

            # Extract background images from CSS
            bg_pattern = r'background-image:\s*url\(["\']?([^"\']+)["\']?\)'
            bg_matches = re.findall(bg_pattern, page_content, re.IGNORECASE)

            for bg_url in bg_matches:
                full_url = urljoin(base_url, bg_url)
                media_urls.append(full_url)

            return media_urls

        except Exception as e:
            logger.error("Media extraction failed", error=str(e))
            return []

    async def _check_media_usage(
        self,
        media_url: str,
        content_hash: str,
        perceptual_hash: str,
        config: Dict[str, Any]
    ) -> Optional[Dict[str, Any]]:
        """Check if media matches the IP-NFT content"""
        try:
            # Download media content
            media_content = await self._download_media(media_url)
            if not media_content:
                return None

            # Generate perceptual hash for comparison
            media_perceptual_hash = await self._generate_perceptual_hash(media_content)
            if not media_perceptual_hash:
                return None

            # Calculate similarity
            similarity = await self._calculate_similarity(
                perceptual_hash, media_perceptual_hash
            )

            if similarity >= config.get("alert_threshold", 0.8):
                # Generate screenshot for evidence
                screenshot_url = await self._generate_screenshot(media_url)

                return {
                    "media_url": media_url,
                    "similarity_score": similarity,
                    "detection_method": "perceptual_hash",
                    "confidence": similarity,
                    "screenshot_url": screenshot_url,
                    "detected_at": datetime.now().isoformat(),
                    "alert_type": "unauthorized_use" if similarity > 0.9 else "potential_infringement"
                }

            return None

        except Exception as e:
            logger.error("Media usage check failed",
                         media_url=media_url, error=str(e))
            return None

    async def _download_media(self, media_url: str) -> Optional[bytes]:
        """Download media content"""
        try:
            async with self.session.get(media_url) as response:
                if response.status == 200:
                    content = await response.read()
                    return content
                else:
                    return None
        except Exception as e:
            logger.error("Media download failed",
                         media_url=media_url, error=str(e))
            return None

    async def _generate_perceptual_hash(self, content: bytes) -> Optional[str]:
        """Generate perceptual hash for media content"""
        try:
            image = Image.open(io.BytesIO(content))
            phash = imagehash.phash(image)
            return str(phash)
        except Exception as e:
            logger.error("Perceptual hash generation failed", error=str(e))
            return None

    async def _calculate_similarity(
        self,
        hash1: str,
        hash2: str
    ) -> float:
        """Calculate similarity between two perceptual hashes"""
        try:
            if not hash1 or not hash2:
                return 0.0

            # Convert string hashes to imagehash objects
            h1 = imagehash.hex_to_hash(hash1)
            h2 = imagehash.hex_to_hash(hash2)

            # Calculate Hamming distance
            distance = h1 - h2

            # Convert to similarity score (0-1)
            similarity = 1.0 - (distance / 64.0)

            return max(0.0, min(1.0, similarity))

        except Exception as e:
            logger.error("Similarity calculation failed", error=str(e))
            return 0.0

    async def _generate_screenshot(self, url: str) -> str:
        """Generate screenshot of the page (mock implementation)"""
        # In a real implementation, this would use a headless browser
        # For now, return a mock screenshot URL
        return f"https://screenshot.example.com/{hash(url)}.png"

    async def stop_monitoring(self, monitoring_id: str) -> Dict[str, Any]:
        """Stop monitoring for a specific IP-NFT"""
        try:
            logger.info("Stopping monitoring", monitoring_id=monitoring_id)

            # Remove from cache
            if monitoring_id in self.monitoring_cache:
                del self.monitoring_cache[monitoring_id]

            return {
                "monitoring_id": monitoring_id,
                "status": "stopped",
                "stopped_at": datetime.now().isoformat()
            }

        except Exception as e:
            logger.error("Stop monitoring failed", error=str(e))
            raise

    async def get_monitoring_status(self, monitoring_id: str) -> Dict[str, Any]:
        """Get current monitoring status"""
        try:
            if monitoring_id in self.monitoring_cache:
                return self.monitoring_cache[monitoring_id]
            else:
                return {
                    "monitoring_id": monitoring_id,
                    "status": "not_found"
                }
        except Exception as e:
            logger.error("Get monitoring status failed", error=str(e))
            return {"status": "error", "error": str(e)}

    async def close(self):
        """Close the monitoring agent and cleanup resources"""
        if self.session:
            await self.session.close()
            self.session = None
