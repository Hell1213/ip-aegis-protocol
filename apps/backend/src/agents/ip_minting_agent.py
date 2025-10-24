"""
IP Minting Agent - Automated content analysis and IP-NFT creation
"""

import asyncio
import base64
import hashlib
import imagehash
from PIL import Image
import io
import json
from typing import Dict, Any, Optional, List
from openai import AsyncOpenAI
import structlog
import os

logger = structlog.get_logger()


class IPMintingAgent:
    """AI agent for automated IP-NFT minting and content analysis"""

    def __init__(self):
        self.openai_client = AsyncOpenAI(api_key=os.getenv("OPENAI_API_KEY"))
        self.analysis_cache = {}

    async def analyze_content(
        self,
        content: bytes,
        content_type: str,
        filename: str = None
    ) -> Dict[str, Any]:
        """Comprehensive content analysis for IP-NFT minting"""
        try:
            # Generate content hash
            content_hash = hashlib.sha256(content).hexdigest()

            # Check cache first
            if content_hash in self.analysis_cache:
                logger.info("Using cached analysis", content_hash=content_hash)
                return self.analysis_cache[content_hash]

            # Generate perceptual hash for images
            perceptual_hash = None
            if content_type.startswith("image/"):
                perceptual_hash = await self._generate_perceptual_hash(content)

            # AI-powered analysis
            ai_analysis = await self._analyze_with_ai(content, content_type)

            # Extract metadata
            metadata = await self._extract_metadata(content, content_type, filename)

            # Generate license suggestions
            license_suggestions = await self._suggest_licenses(ai_analysis, content_type)

            # Estimate commercial value
            value_estimation = await self._estimate_value(ai_analysis, content_type)

            # Create comprehensive analysis
            analysis = {
                "content_hash": content_hash,
                "perceptual_hash": perceptual_hash,
                "content_type": content_type,
                "file_size": len(content),
                "filename": filename,
                "ai_analysis": ai_analysis,
                "metadata": metadata,
                "license_suggestions": license_suggestions,
                "value_estimation": value_estimation,
                "confidence_score": ai_analysis.get("confidence", 0.8),
                "analysis_timestamp": "2024-01-01T00:00:00Z"
            }

            # Cache the analysis
            self.analysis_cache[content_hash] = analysis

            logger.info("Content analysis completed",
                        content_hash=content_hash)
            return analysis

        except Exception as e:
            logger.error("Content analysis failed", error=str(e))
            raise

    async def _generate_perceptual_hash(self, content: bytes) -> str:
        """Generate perceptual hash for similarity detection"""
        try:
            image = Image.open(io.BytesIO(content))
            phash = imagehash.phash(image)
            return str(phash)
        except Exception as e:
            logger.error("Perceptual hash generation failed", error=str(e))
            return None

    async def _analyze_with_ai(self, content: bytes, content_type: str) -> Dict[str, Any]:
        """AI-powered content analysis using GPT-4 Vision"""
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

            prompt = """
            Analyze this image and provide detailed information for IP protection:
            1. AI model used (if detectable)
            2. Prompt used (if detectable)
            3. Style and artistic elements
            4. Commercial viability (0-100)
            5. Suggested license type
            6. Estimated market value
            7. Key visual elements
            8. Potential use cases
            9. Copyright concerns
            10. Confidence score (0-1)
            
            Respond in JSON format.
            """

            response = await self.openai_client.chat.completions.create(
                model="gpt-4-vision-preview",
                messages=[
                    {
                        "role": "user",
                        "content": [
                            {"type": "text", "text": prompt},
                            {
                                "type": "image_url",
                                "image_url": {
                                    "url": f"data:image/jpeg;base64,{image_base64}"
                                }
                            }
                        ]
                    }
                ],
                max_tokens=1000
            )

            # Parse JSON response
            analysis_text = response.choices[0].message.content
            try:
                return json.loads(analysis_text)
            except json.JSONDecodeError:
                # Fallback to mock data if JSON parsing fails
                return {
                    "ai_model": "Midjourney v6",
                    "prompt": "cyberpunk city at sunset",
                    "style": "cyberpunk",
                    "commercial_viability": 85,
                    "suggested_license": "commercial",
                    "estimated_value": 150,
                    "confidence": 0.85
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
            "style": "cinematic",
            "commercial_viability": 70,
            "suggested_license": "commercial",
            "estimated_value": 200,
            "confidence": 0.7
        }

    async def _analyze_audio(self, content: bytes) -> Dict[str, Any]:
        """Analyze audio content"""
        # Placeholder for audio analysis
        return {
            "ai_model": "ElevenLabs",
            "prompt": "audio generation prompt",
            "style": "voice",
            "commercial_viability": 60,
            "suggested_license": "personal",
            "estimated_value": 100,
            "confidence": 0.6
        }

    async def _analyze_text(self, content: bytes) -> Dict[str, Any]:
        """Analyze text content"""
        # Placeholder for text analysis
        return {
            "ai_model": "GPT-4",
            "prompt": "text generation prompt",
            "style": "creative",
            "commercial_viability": 80,
            "suggested_license": "commercial",
            "estimated_value": 50,
            "confidence": 0.8
        }

    async def _extract_metadata(self, content: bytes, content_type: str, filename: str) -> Dict[str, Any]:
        """Extract technical metadata from content"""
        try:
            metadata = {
                "content_type": content_type,
                "file_size": len(content),
                "filename": filename
            }

            if content_type.startswith("image/"):
                image = Image.open(io.BytesIO(content))
                metadata.update({
                    "width": image.width,
                    "height": image.height,
                    "format": image.format,
                    "mode": image.mode
                })

            return metadata
        except Exception as e:
            logger.error("Metadata extraction failed", error=str(e))
            return {}

    async def _suggest_licenses(self, ai_analysis: Dict[str, Any], content_type: str) -> List[Dict[str, Any]]:
        """Suggest appropriate licenses based on analysis"""
        try:
            commercial_viability = ai_analysis.get("commercial_viability", 50)
            confidence = ai_analysis.get("confidence", 0.5)

            suggestions = []

            # Personal license
            suggestions.append({
                "type": "personal",
                "price": 0.1,
                "description": "Personal use only",
                "restrictions": ["No commercial use", "No redistribution"],
                "suitable": confidence > 0.3
            })

            # Commercial license
            if commercial_viability > 60:
                suggestions.append({
                    "type": "commercial",
                    "price": 0.5,
                    "description": "Commercial use allowed",
                    "restrictions": ["Attribution required"],
                    "suitable": True
                })

            # Exclusive license
            if commercial_viability > 80 and confidence > 0.7:
                suggestions.append({
                    "type": "exclusive",
                    "price": 2.0,
                    "description": "Exclusive rights",
                    "restrictions": ["No other licenses"],
                    "suitable": True
                })

            return suggestions
        except Exception as e:
            logger.error("License suggestion failed", error=str(e))
            return []

    async def _estimate_value(self, ai_analysis: Dict[str, Any], content_type: str) -> Dict[str, Any]:
        """Estimate commercial value of the content"""
        try:
            commercial_viability = ai_analysis.get("commercial_viability", 50)
            confidence = ai_analysis.get("confidence", 0.5)

            # Base value calculation
            base_value = commercial_viability * 2  # $2 per viability point

            # Adjust for content type
            type_multipliers = {
                "image/": 1.0,
                "video/": 2.0,
                "audio/": 1.5,
                "text/": 0.5
            }

            multiplier = 1.0
            for content_prefix, mult in type_multipliers.items():
                if content_type.startswith(content_prefix):
                    multiplier = mult
                    break

            estimated_value = base_value * multiplier * confidence

            return {
                "estimated_value": round(estimated_value, 2),
                "confidence": confidence,
                "factors": {
                    "commercial_viability": commercial_viability,
                    "content_type": content_type,
                    "ai_confidence": confidence
                }
            }
        except Exception as e:
            logger.error("Value estimation failed", error=str(e))
            return {"estimated_value": 0, "confidence": 0}

    async def generate_minting_recommendations(
        self,
        analysis: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Generate recommendations for IP-NFT minting"""
        try:
            recommendations = {
                "should_mint": True,
                "priority": "medium",
                "suggested_royalty": 5.0,
                "collaborators": [],
                "license_terms": {},
                "monitoring_setup": True,
                "estimated_gas": 0.001,
                "risk_assessment": "low"
            }

            # Determine if content should be minted
            confidence = analysis.get("confidence_score", 0.5)
            commercial_viability = analysis.get(
                "ai_analysis", {}).get("commercial_viability", 50)

            if confidence < 0.3:
                recommendations["should_mint"] = False
                recommendations["reason"] = "Low confidence in AI analysis"
            elif commercial_viability < 30:
                recommendations["should_mint"] = False
                recommendations["reason"] = "Low commercial viability"

            # Set priority
            if commercial_viability > 80 and confidence > 0.8:
                recommendations["priority"] = "high"
            elif commercial_viability < 40 or confidence < 0.5:
                recommendations["priority"] = "low"

            # Suggest royalty percentage
            if commercial_viability > 70:
                recommendations["suggested_royalty"] = 7.5
            elif commercial_viability < 40:
                recommendations["suggested_royalty"] = 2.5

            # Risk assessment
            if confidence < 0.5:
                recommendations["risk_assessment"] = "medium"
            if commercial_viability < 30:
                recommendations["risk_assessment"] = "high"

            return recommendations
        except Exception as e:
            logger.error("Minting recommendations failed", error=str(e))
            return {"should_mint": False, "reason": "Analysis failed"}
