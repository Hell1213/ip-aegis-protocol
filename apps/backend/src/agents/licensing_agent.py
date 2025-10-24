"""
Licensing Agent - Automated license generation and management
"""

import asyncio
import json
from typing import Dict, Any, List, Optional
from openai import AsyncOpenAI
import structlog
from datetime import datetime, timedelta
import os

logger = structlog.get_logger()


class LicensingAgent:
    """AI agent for automated licensing and contract management"""

    def __init__(self):
        self.openai_client = AsyncOpenAI(api_key=os.getenv("OPENAI_API_KEY"))
        self.license_templates = self._load_license_templates()

    def _load_license_templates(self) -> Dict[str, Dict[str, Any]]:
        """Load predefined license templates"""
        return {
            "personal": {
                "name": "Personal Use License",
                "description": "Allows personal, non-commercial use only",
                "base_price": 0.1,
                "restrictions": [
                    "No commercial use",
                    "No redistribution",
                    "No modification",
                    "Attribution required"
                ],
                "permissions": [
                    "Personal use",
                    "Display in portfolio",
                    "Share on social media (with attribution)"
                ],
                "duration": "perpetual"
            },
            "commercial": {
                "name": "Commercial Use License",
                "description": "Allows commercial use with attribution",
                "base_price": 0.5,
                "restrictions": [
                    "No exclusive use",
                    "Attribution required",
                    "No resale of license"
                ],
                "permissions": [
                    "Commercial use",
                    "Modification",
                    "Distribution",
                    "Public display"
                ],
                "duration": "perpetual"
            },
            "exclusive": {
                "name": "Exclusive License",
                "description": "Exclusive rights to the content",
                "base_price": 2.0,
                "restrictions": [
                    "No other licenses will be issued",
                    "Creator retains moral rights"
                ],
                "permissions": [
                    "Exclusive commercial use",
                    "Full modification rights",
                    "Distribution rights",
                    "Sublicensing rights"
                ],
                "duration": "perpetual"
            },
            "editorial": {
                "name": "Editorial License",
                "description": "For news, educational, and editorial use",
                "base_price": 0.2,
                "restrictions": [
                    "Editorial use only",
                    "No commercial advertising",
                    "Attribution required"
                ],
                "permissions": [
                    "Editorial use",
                    "Educational use",
                    "News reporting",
                    "Blog posts"
                ],
                "duration": "perpetual"
            }
        }

    async def generate_license_terms(
        self,
        content_analysis: Dict[str, Any],
        license_type: str,
        custom_requirements: Dict[str, Any] = None
    ) -> Dict[str, Any]:
        """Generate comprehensive license terms using AI"""
        try:
            logger.info("Generating license terms", license_type=license_type)

            # Get base template
            template = self.license_templates.get(
                license_type, self.license_templates["commercial"])

            # Generate AI-enhanced terms
            ai_terms = await self._generate_ai_license_terms(
                content_analysis, license_type, custom_requirements
            )

            # Calculate dynamic pricing
            pricing = await self._calculate_license_pricing(
                content_analysis, license_type, custom_requirements
            )

            # Generate legal terms
            legal_terms = await self._generate_legal_terms(
                template, ai_terms, custom_requirements
            )

            # Create comprehensive license
            license_terms = {
                "license_id": f"lic_{int(datetime.now().timestamp())}",
                "type": license_type,
                "name": template["name"],
                "description": template["description"],
                "pricing": pricing,
                "terms": legal_terms,
                "permissions": template["permissions"],
                "restrictions": template["restrictions"],
                "duration": template["duration"],
                "generated_at": datetime.now().isoformat(),
                "ai_enhanced": True,
                "custom_requirements": custom_requirements or {}
            }

            logger.info("License terms generated",
                        license_id=license_terms["license_id"])
            return license_terms

        except Exception as e:
            logger.error("License generation failed", error=str(e))
            raise

    async def _generate_ai_license_terms(
        self,
        content_analysis: Dict[str, Any],
        license_type: str,
        custom_requirements: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Generate AI-enhanced license terms"""
        try:
            prompt = f"""
            Generate comprehensive license terms for AI-generated content with the following details:
            
            Content Analysis:
            - Type: {content_analysis.get('content_type', 'unknown')}
            - AI Model: {content_analysis.get('ai_analysis', {}).get('ai_model', 'unknown')}
            - Commercial Viability: {content_analysis.get('ai_analysis', {}).get('commercial_viability', 50)}%
            - Estimated Value: ${content_analysis.get('value_estimation', {}).get('estimated_value', 0)}
            
            License Type: {license_type}
            Custom Requirements: {custom_requirements or 'None'}
            
            Generate:
            1. Detailed usage rights
            2. Specific restrictions
            3. Attribution requirements
            4. Duration and territory
            5. Termination conditions
            6. Dispute resolution
            7. Governing law
            
            Respond in JSON format with clear, legally sound terms.
            """

            response = await self.openai_client.chat.completions.create(
                model="gpt-4",
                messages=[{"role": "user", "content": prompt}],
                max_tokens=1500
            )

            # Parse AI response
            ai_response = response.choices[0].message.content
            try:
                return json.loads(ai_response)
            except json.JSONDecodeError:
                # Fallback to template-based terms
                return self._generate_template_terms(license_type)

        except Exception as e:
            logger.error("AI license generation failed", error=str(e))
            return self._generate_template_terms(license_type)

    def _generate_template_terms(self, license_type: str) -> Dict[str, Any]:
        """Generate template-based license terms"""
        template = self.license_templates.get(
            license_type, self.license_templates["commercial"])

        return {
            "usage_rights": template["permissions"],
            "restrictions": template["restrictions"],
            "attribution": "Attribution required",
            "duration": template["duration"],
            "territory": "Worldwide",
            "termination": "Breach of terms",
            "dispute_resolution": "Arbitration",
            "governing_law": "United States"
        }

    async def _calculate_license_pricing(
        self,
        content_analysis: Dict[str, Any],
        license_type: str,
        custom_requirements: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Calculate dynamic license pricing"""
        try:
            # Get base pricing
            template = self.license_templates.get(
                license_type, self.license_templates["commercial"])
            base_price = template["base_price"]

            # Get content metrics
            commercial_viability = content_analysis.get(
                "ai_analysis", {}).get("commercial_viability", 50)
            estimated_value = content_analysis.get(
                "value_estimation", {}).get("estimated_value", 0)
            confidence = content_analysis.get("confidence_score", 0.5)

            # Calculate price multipliers
            viability_multiplier = commercial_viability / 50.0  # 0.5 to 2.0
            value_multiplier = min(estimated_value / 100.0, 3.0)  # Cap at 3x
            confidence_multiplier = confidence  # 0.0 to 1.0

            # Apply custom requirements
            custom_multiplier = 1.0
            if custom_requirements:
                if custom_requirements.get("exclusive_territory"):
                    custom_multiplier *= 1.5
                if custom_requirements.get("extended_duration"):
                    custom_multiplier *= 1.2
                if custom_requirements.get("commercial_use"):
                    custom_multiplier *= 1.3

            # Calculate final price
            final_price = base_price * viability_multiplier * \
                value_multiplier * confidence_multiplier * custom_multiplier

            # Round to reasonable increments
            if final_price < 0.1:
                final_price = 0.1
            elif final_price < 1.0:
                final_price = round(final_price, 1)
            else:
                final_price = round(final_price, 2)

            return {
                "base_price": base_price,
                "final_price": final_price,
                "currency": "ETH",
                "pricing_factors": {
                    "commercial_viability": commercial_viability,
                    "estimated_value": estimated_value,
                    "confidence": confidence,
                    "custom_requirements": custom_requirements
                },
                "multipliers": {
                    "viability": viability_multiplier,
                    "value": value_multiplier,
                    "confidence": confidence_multiplier,
                    "custom": custom_multiplier
                }
            }

        except Exception as e:
            logger.error("Pricing calculation failed", error=str(e))
            return {
                "base_price": 0.5,
                "final_price": 0.5,
                "currency": "ETH",
                "error": str(e)
            }

    async def _generate_legal_terms(
        self,
        template: Dict[str, Any],
        ai_terms: Dict[str, Any],
        custom_requirements: Dict[str, Any]
    ) -> str:
        """Generate comprehensive legal terms"""
        try:
            legal_terms = f"""
            LICENSE AGREEMENT
            
            This License Agreement ("Agreement") is entered into between the Licensor and Licensee for the use of AI-generated content.
            
            GRANT OF LICENSE:
            Subject to the terms and conditions herein, Licensor grants Licensee a {template['name']} to use the Content.
            
            PERMITTED USES:
            {', '.join(template['permissions'])}
            
            RESTRICTIONS:
            {', '.join(template['restrictions'])}
            
            ATTRIBUTION:
            {ai_terms.get('attribution', 'Attribution required')}
            
            DURATION:
            {template['duration']}
            
            TERMINATION:
            {ai_terms.get('termination', 'This license may be terminated for breach of terms')}
            
            DISPUTE RESOLUTION:
            {ai_terms.get('dispute_resolution', 'Any disputes shall be resolved through arbitration')}
            
            GOVERNING LAW:
            {ai_terms.get('governing_law', 'This Agreement shall be governed by the laws of the United States')}
            
            ENTIRE AGREEMENT:
            This Agreement constitutes the entire agreement between the parties.
            """

            return legal_terms.strip()

        except Exception as e:
            logger.error("Legal terms generation failed", error=str(e))
            return "Standard license terms apply."

    async def validate_license_usage(
        self,
        license_id: str,
        usage_context: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Validate if usage complies with license terms"""
        try:
            # In a real implementation, this would check against stored license terms
            # For now, return mock validation
            return {
                "license_id": license_id,
                "valid": True,
                "compliance_score": 0.95,
                "violations": [],
                "recommendations": [
                    "Ensure proper attribution",
                    "Verify commercial use permissions"
                ],
                "checked_at": datetime.now().isoformat()
            }
        except Exception as e:
            logger.error("License validation failed", error=str(e))
            return {
                "license_id": license_id,
                "valid": False,
                "error": str(e)
            }

    async def generate_license_report(
        self,
        license_id: str,
        usage_data: List[Dict[str, Any]]
    ) -> Dict[str, Any]:
        """Generate comprehensive license usage report"""
        try:
            report = {
                "license_id": license_id,
                "report_period": "30 days",
                "total_usage": len(usage_data),
                "compliance_rate": 0.95,
                "revenue_generated": 0.0,
                "violations": [],
                "recommendations": [],
                "generated_at": datetime.now().isoformat()
            }

            # Analyze usage data
            for usage in usage_data:
                if usage.get("compliant", True):
                    report["revenue_generated"] += usage.get("value", 0)
                else:
                    report["violations"].append(usage)

            # Generate recommendations
            if report["compliance_rate"] < 0.9:
                report["recommendations"].append(
                    "Review license terms for clarity")

            if len(report["violations"]) > 0:
                report["recommendations"].append("Implement usage monitoring")

            return report

        except Exception as e:
            logger.error("License report generation failed", error=str(e))
            return {"error": str(e)}
