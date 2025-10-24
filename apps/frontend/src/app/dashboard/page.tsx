"use client";

import { ConnectButton } from "@rainbow-me/rainbowkit";
import { useAccount } from "wagmi";
import {
  Shield,
  Plus,
  Eye,
  DollarSign,
  TrendingUp,
  AlertCircle,
  Zap,
  Lock,
  Globe,
  Sparkles,
  ArrowRight,
  Activity,
  Users,
  Star,
} from "lucide-react";
import Link from "next/link";
import Navigation from "@/components/Navigation";

export default function DashboardPage() {
  const { address, isConnected } = useAccount();

  // Mock data
  const stats = [
    {
      label: "Total IP-NFTs",
      value: "12",
      icon: Shield,
      change: "+2 this month",
      color: "from-purple-500 to-pink-500",
    },
    {
      label: "Total Revenue",
      value: "$2,450",
      icon: DollarSign,
      change: "+15% this month",
      color: "from-green-500 to-emerald-500",
    },
    {
      label: "Active Licenses",
      value: "8",
      icon: Lock,
      change: "+3 this week",
      color: "from-blue-500 to-cyan-500",
    },
    {
      label: "Alerts",
      value: "3",
      icon: AlertCircle,
      change: "2 new today",
      color: "from-orange-500 to-red-500",
    },
  ];

  const recentNFTs = [
    {
      id: 1,
      name: "Digital Art #001",
      type: "image",
      value: "$150",
      status: "active",
      thumbnail: "/api/placeholder/200/200",
      mintedAt: "2 days ago",
    },
    {
      id: 2,
      name: "AI Generated Music",
      type: "audio",
      value: "$75",
      status: "licensed",
      thumbnail: "/api/placeholder/200/200",
      mintedAt: "1 week ago",
    },
    {
      id: 3,
      name: "3D Model Collection",
      type: "3d",
      value: "$300",
      status: "active",
      thumbnail: "/api/placeholder/200/200",
      mintedAt: "2 weeks ago",
    },
  ];

  const recentActivity = [
    {
      type: "mint",
      description: "Minted Digital Art #001",
      time: "2 hours ago",
      icon: Plus,
    },
    {
      type: "license",
      description: "Sold license for AI Generated Music",
      time: "1 day ago",
      icon: DollarSign,
    },
    {
      type: "alert",
      description: "Unauthorized use detected",
      time: "3 days ago",
      icon: AlertCircle,
    },
    {
      type: "royalty",
      description: "Received royalty payment",
      time: "1 week ago",
      icon: TrendingUp,
    },
  ];

  if (!isConnected) {
    return (
      <div className="min-h-screen relative overflow-hidden">
        <Navigation />
        <div className="flex items-center justify-center min-h-screen pt-16 px-4">
          <div className="max-w-md mx-auto text-center glass-strong rounded-3xl p-12 relative">
            <div className="absolute inset-0 bg-gradient-to-r from-purple-500/10 to-cyan-500/10 rounded-3xl"></div>
            <div className="relative z-10">
              <div className="w-20 h-20 bg-gradient-to-br from-purple-500 to-cyan-500 rounded-2xl flex items-center justify-center mx-auto mb-6 animate-pulse-glow">
                <Shield className="h-10 w-10 text-white" />
              </div>
              <h1 className="text-3xl font-bold mb-4 text-white font-orbitron">
                Connect Your Wallet
              </h1>
              <p className="text-gray-300 mb-8 leading-relaxed">
                Please connect your wallet to access the dashboard
              </p>
              <ConnectButton />
            </div>
          </div>
        </div>
      </div>
    );
  }

  return (
    <div className="min-h-screen relative overflow-hidden">
      <Navigation />

      {/* Background Effects */}
      <div className="fixed inset-0 -z-10">
        <div className="absolute top-1/4 left-1/4 w-96 h-96 bg-purple-500/10 rounded-full blur-3xl animate-float"></div>
        <div
          className="absolute bottom-1/4 right-1/4 w-96 h-96 bg-cyan-500/10 rounded-full blur-3xl animate-float"
          style={{ animationDelay: "2s" }}
        ></div>
      </div>

      <div className="pt-48 pb-40 px-8 sm:px-12 lg:px-16">
        <div className="max-w-7xl mx-auto">
          {/* Welcome Section */}
          <div className="mb-20">
            <div className="flex flex-col md:flex-row md:items-center md:justify-between">
              <div>
                <h1 className="text-4xl md:text-5xl font-bold text-white mb-6 font-orbitron">
                  Welcome back, <span className="gradient-text">Creator</span>
                </h1>
                <p className="text-xl text-gray-300 leading-relaxed">
                  Manage your IP-NFTs and monitor your creative assets
                </p>
              </div>
              <div className="mt-6 md:mt-0">
                <Link
                  href="/mint"
                  className="btn-primary text-lg px-8 py-4 rounded-xl font-semibold hover-lift group inline-flex items-center"
                >
                  <Plus className="w-5 h-5 mr-2" />
                  Mint New IP-NFT
                  <ArrowRight className="w-5 h-5 ml-2 group-hover:translate-x-1 transition-transform" />
                </Link>
              </div>
            </div>
          </div>

          {/* Stats Grid */}
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-8 mb-20">
            {stats.map((stat, index) => {
              const Icon = stat.icon;
              return (
                <div key={index} className="card group hover-lift">
                  <div
                    className={`inline-flex items-center justify-center w-16 h-16 bg-gradient-to-br ${stat.color} rounded-2xl mb-4 group-hover:scale-110 transition-transform`}
                  >
                    <Icon className="w-8 h-8 text-white" />
                  </div>
                  <div className="text-3xl font-bold text-white mb-2 font-orbitron">
                    {stat.value}
                  </div>
                  <div className="text-sm text-gray-400 mb-1">{stat.label}</div>
                  <div className="text-xs text-green-400">{stat.change}</div>
                </div>
              );
            })}
          </div>

          <div className="grid lg:grid-cols-3 gap-8">
            {/* Recent IP-NFTs */}
            <div className="lg:col-span-2">
              <div className="card">
                <div className="flex items-center justify-between mb-6">
                  <h2 className="text-2xl font-bold text-white font-orbitron">
                    Your IP-NFTs
                  </h2>
                  <Link
                    href="/marketplace"
                    className="text-purple-400 hover:text-purple-300 transition-colors flex items-center"
                  >
                    View all
                    <ArrowRight className="w-4 h-4 ml-1" />
                  </Link>
                </div>

                <div className="space-y-4">
                  {recentNFTs.map((nft) => (
                    <div
                      key={nft.id}
                      className="glass rounded-xl p-4 hover-lift group"
                    >
                      <div className="flex items-center space-x-4">
                        <div className="w-16 h-16 bg-gradient-to-br from-purple-500 to-cyan-500 rounded-xl flex items-center justify-center group-hover:scale-110 transition-transform">
                          <Shield className="w-8 h-8 text-white" />
                        </div>
                        <div className="flex-1">
                          <h3 className="text-lg font-semibold text-white mb-1">
                            {nft.name}
                          </h3>
                          <div className="flex items-center space-x-4 text-sm text-gray-400">
                            <span className="capitalize">{nft.type}</span>
                            <span>•</span>
                            <span>{nft.value}</span>
                            <span>•</span>
                            <span
                              className={`px-2 py-1 rounded-full text-xs ${
                                nft.status === "active"
                                  ? "bg-green-500/20 text-green-400"
                                  : "bg-blue-500/20 text-blue-400"
                              }`}
                            >
                              {nft.status}
                            </span>
                          </div>
                        </div>
                        <div className="text-right">
                          <div className="text-sm text-gray-400">
                            {nft.mintedAt}
                          </div>
                          <button className="mt-2 text-purple-400 hover:text-purple-300 transition-colors">
                            <Eye className="w-4 h-4" />
                          </button>
                        </div>
                      </div>
                    </div>
                  ))}
                </div>
              </div>
            </div>

            {/* Recent Activity */}
            <div>
              <div className="card">
                <h2 className="text-2xl font-bold text-white mb-6 font-orbitron">
                  Recent Activity
                </h2>

                <div className="space-y-4">
                  {recentActivity.map((activity, index) => {
                    const Icon = activity.icon;
                    return (
                      <div
                        key={index}
                        className="flex items-start space-x-3 group"
                      >
                        <div className="w-10 h-10 bg-gradient-to-br from-purple-500 to-cyan-500 rounded-xl flex items-center justify-center group-hover:scale-110 transition-transform">
                          <Icon className="w-5 h-5 text-white" />
                        </div>
                        <div className="flex-1">
                          <p className="text-white text-sm">
                            {activity.description}
                          </p>
                          <p className="text-gray-400 text-xs mt-1">
                            {activity.time}
                          </p>
                        </div>
                      </div>
                    );
                  })}
                </div>
              </div>

              {/* Quick Actions */}
              <div className="card mt-6">
                <h3 className="text-lg font-semibold text-white mb-4">
                  Quick Actions
                </h3>
                <div className="space-y-3">
                  <Link
                    href="/mint"
                    className="flex items-center space-x-3 p-3 glass rounded-xl hover-lift group"
                  >
                    <Plus className="w-5 h-5 text-purple-400" />
                    <span className="text-white">Mint New Content</span>
                  </Link>
                  <Link
                    href="/monitoring"
                    className="flex items-center space-x-3 p-3 glass rounded-xl hover-lift group"
                  >
                    <Activity className="w-5 h-5 text-cyan-400" />
                    <span className="text-white">View Monitoring</span>
                  </Link>
                  <Link
                    href="/marketplace"
                    className="flex items-center space-x-3 p-3 glass rounded-xl hover-lift group"
                  >
                    <Globe className="w-5 h-5 text-green-400" />
                    <span className="text-white">Browse Marketplace</span>
                  </Link>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}
