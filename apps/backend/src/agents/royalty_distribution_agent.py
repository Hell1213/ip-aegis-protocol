"""
Royalty Distribution Agent - Automated royalty calculation and distribution
"""

import asyncio
import json
from typing import Dict, Any, List, Optional
from datetime import datetime, timedelta
import structlog
from decimal import Decimal, ROUND_DOWN

logger = structlog.get_logger()


class RoyaltyDistributionAgent:
    """AI agent for automated royalty calculation and distribution"""

    def __init__(self):
        self.distribution_rules = {}
        self.payment_history = {}
        self.minimum_distribution = Decimal('0.001')  # Minimum 0.001 ETH

    async def calculate_royalties(
        self,
        ipnft_id: int,
        revenue_amount: Decimal,
        collaborators: List[Dict[str, Any]],
        distribution_rules: Dict[str, Any] = None
    ) -> Dict[str, Any]:
        """Calculate royalty distribution for collaborators"""
        try:
            logger.info("Calculating royalties", ipnft_id=ipnft_id,
                        revenue_amount=float(revenue_amount))

            # Validate input
            if revenue_amount <= 0:
                raise ValueError("Revenue amount must be positive")

            if not collaborators:
                raise ValueError("At least one collaborator required")

            # Get distribution rules
            rules = distribution_rules or self._get_default_rules()

            # Calculate individual shares
            shares = await self._calculate_shares(
                revenue_amount, collaborators, rules
            )

            # Apply distribution logic
            distribution = await self._apply_distribution_logic(
                shares, rules
            )

            # Generate distribution summary
            summary = {
                "ipnft_id": ipnft_id,
                "total_revenue": float(revenue_amount),
                "distribution_amount": float(sum(share["amount"] for share in distribution["shares"])),
                "platform_fee": float(distribution["platform_fee"]),
                "net_distribution": float(distribution["net_distribution"]),
                "shares": distribution["shares"],
                "calculated_at": datetime.now().isoformat(),
                "distribution_id": f"dist_{ipnft_id}_{int(datetime.now().timestamp())}"
            }

            logger.info("Royalties calculated",
                        distribution_id=summary["distribution_id"])
            return summary

        except Exception as e:
            logger.error("Royalty calculation failed", error=str(e))
            raise

    def _get_default_rules(self) -> Dict[str, Any]:
        """Get default distribution rules"""
        return {
            "platform_fee_percentage": 2.5,  # 2.5% platform fee
            "minimum_share": 0.01,  # 1% minimum share
            "maximum_share": 95.0,  # 95% maximum share
            "distribution_threshold": 0.001,  # Minimum distribution amount
            "auto_distribute": True,
            "distribution_method": "proportional"
        }

    async def _calculate_shares(
        self,
        revenue_amount: Decimal,
        collaborators: List[Dict[str, Any]],
        rules: Dict[str, Any]
    ) -> List[Dict[str, Any]]:
        """Calculate individual shares for each collaborator"""
        try:
            shares = []
            total_percentage = Decimal('0')

            # Calculate platform fee
            platform_fee_percentage = Decimal(
                str(rules.get("platform_fee_percentage", 2.5)))
            platform_fee = revenue_amount * \
                (platform_fee_percentage / Decimal('100'))
            net_revenue = revenue_amount - platform_fee

            # Calculate shares for each collaborator
            for collaborator in collaborators:
                percentage = Decimal(str(collaborator.get("split", 0)))
                address = collaborator.get("address", "")
                user_id = collaborator.get("user_id")

                # Validate percentage
                if percentage < 0 or percentage > 100:
                    raise ValueError(
                        f"Invalid percentage for collaborator {address}: {percentage}")

                # Calculate share amount
                share_amount = net_revenue * (percentage / Decimal('100'))

                # Apply minimum share if needed
                min_share = Decimal(str(rules.get("minimum_share", 0.01)))
                if percentage > 0 and share_amount < (net_revenue * min_share / Decimal('100')):
                    share_amount = net_revenue * min_share / Decimal('100')

                shares.append({
                    "address": address,
                    "user_id": user_id,
                    "percentage": float(percentage),
                    "amount": float(share_amount),
                    "currency": "ETH"
                })

                total_percentage += percentage

            # Validate total percentage
            if abs(total_percentage - Decimal('100')) > Decimal('0.01'):
                raise ValueError(
                    f"Total percentage must equal 100%, got {total_percentage}%")

            return shares

        except Exception as e:
            logger.error("Share calculation failed", error=str(e))
            raise

    async def _apply_distribution_logic(
        self,
        shares: List[Dict[str, Any]],
        rules: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Apply distribution logic and rules"""
        try:
            # Calculate total distribution amount
            total_distribution = sum(share["amount"] for share in shares)

            # Apply distribution threshold
            threshold = Decimal(
                str(rules.get("distribution_threshold", 0.001)))
            if total_distribution < threshold:
                # Hold distribution until threshold is met
                return {
                    "shares": [],
                    "platform_fee": 0,
                    "net_distribution": 0,
                    "status": "below_threshold",
                    "threshold": float(threshold)
                }

            # Apply rounding rules
            rounded_shares = []
            for share in shares:
                rounded_amount = Decimal(str(share["amount"])).quantize(
                    Decimal('0.001'), rounding=ROUND_DOWN
                )
                rounded_shares.append({
                    **share,
                    "amount": float(rounded_amount)
                })

            return {
                "shares": rounded_shares,
                "platform_fee": 0,  # Will be calculated separately
                "net_distribution": sum(share["amount"] for share in rounded_shares),
                "status": "ready_for_distribution"
            }

        except Exception as e:
            logger.error("Distribution logic application failed", error=str(e))
            raise

    async def execute_distribution(
        self,
        distribution_id: str,
        shares: List[Dict[str, Any]],
        blockchain_service: Any = None
    ) -> Dict[str, Any]:
        """Execute royalty distribution on blockchain"""
        try:
            logger.info("Executing distribution",
                        distribution_id=distribution_id)

            # Validate shares
            if not shares:
                raise ValueError("No shares to distribute")

            # Prepare distribution transactions
            transactions = []
            total_distributed = Decimal('0')

            for share in shares:
                if share["amount"] > 0:
                    transaction = {
                        "to_address": share["address"],
                        "amount": share["amount"],
                        "currency": share["currency"],
                        "user_id": share.get("user_id")
                    }
                    transactions.append(transaction)
                    total_distributed += Decimal(str(share["amount"]))

            # Execute blockchain transactions
            if blockchain_service:
                results = await self._execute_blockchain_distribution(
                    transactions, blockchain_service
                )
            else:
                # Mock execution for testing
                results = self._mock_distribution_execution(transactions)

            # Record distribution
            distribution_record = {
                "distribution_id": distribution_id,
                "total_amount": float(total_distributed),
                "transaction_count": len(transactions),
                "transactions": results,
                "executed_at": datetime.now().isoformat(),
                "status": "completed"
            }

            # Store in payment history
            self.payment_history[distribution_id] = distribution_record

            logger.info("Distribution executed",
                        distribution_id=distribution_id)
            return distribution_record

        except Exception as e:
            logger.error("Distribution execution failed", error=str(e))
            raise

    async def _execute_blockchain_distribution(
        self,
        transactions: List[Dict[str, Any]],
        blockchain_service: Any
    ) -> List[Dict[str, Any]]:
        """Execute distribution on blockchain"""
        try:
            results = []

            for transaction in transactions:
                # In a real implementation, this would call the blockchain service
                # to execute the actual transfer
                result = await blockchain_service.transfer_eth(
                    to_address=transaction["to_address"],
                    amount=transaction["amount"]
                )

                results.append({
                    "transaction_hash": result.get("transaction_hash"),
                    "status": "success",
                    "amount": transaction["amount"],
                    "to_address": transaction["to_address"]
                })

            return results

        except Exception as e:
            logger.error("Blockchain distribution failed", error=str(e))
            raise

    def _mock_distribution_execution(
        self,
        transactions: List[Dict[str, Any]]
    ) -> List[Dict[str, Any]]:
        """Mock distribution execution for testing"""
        results = []

        for transaction in transactions:
            results.append({
                "transaction_hash": f"0x{hash(transaction['to_address'])}",
                "status": "success",
                "amount": transaction["amount"],
                "to_address": transaction["to_address"]
            })

        return results

    async def get_distribution_history(
        self,
        ipnft_id: int = None,
        user_id: int = None,
        limit: int = 50
    ) -> List[Dict[str, Any]]:
        """Get distribution history"""
        try:
            history = []

            for dist_id, record in self.payment_history.items():
                # Filter by IP-NFT ID if provided
                if ipnft_id and record.get("ipnft_id") != ipnft_id:
                    continue

                # Filter by user ID if provided
                if user_id:
                    user_transactions = [
                        tx for tx in record.get("transactions", [])
                        if tx.get("user_id") == user_id
                    ]
                    if not user_transactions:
                        continue

                history.append(record)

            # Sort by execution time (newest first)
            history.sort(key=lambda x: x.get("executed_at", ""), reverse=True)

            return history[:limit]

        except Exception as e:
            logger.error("Get distribution history failed", error=str(e))
            return []

    async def calculate_royalty_analytics(
        self,
        ipnft_id: int,
        time_period: str = "30d"
    ) -> Dict[str, Any]:
        """Calculate royalty analytics and insights"""
        try:
            # Get distribution history
            history = await self.get_distribution_history(ipnft_id=ipnft_id)

            # Calculate analytics
            total_distributed = sum(record.get("total_amount", 0)
                                    for record in history)
            total_transactions = sum(record.get(
                "transaction_count", 0) for record in history)

            # Calculate trends
            recent_distributions = [
                record for record in history
                if datetime.fromisoformat(record.get("executed_at", "2024-01-01")).timestamp() >
                (datetime.now() - timedelta(days=30)).timestamp()
            ]

            analytics = {
                "ipnft_id": ipnft_id,
                "time_period": time_period,
                "total_distributed": total_distributed,
                "total_transactions": total_transactions,
                "average_distribution": total_distributed / max(len(history), 1),
                "recent_distributions": len(recent_distributions),
                "distribution_frequency": len(history) / 30,  # per day
                "top_recipients": self._get_top_recipients(history),
                "generated_at": datetime.now().isoformat()
            }

            return analytics

        except Exception as e:
            logger.error("Royalty analytics calculation failed", error=str(e))
            return {"error": str(e)}

    def _get_top_recipients(self, history: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """Get top recipients by total amount received"""
        recipient_totals = {}

        for record in history:
            for transaction in record.get("transactions", []):
                address = transaction.get("to_address")
                amount = transaction.get("amount", 0)

                if address in recipient_totals:
                    recipient_totals[address] += amount
                else:
                    recipient_totals[address] = amount

        # Sort by total amount
        sorted_recipients = sorted(
            recipient_totals.items(),
            key=lambda x: x[1],
            reverse=True
        )

        return [
            {"address": address, "total_received": amount}
            for address, amount in sorted_recipients[:10]
        ]
