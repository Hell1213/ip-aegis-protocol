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
  Brain,
  Monitor,
  Coins,
} from "lucide-react";
import Link from "next/link";
import Navigation from "@/components/Navigation";

export default function HomePage() {
  const { address, isConnected } = useAccount();

  // Mock data
  const stats = [
    {
      label: "IP-NFTs Minted",
      value: "10,000+",
      icon: Shield,
      change: "+2,000 this month",
      color: "from-purple-500 to-pink-500",
    },
    {
      label: "Active Users",
      value: "5,000+",
      icon: Users,
      change: "+500 this week",
      color: "from-blue-500 to-cyan-500",
    },
    {
      label: "Royalties Paid",
      value: "$2.5M+",
      icon: DollarSign,
      change: "+15% this month",
      color: "from-green-500 to-emerald-500",
    },
    {
      label: "Content Protected",
      value: "50,000+",
      icon: Lock,
      change: "+5,000 this month",
      color: "from-orange-500 to-red-500",
    },
  ];

  const features = [
    {
      title: "AI-Powered Analysis",
      description:
        "Advanced AI algorithms analyze your content for uniqueness, authenticity, and commercial viability using cutting-edge machine learning.",
      icon: Brain,
      color: "from-purple-500 to-pink-500",
    },
    {
      title: "Real-time Monitoring",
      description:
        "Continuous monitoring across the web to detect unauthorized use of your content with instant alerts and evidence collection.",
      icon: Monitor,
      color: "from-blue-500 to-cyan-500",
    },
    {
      title: "Automatic Royalties",
      description:
        "Smart contracts automatically distribute royalties to creators and collaborators based on predefined terms and usage.",
      icon: Coins,
      color: "from-green-500 to-emerald-500",
    },
  ];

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

      {/* Hero Section */}
      <section className="section-spacing">
        <div className="container-responsive">
          <div className="text-center mb-responsive">
            <h1 className="text-responsive-3xl font-bold text-white mb-6 font-orbitron">
              Aegis Protocol
            </h1>
            <p className="text-responsive-xl text-gray-300 max-w-4xl mx-auto leading-relaxed">
              The future of intellectual property protection. Secure your
              AI-generated content with blockchain technology and AI-powered
              monitoring.
            </p>
          </div>

          <div className="flex flex-col sm:flex-row gap-4 justify-center items-center mb-responsive">
            <Link
              href="/mint"
              className="btn-primary btn-responsive rounded-xl font-semibold hover-lift group inline-flex items-center"
            >
              <Plus className="w-5 h-5 mr-2" />
              Start Protecting Content
              <ArrowRight className="w-5 h-5 ml-2 group-hover:translate-x-1 transition-transform" />
            </Link>
            <Link
              href="/marketplace"
              className="glass border border-gray-600 text-white btn-responsive rounded-xl font-semibold hover-lift group inline-flex items-center"
            >
              <Globe className="w-5 h-5 mr-2" />
              Explore Marketplace
              <ArrowRight className="w-5 h-5 ml-2 group-hover:translate-x-1 transition-transform" />
            </Link>
          </div>
        </div>
      </section>

      {/* Stats Section */}
      <section className="section-spacing bg-gradient-to-r from-purple-500/5 to-cyan-500/5">
        <div className="container-responsive">
          <div className="grid-responsive">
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
        </div>
      </section>

      {/* Features Section */}
      <section className="section-spacing">
        <div className="container-responsive">
          <div className="text-center mb-responsive">
            <h2 className="text-responsive-2xl font-bold text-white mb-6 font-orbitron">
              Revolutionary <span className="gradient-text">Features</span>
            </h2>
            <p className="text-lg text-gray-300 max-w-3xl mx-auto leading-relaxed">
              Cutting-edge technology that protects your creative work like
              never before
            </p>
          </div>

          <div className="grid-responsive">
            {features.map((feature, index) => {
              const Icon = feature.icon;
              return (
                <div key={index} className="card group hover-lift">
                  <div
                    className={`inline-flex items-center justify-center w-16 h-16 bg-gradient-to-br ${feature.color} rounded-2xl mb-6 group-hover:scale-110 transition-transform`}
                  >
                    <Icon className="w-8 h-8 text-white" />
                  </div>
                  <h3 className="text-xl font-semibold text-white mb-4 font-orbitron">
                    {feature.title}
                  </h3>
                  <p className="text-gray-300 leading-relaxed">
                    {feature.description}
                  </p>
                </div>
              );
            })}
          </div>
        </div>
      </section>

      {/* CTA Section */}
      <section className="section-spacing bg-gradient-to-r from-purple-500/10 to-cyan-500/10">
        <div className="container-responsive">
          <div className="text-center">
            <h2 className="text-responsive-2xl font-bold text-white mb-6 font-orbitron">
              Ready to Protect Your{" "}
              <span className="gradient-text">Content?</span>
            </h2>
            <p className="text-lg text-gray-300 mb-8 max-w-2xl mx-auto leading-relaxed">
              Join thousands of creators who trust Aegis Protocol to protect
              their intellectual property
            </p>
            <div className="flex flex-col sm:flex-row gap-4 justify-center items-center">
              <Link
                href="/mint"
                className="btn-primary btn-responsive rounded-xl font-semibold hover-lift group inline-flex items-center"
              >
                <Sparkles className="w-5 h-5 mr-2" />
                Start Minting Now
                <ArrowRight className="w-5 h-5 ml-2 group-hover:translate-x-1 transition-transform" />
              </Link>
              <Link
                href="/dashboard"
                className="glass border border-gray-600 text-white btn-responsive rounded-xl font-semibold hover-lift group inline-flex items-center"
              >
                <Eye className="w-5 h-5 mr-2" />
                View Dashboard
                <ArrowRight className="w-5 h-5 ml-2 group-hover:translate-x-1 transition-transform" />
              </Link>
            </div>
          </div>
        </div>
      </section>

      {/* Footer */}
      <footer className="py-8 border-t border-gray-800">
        <div className="container-responsive">
          <div className="text-center">
            <div className="flex items-center justify-center mb-4">
              <div className="w-8 h-8 bg-gradient-to-br from-purple-500 to-cyan-500 rounded-lg flex items-center justify-center mr-3">
                <Shield className="w-5 h-5 text-white" />
              </div>
              <span className="text-xl font-bold gradient-text font-orbitron">
                Aegis Protocol
              </span>
            </div>
            <p className="text-gray-400 text-sm">
              © 2024 Aegis Protocol. All rights reserved.
            </p>
          </div>
        </div>
      </footer>
    </div>
  );
}
