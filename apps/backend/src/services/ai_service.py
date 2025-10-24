"""
AI service for content analysis and monitoring
"""

import asyncio
import base64
import hashlib
import imagehash
from PIL import Image
import io
import numpy as np
from openai import AsyncOpenAI
from typing import Dict, Any, Optional
import structlog
import os

logger = structlog.get_logger()


class AIService:
    """AI service for content analysis and monitoring"""

    def __init__(self):
        self.openai_client = AsyncOpenAI(api_key=os.getenv("OPENAI_API_KEY"))

    async def analyze_content(
        self,
        content: bytes,
        content_type: str,
        filename: Optional[str] = None
    ) -> Dict[str, Any]:
        """Analyze content for IP-NFT minting"""
        try:
            # Generate content hash
            content_hash = hashlib.sha256(content).hexdigest()

            # Generate perceptual hash for images
            perceptual_hash = None
            if content_type.startswith("image/"):
                perceptual_hash = await self._generate_perceptual_hash(content)

            # Analyze with AI
            analysis = await self._analyze_with_ai(content, content_type)

            return {
                "content_hash": content_hash,
                "perceptual_hash": perceptual_hash,
                "ai_model": analysis.get("ai_model"),
                "prompt": analysis.get("prompt"),
                "confidence": analysis.get("confidence"),
                "generation_params": analysis.get("generation_params"),
                "content_type": content_type,
                "file_size": len(content)
            }
        except Exception as e:
            logger.error("Content analysis failed", error=str(e))
            raise

    async def _generate_perceptual_hash(self, content: bytes) -> str:
        """Generate perceptual hash for image content"""
        try:
            image = Image.open(io.BytesIO(content))
            phash = imagehash.phash(image)
            return str(phash)
        except Exception as e:
            logger.error("Perceptual hash generation failed", error=str(e))
            return None

    async def _analyze_with_ai(self, content: bytes, content_type: str) -> Dict[str, Any]:
        """Analyze content with AI models"""
        try:
            if content_type.startswith("image/"):
                return await self._analyze_image(content)
            elif content_type.startswith("video/"):
                return await self._analyze_video(content)
            elif content_type.startswith("audio/"):
                return await self._analyze_audio(content)
            else:
                return await self._analyze_text(content)
        except Exception as e:
            logger.error("AI analysis failed", error=str(e))
            return {}

    async def _analyze_image(self, content: bytes) -> Dict[str, Any]:
        """Analyze image content with GPT-4 Vision"""
        try:
            # Encode image to base64
            image_base64 = base64.b64encode(content).decode('utf-8')

            response = await self.openai_client.chat.completions.create(
                model="gpt-4-vision-preview",
                messages=[
                    {
                        "role": "user",
                        "content": [
                            {
                                "type": "text",
                                "text": "Analyze this image and provide: 1) AI model used (if detectable), 2) prompt used (if detectable), 3) confidence score (0-1), 4) generation parameters. Respond in JSON format."
                            },
                            {
                                "type": "image_url",
                                "image_url": {
                                    "url": f"data:image/jpeg;base64,{image_base64}"
                                }
                            }
                        ]
                    }
                ],
                max_tokens=500
            )

            # Parse response
            analysis_text = response.choices[0].message.content
            # In a real implementation, you'd parse the JSON response
            # For now, return mock data
            return {
                "ai_model": "Midjourney v6",
                "prompt": "cyberpunk city at sunset",
                "confidence": 0.85,
                "generation_params": {
                    "style": "cyberpunk",
                    "lighting": "sunset",
                    "quality": "high"
                }
            }
        except Exception as e:
            logger.error("Image analysis failed", error=str(e))
            return {}

    async def _analyze_video(self, content: bytes) -> Dict[str, Any]:
        """Analyze video content"""
        # Placeholder for video analysis
        return {
            "ai_model": "RunwayML",
            "prompt": "video generation prompt",
            "confidence": 0.7,
            "generation_params": {}
        }

    async def _analyze_audio(self, content: bytes) -> Dict[str, Any]:
        """Analyze audio content"""
        # Placeholder for audio analysis
        return {
            "ai_model": "ElevenLabs",
            "prompt": "audio generation prompt",
            "confidence": 0.8,
            "generation_params": {}
        }

    async def _analyze_text(self, content: bytes) -> Dict[str, Any]:
        """Analyze text content"""
        # Placeholder for text analysis
        return {
            "ai_model": "GPT-4",
            "prompt": "text generation prompt",
            "confidence": 0.9,
            "generation_params": {}
        }

    async def detect_usage(
        self,
        content_hash: str,
        perceptual_hash: str,
        search_urls: list[str]
    ) -> list[Dict[str, Any]]:
        """Detect usage of IP-NFT content across the web"""
        try:
            # This would implement web scraping and similarity detection
            # For now, return mock data
            detections = []

            for url in search_urls[:5]:  # Limit to 5 URLs for demo
                # Simulate detection
                if hash(url) % 3 == 0:  # 1/3 chance of detection
                    detections.append({
                        "url": url,
                        "similarity_score": 0.85,
                        "detection_method": "perceptual_hash",
                        "confidence": 0.9,
                        "screenshot_url": f"https://screenshot.example.com/{hash(url)}.png"
                    })

            return detections
        except Exception as e:
            logger.error("Usage detection failed", error=str(e))
            return []

    async def generate_license_terms(
        self,
        content_type: str,
        ai_model: str,
        usage_type: str
    ) -> Dict[str, Any]:
        """Generate license terms using AI"""
        try:
            prompt = f"""
            Generate license terms for {content_type} content created with {ai_model}.
            Usage type: {usage_type}
            
            Include:
            1. Permitted uses
            2. Prohibited uses
            3. Attribution requirements
            4. Commercial use restrictions
            5. Duration and territory
            """

            response = await self.openai_client.chat.completions.create(
                model="gpt-4",
                messages=[{"role": "user", "content": prompt}],
                max_tokens=1000
            )

            return {
                "terms": response.choices[0].message.content,
                "generated_at": "2024-01-01T00:00:00Z"
            }
        except Exception as e:
            logger.error("License terms generation failed", error=str(e))
            return {
                "terms": "Standard license terms apply",
                "generated_at": "2024-01-01T00:00:00Z"
            }
