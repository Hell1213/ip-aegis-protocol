"""
Test AI agents functionality
"""

import pytest
import asyncio
from unittest.mock import Mock, patch
from src.agents.ip_minting_agent import IPMintingAgent
from src.agents.usage_monitoring_agent import UsageMonitoringAgent
from src.agents.licensing_agent import LicensingAgent
from src.agents.royalty_distribution_agent import RoyaltyDistributionAgent


class TestIPMintingAgent:
    """Test IP Minting Agent"""

    @pytest.fixture
    def agent(self):
        return IPMintingAgent()

    @pytest.fixture
    def mock_content(self):
        return b"mock image content"

    @pytest.mark.asyncio
    async def test_analyze_content(self, agent, mock_content):
        """Test content analysis"""
        with patch.object(agent, '_analyze_with_ai') as mock_ai:
            mock_ai.return_value = {
                "ai_model": "Midjourney v6",
                "prompt": "test prompt",
                "confidence": 0.8
            }

            result = await agent.analyze_content(
                content=mock_content,
                content_type="image/jpeg",
                filename="test.jpg"
            )

            assert "content_hash" in result
            assert "ai_analysis" in result
            assert result["content_type"] == "image/jpeg"

    @pytest.mark.asyncio
    async def test_generate_minting_recommendations(self, agent):
        """Test minting recommendations"""
        analysis = {
            "confidence_score": 0.8,
            "ai_analysis": {"commercial_viability": 70}
        }

        recommendations = await agent.generate_minting_recommendations(analysis)

        assert "should_mint" in recommendations
        assert "priority" in recommendations
        assert "suggested_royalty" in recommendations


class TestUsageMonitoringAgent:
    """Test Usage Monitoring Agent"""

    @pytest.fixture
    def agent(self):
        return UsageMonitoringAgent()

    @pytest.mark.asyncio
    async def test_start_monitoring(self, agent):
        """Test monitoring start"""
        with patch.object(agent, '_monitor_url') as mock_monitor:
            mock_monitor.return_value = {
                "url": "https://example.com",
                "detections": []
            }

            result = await agent.start_monitoring(
                ipnft_id=1,
                content_hash="test_hash",
                perceptual_hash="test_phash",
                search_urls=["https://example.com"]
            )

            assert "monitoring_id" in result
            assert result["ipnft_id"] == 1
            assert result["status"] == "active"

    @pytest.mark.asyncio
    async def test_stop_monitoring(self, agent):
        """Test monitoring stop"""
        monitoring_id = "test_monitoring_id"

        result = await agent.stop_monitoring(monitoring_id)

        assert result["monitoring_id"] == monitoring_id
        assert result["status"] == "stopped"


class TestLicensingAgent:
    """Test Licensing Agent"""

    @pytest.fixture
    def agent(self):
        return LicensingAgent()

    @pytest.mark.asyncio
    async def test_generate_license_terms(self, agent):
        """Test license generation"""
        content_analysis = {
            "content_type": "image/jpeg",
            "ai_analysis": {
                "ai_model": "Midjourney v6",
                "commercial_viability": 80
            },
            "value_estimation": {"estimated_value": 100}
        }

        result = await agent.generate_license_terms(
            content_analysis=content_analysis,
            license_type="commercial"
        )

        assert "license_id" in result
        assert result["type"] == "commercial"
        assert "pricing" in result
        assert "terms" in result

    @pytest.mark.asyncio
    async def test_validate_license_usage(self, agent):
        """Test license validation"""
        license_id = "test_license"
        usage_context = {"usage_type": "commercial"}

        result = await agent.validate_license_usage(license_id, usage_context)

        assert "license_id" in result
        assert "valid" in result
        assert "compliance_score" in result


class TestRoyaltyDistributionAgent:
    """Test Royalty Distribution Agent"""

    @pytest.fixture
    def agent(self):
        return RoyaltyDistributionAgent()

    @pytest.mark.asyncio
    async def test_calculate_royalties(self, agent):
        """Test royalty calculation"""
        collaborators = [
            {"address": "0x123", "split": 70, "user_id": 1},
            {"address": "0x456", "split": 30, "user_id": 2}
        ]

        result = await agent.calculate_royalties(
            ipnft_id=1,
            revenue_amount=1.0,
            collaborators=collaborators
        )

        assert "ipnft_id" in result
        assert result["ipnft_id"] == 1
        assert "shares" in result
        assert len(result["shares"]) == 2

    @pytest.mark.asyncio
    async def test_execute_distribution(self, agent):
        """Test distribution execution"""
        distribution_id = "test_distribution"
        shares = [
            {"address": "0x123", "amount": 0.7, "currency": "ETH", "user_id": 1},
            {"address": "0x456", "amount": 0.3, "currency": "ETH", "user_id": 2}
        ]

        result = await agent.execute_distribution(
            distribution_id=distribution_id,
            shares=shares
        )

        assert "distribution_id" in result
        assert result["distribution_id"] == distribution_id
        assert "status" in result
        assert result["status"] == "completed"

    @pytest.mark.asyncio
    async def test_get_distribution_history(self, agent):
        """Test distribution history"""
        # Add some mock history
        agent.payment_history["test1"] = {
            "distribution_id": "test1",
            "total_amount": 1.0,
            "executed_at": "2024-01-01T00:00:00Z"
        }

        history = await agent.get_distribution_history()

        assert len(history) >= 1
        assert history[0]["distribution_id"] == "test1"


@pytest.mark.asyncio
async def test_agent_integration():
    """Test agent integration"""
    # Test that all agents can be instantiated
    minting_agent = IPMintingAgent()
    monitoring_agent = UsageMonitoringAgent()
    licensing_agent = LicensingAgent()
    royalty_agent = RoyaltyDistributionAgent()

    assert minting_agent is not None
    assert monitoring_agent is not None
    assert licensing_agent is not None
    assert royalty_agent is not None
