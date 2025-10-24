"use client";

import { useState } from "react";
import { ConnectButton } from "@rainbow-me/rainbowkit";
import { useAccount } from "wagmi";
import {
  Shield,
  Eye,
  AlertCircle,
  CheckCircle,
  Clock,
  Zap,
  Lock,
  Globe,
  Sparkles,
  ArrowRight,
  Activity,
  TrendingUp,
  AlertTriangle,
  ShieldCheck,
  Search,
  Filter,
} from "lucide-react";
import Link from "next/link";
import Navigation from "@/components/Navigation";

export default function MonitoringPage() {
  const { isConnected } = useAccount();
  const [selectedFilter, setSelectedFilter] = useState("all");

  // Mock data
  const stats = [
    {
      label: "Total Scans",
      value: "2,847",
      icon: Search,
      change: "+12% this week",
      color: "from-blue-500 to-cyan-500",
    },
    {
      label: "Alerts Found",
      value: "23",
      icon: AlertCircle,
      change: "3 new today",
      color: "from-orange-500 to-red-500",
    },
    {
      label: "Resolved",
      value: "18",
      icon: CheckCircle,
      change: "+5 this week",
      color: "from-green-500 to-emerald-500",
    },
    {
      label: "Protected Assets",
      value: "12",
      icon: Shield,
      change: "All active",
      color: "from-purple-500 to-pink-500",
    },
  ];

  const alerts = [
    {
      id: 1,
      type: "unauthorized_use",
      severity: "high",
      title: "Unauthorized use detected on social media",
      description:
        "Your digital art 'Cosmic Dreams' was found being used without permission on Instagram",
      url: "https://instagram.com/p/example",
      detectedAt: "2 hours ago",
      status: "pending",
      asset: "Cosmic Dreams",
      confidence: 95,
    },
    {
      id: 2,
      type: "similar_content",
      severity: "medium",
      title: "Similar content found",
      description:
        "Content similar to your 'Neural Symphony' audio track detected on YouTube",
      url: "https://youtube.com/watch?v=example",
      detectedAt: "1 day ago",
      status: "investigating",
      asset: "Neural Symphony",
      confidence: 78,
    },
    {
      id: 3,
      type: "license_violation",
      severity: "high",
      title: "License terms violated",
      description:
        "Commercial use of your 3D model detected without proper licensing",
      url: "https://example.com/commercial-use",
      detectedAt: "3 days ago",
      status: "resolved",
      asset: "Digital Architecture",
      confidence: 92,
    },
    {
      id: 4,
      type: "copyright_claim",
      severity: "low",
      title: "Potential copyright claim",
      description:
        "Content similar to your work found in a commercial advertisement",
      url: "https://example.com/ad",
      detectedAt: "1 week ago",
      status: "dismissed",
      asset: "Abstract Patterns",
      confidence: 65,
    },
  ];

  const recentActivity = [
    { action: "New scan completed", time: "5 minutes ago", icon: Search },
    { action: "Alert resolved", time: "1 hour ago", icon: CheckCircle },
    {
      action: "New asset added to monitoring",
      time: "2 hours ago",
      icon: Shield,
    },
    {
      action: "License violation detected",
      time: "4 hours ago",
      icon: AlertTriangle,
    },
    { action: "Weekly report generated", time: "1 day ago", icon: TrendingUp },
  ];

  const getSeverityColor = (severity: string) => {
    switch (severity) {
      case "high":
        return "from-red-500 to-orange-500";
      case "medium":
        return "from-yellow-500 to-orange-500";
      case "low":
        return "from-blue-500 to-cyan-500";
      default:
        return "from-gray-500 to-gray-600";
    }
  };

  const getStatusColor = (status: string) => {
    switch (status) {
      case "pending":
        return "text-orange-400 bg-orange-500/20";
      case "investigating":
        return "text-blue-400 bg-blue-500/20";
      case "resolved":
        return "text-green-400 bg-green-500/20";
      case "dismissed":
        return "text-gray-400 bg-gray-500/20";
      default:
        return "text-gray-400 bg-gray-500/20";
    }
  };

  const filteredAlerts =
    selectedFilter === "all"
      ? alerts
      : alerts.filter((alert) => alert.status === selectedFilter);

  if (!isConnected) {
    return (
      <div className="min-h-screen relative overflow-hidden">
        <Navigation />
        <div className="flex items-center justify-center min-h-screen pt-16 px-4">
          <div className="max-w-md mx-auto text-center glass-strong rounded-3xl p-12 relative">
            <div className="absolute inset-0 bg-gradient-to-r from-purple-500/10 to-cyan-500/10 rounded-3xl"></div>
            <div className="relative z-10">
              <div className="w-20 h-20 bg-gradient-to-br from-purple-500 to-cyan-500 rounded-2xl flex items-center justify-center mx-auto mb-6 animate-pulse-glow">
                <Eye className="h-10 w-10 text-white" />
              </div>
              <h1 className="text-3xl font-bold mb-4 text-white font-orbitron">
                Connect Your Wallet
              </h1>
              <p className="text-gray-300 mb-8 leading-relaxed">
                Connect your wallet to access monitoring dashboard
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

      <div className="pt-32 pb-24 px-4 sm:px-6 lg:px-8">
        <div className="max-w-7xl mx-auto">
          {/* Header */}
          <div className="text-center mb-16">
            <h1 className="text-5xl md:text-6xl font-bold text-white mb-6 font-orbitron">
              Content <span className="gradient-text">Monitoring</span>
            </h1>
            <p className="text-xl text-gray-300 max-w-3xl mx-auto">
              AI-powered monitoring keeps your intellectual property safe across
              the web
            </p>
          </div>

          {/* Stats Grid */}
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-8 mb-16">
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
            {/* Alerts Section */}
            <div className="lg:col-span-2">
              <div className="card">
                <div className="flex items-center justify-between mb-6">
                  <h2 className="text-2xl font-bold text-white font-orbitron">
                    Security Alerts
                  </h2>
                  <div className="flex gap-2">
                    {["all", "pending", "investigating", "resolved"].map(
                      (filter) => (
                        <button
                          key={filter}
                          onClick={() => setSelectedFilter(filter)}
                          className={`px-3 py-1 rounded-full text-sm font-medium transition-colors ${
                            selectedFilter === filter
                              ? "bg-purple-500 text-white"
                              : "glass border border-gray-600 text-gray-300 hover:border-purple-400"
                          }`}
                        >
                          {filter.charAt(0).toUpperCase() + filter.slice(1)}
                        </button>
                      )
                    )}
                  </div>
                </div>

                <div className="space-y-4">
                  {filteredAlerts.map((alert) => (
                    <div
                      key={alert.id}
                      className="glass rounded-xl p-6 hover-lift group"
                    >
                      <div className="flex items-start space-x-4">
                        <div
                          className={`w-12 h-12 bg-gradient-to-br ${getSeverityColor(alert.severity)} rounded-xl flex items-center justify-center group-hover:scale-110 transition-transform`}
                        >
                          <AlertCircle className="w-6 h-6 text-white" />
                        </div>

                        <div className="flex-1">
                          <div className="flex items-start justify-between mb-2">
                            <h3 className="text-lg font-semibold text-white group-hover:text-purple-300 transition-colors">
                              {alert.title}
                            </h3>
                            <div className="flex items-center space-x-2">
                              <span
                                className={`px-2 py-1 rounded-full text-xs font-medium ${getStatusColor(alert.status)}`}
                              >
                                {alert.status}
                              </span>
                              <span className="text-sm text-gray-400">
                                {alert.confidence}%
                              </span>
                            </div>
                          </div>

                          <p className="text-gray-300 mb-3">
                            {alert.description}
                          </p>

                          <div className="flex items-center justify-between text-sm">
                            <div className="flex items-center space-x-4 text-gray-400">
                              <span>Asset: {alert.asset}</span>
                              <span>•</span>
                              <span>{alert.detectedAt}</span>
                            </div>
                            <div className="flex space-x-2">
                              <a
                                href={alert.url}
                                target="_blank"
                                rel="noopener noreferrer"
                                className="text-purple-400 hover:text-purple-300 transition-colors flex items-center"
                              >
                                <Globe className="w-4 h-4 mr-1" />
                                View
                              </a>
                              <button className="text-cyan-400 hover:text-cyan-300 transition-colors">
                                <ShieldCheck className="w-4 h-4" />
                              </button>
                            </div>
                          </div>
                        </div>
                      </div>
                    </div>
                  ))}
                </div>
              </div>
            </div>

            {/* Sidebar */}
            <div className="space-y-6">
              {/* Recent Activity */}
              <div className="card">
                <h3 className="text-xl font-semibold text-white mb-4 font-orbitron">
                  Recent Activity
                </h3>
                <div className="space-y-4">
                  {recentActivity.map((activity, index) => {
                    const Icon = activity.icon;
                    return (
                      <div
                        key={index}
                        className="flex items-start space-x-3 group"
                      >
                        <div className="w-8 h-8 bg-gradient-to-br from-purple-500 to-cyan-500 rounded-lg flex items-center justify-center group-hover:scale-110 transition-transform">
                          <Icon className="w-4 h-4 text-white" />
                        </div>
                        <div className="flex-1">
                          <p className="text-white text-sm">
                            {activity.action}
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
              <div className="card">
                <h3 className="text-lg font-semibold text-white mb-4">
                  Quick Actions
                </h3>
                <div className="space-y-3">
                  <button className="w-full flex items-center space-x-3 p-3 glass rounded-xl hover-lift group">
                    <Search className="w-5 h-5 text-purple-400" />
                    <span className="text-white">Run Manual Scan</span>
                  </button>
                  <button className="w-full flex items-center space-x-3 p-3 glass rounded-xl hover-lift group">
                    <Shield className="w-5 h-5 text-cyan-400" />
                    <span className="text-white">Add New Asset</span>
                  </button>
                  <button className="w-full flex items-center space-x-3 p-3 glass rounded-xl hover-lift group">
                    <Activity className="w-5 h-5 text-green-400" />
                    <span className="text-white">View Reports</span>
                  </button>
                </div>
              </div>

              {/* Monitoring Status */}
              <div className="card">
                <h3 className="text-lg font-semibold text-white mb-4">
                  Monitoring Status
                </h3>
                <div className="space-y-3">
                  <div className="flex items-center justify-between">
                    <span className="text-gray-300">AI Monitoring</span>
                    <div className="flex items-center space-x-2">
                      <div className="w-2 h-2 bg-green-400 rounded-full animate-pulse"></div>
                      <span className="text-green-400 text-sm">Active</span>
                    </div>
                  </div>
                  <div className="flex items-center justify-between">
                    <span className="text-gray-300">Web Scanning</span>
                    <div className="flex items-center space-x-2">
                      <div className="w-2 h-2 bg-green-400 rounded-full animate-pulse"></div>
                      <span className="text-green-400 text-sm">Active</span>
                    </div>
                  </div>
                  <div className="flex items-center justify-between">
                    <span className="text-gray-300">Alert System</span>
                    <div className="flex items-center space-x-2">
                      <div className="w-2 h-2 bg-green-400 rounded-full animate-pulse"></div>
                      <span className="text-green-400 text-sm">Active</span>
                    </div>
                  </div>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}
