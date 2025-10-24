"use client";

import { useState } from "react";
import { ConnectButton } from "@rainbow-me/rainbowkit";
import { useAccount } from "wagmi";
import {
  Shield,
  Search,
  Filter,
  Star,
  Eye,
  DollarSign,
  Clock,
  Zap,
  Lock,
  Globe,
  Sparkles,
  ArrowRight,
  Heart,
  Share2,
} from "lucide-react";
import Link from "next/link";
import Navigation from "@/components/Navigation";

export default function MarketplacePage() {
  const { isConnected } = useAccount();
  const [searchTerm, setSearchTerm] = useState("");
  const [selectedCategory, setSelectedCategory] = useState("all");

  // Mock data
  const categories = [
    { id: "all", name: "All", icon: Globe },
    { id: "images", name: "Images", icon: Eye },
    { id: "videos", name: "Videos", icon: Zap },
    { id: "audio", name: "Audio", icon: Lock },
    { id: "3d", name: "3D Models", icon: Sparkles },
  ];

  const featuredNFTs = [
    {
      id: 1,
      name: "Cosmic Dreams",
      creator: "0x1234...5678",
      price: "0.5 ETH",
      category: "images",
      thumbnail: "/api/placeholder/300/300",
      rating: 4.8,
      likes: 124,
      isFeatured: true,
    },
    {
      id: 2,
      name: "Neural Symphony",
      creator: "0xabcd...efgh",
      price: "1.2 ETH",
      category: "audio",
      thumbnail: "/api/placeholder/300/300",
      rating: 4.9,
      likes: 89,
      isFeatured: true,
    },
    {
      id: 3,
      name: "Digital Architecture",
      creator: "0x9876...5432",
      price: "2.1 ETH",
      category: "3d",
      thumbnail: "/api/placeholder/300/300",
      rating: 4.7,
      likes: 156,
      isFeatured: true,
    },
  ];

  const allNFTs = [
    ...featuredNFTs,
    {
      id: 4,
      name: "Abstract Patterns",
      creator: "0x1111...2222",
      price: "0.3 ETH",
      category: "images",
      thumbnail: "/api/placeholder/300/300",
      rating: 4.5,
      likes: 67,
    },
    {
      id: 5,
      name: "Ambient Soundscape",
      creator: "0x3333...4444",
      price: "0.8 ETH",
      category: "audio",
      thumbnail: "/api/placeholder/300/300",
      rating: 4.6,
      likes: 92,
    },
    {
      id: 6,
      name: "Virtual Sculpture",
      creator: "0x5555...6666",
      price: "1.5 ETH",
      category: "3d",
      thumbnail: "/api/placeholder/300/300",
      rating: 4.8,
      likes: 134,
    },
  ];

  const filteredNFTs = allNFTs.filter((nft) => {
    const matchesSearch =
      nft.name.toLowerCase().includes(searchTerm.toLowerCase()) ||
      nft.creator.toLowerCase().includes(searchTerm.toLowerCase());
    const matchesCategory =
      selectedCategory === "all" || nft.category === selectedCategory;
    return matchesSearch && matchesCategory;
  });

  if (!isConnected) {
    return (
      <div className="min-h-screen relative overflow-hidden">
        <Navigation />
        <div className="flex items-center justify-center min-h-screen pt-16 px-4">
          <div className="max-w-md mx-auto text-center glass-strong rounded-3xl p-12 relative">
            <div className="absolute inset-0 bg-gradient-to-r from-purple-500/10 to-cyan-500/10 rounded-3xl"></div>
            <div className="relative z-10">
              <div className="w-20 h-20 bg-gradient-to-br from-purple-500 to-cyan-500 rounded-2xl flex items-center justify-center mx-auto mb-6 animate-pulse-glow">
                <Globe className="h-10 w-10 text-white" />
              </div>
              <h1 className="text-3xl font-bold mb-4 text-white font-orbitron">
                Connect Your Wallet
              </h1>
              <p className="text-gray-300 mb-8 leading-relaxed">
                Connect your wallet to browse and purchase IP-NFTs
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
          {/* Header */}
          <div className="text-center mb-20">
            <h1 className="text-5xl md:text-6xl font-bold text-white mb-8 font-orbitron">
              IP-NFT <span className="gradient-text">Marketplace</span>
            </h1>
            <p className="text-xl text-gray-300 max-w-3xl mx-auto leading-relaxed">
              Discover, trade, and license unique intellectual property NFTs
              from creators worldwide
            </p>
          </div>

          {/* Search and Filters */}
          <div className="mb-20">
            <div className="glass-strong rounded-2xl p-8">
              <div className="flex flex-col md:flex-row gap-4">
                <div className="flex-1 relative">
                  <Search className="absolute left-4 top-1/2 transform -translate-y-1/2 w-5 h-5 text-gray-400" />
                  <input
                    type="text"
                    placeholder="Search IP-NFTs, creators, or keywords..."
                    value={searchTerm}
                    onChange={(e) => setSearchTerm(e.target.value)}
                    className="w-full pl-12 pr-4 py-3 glass border border-gray-600 rounded-xl text-white bg-transparent focus:border-purple-500 focus:outline-none placeholder-gray-500"
                  />
                </div>
                <div className="flex gap-2">
                  {categories.map((category) => {
                    const Icon = category.icon;
                    return (
                      <button
                        key={category.id}
                        onClick={() => setSelectedCategory(category.id)}
                        className={`flex items-center space-x-2 px-4 py-3 rounded-xl transition-all duration-300 ${
                          selectedCategory === category.id
                            ? "bg-purple-500 text-white"
                            : "glass border border-gray-600 text-gray-300 hover:border-purple-400 hover:text-white"
                        }`}
                      >
                        <Icon className="w-4 h-4" />
                        <span className="font-medium">{category.name}</span>
                      </button>
                    );
                  })}
                </div>
              </div>
            </div>
          </div>

          {/* Featured Section */}
          <div className="mb-16">
            <div className="flex items-center justify-between mb-8">
              <h2 className="text-3xl font-bold text-white font-orbitron">
                Featured IP-NFTs
              </h2>
              <div className="flex items-center space-x-2 text-purple-400">
                <Sparkles className="w-5 h-5" />
                <span className="text-sm font-medium">Trending Now</span>
              </div>
            </div>

            <div className="grid md:grid-cols-2 lg:grid-cols-3 gap-8">
              {featuredNFTs.map((nft) => (
                <div
                  key={nft.id}
                  className="card group hover-lift relative overflow-hidden"
                >
                  <div className="absolute top-4 right-4 z-10">
                    <div className="bg-gradient-to-r from-purple-500 to-cyan-500 text-white px-3 py-1 rounded-full text-xs font-semibold">
                      Featured
                    </div>
                  </div>

                  <div className="aspect-square bg-gradient-to-br from-purple-500/20 to-cyan-500/20 rounded-2xl mb-4 flex items-center justify-center group-hover:scale-105 transition-transform">
                    <Shield className="w-16 h-16 text-purple-400" />
                  </div>

                  <div className="space-y-3">
                    <div className="flex items-start justify-between">
                      <h3 className="text-xl font-semibold text-white group-hover:text-purple-300 transition-colors">
                        {nft.name}
                      </h3>
                      <div className="flex items-center space-x-1">
                        <Star className="w-4 h-4 text-yellow-400 fill-current" />
                        <span className="text-sm text-gray-400">
                          {nft.rating}
                        </span>
                      </div>
                    </div>

                    <div className="flex items-center justify-between text-sm text-gray-400">
                      <span>by {nft.creator}</span>
                      <div className="flex items-center space-x-1">
                        <Heart className="w-4 h-4" />
                        <span>{nft.likes}</span>
                      </div>
                    </div>

                    <div className="flex items-center justify-between">
                      <div className="text-2xl font-bold text-white font-orbitron">
                        {nft.price}
                      </div>
                      <div className="flex space-x-2">
                        <button className="p-2 glass rounded-lg hover:bg-purple-500/20 transition-colors">
                          <Share2 className="w-4 h-4 text-gray-400" />
                        </button>
                        <button className="p-2 glass rounded-lg hover:bg-purple-500/20 transition-colors">
                          <Heart className="w-4 h-4 text-gray-400" />
                        </button>
                      </div>
                    </div>

                    <button className="w-full btn-primary py-3 rounded-xl font-semibold hover-lift group">
                      <Lock className="w-4 h-4 mr-2 inline group-hover:animate-pulse" />
                      License Now
                    </button>
                  </div>
                </div>
              ))}
            </div>
          </div>

          {/* All IP-NFTs */}
          <div>
            <div className="flex items-center justify-between mb-8">
              <h2 className="text-3xl font-bold text-white font-orbitron">
                All IP-NFTs
              </h2>
              <div className="text-sm text-gray-400">
                {filteredNFTs.length} items found
              </div>
            </div>

            <div className="grid md:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4 gap-6">
              {filteredNFTs.map((nft) => (
                <div key={nft.id} className="card group hover-lift">
                  <div className="aspect-square bg-gradient-to-br from-gray-800 to-gray-700 rounded-2xl mb-4 flex items-center justify-center group-hover:scale-105 transition-transform">
                    <Shield className="w-12 h-12 text-gray-400" />
                  </div>

                  <div className="space-y-3">
                    <div className="flex items-start justify-between">
                      <h3 className="text-lg font-semibold text-white group-hover:text-purple-300 transition-colors">
                        {nft.name}
                      </h3>
                      <div className="flex items-center space-x-1">
                        <Star className="w-4 h-4 text-yellow-400 fill-current" />
                        <span className="text-sm text-gray-400">
                          {nft.rating}
                        </span>
                      </div>
                    </div>

                    <div className="flex items-center justify-between text-sm text-gray-400">
                      <span>by {nft.creator}</span>
                      <div className="flex items-center space-x-1">
                        <Heart className="w-4 h-4" />
                        <span>{nft.likes}</span>
                      </div>
                    </div>

                    <div className="flex items-center justify-between">
                      <div className="text-xl font-bold text-white font-orbitron">
                        {nft.price}
                      </div>
                      <div className="flex space-x-2">
                        <button className="p-2 glass rounded-lg hover:bg-purple-500/20 transition-colors">
                          <Eye className="w-4 h-4 text-gray-400" />
                        </button>
                        <button className="p-2 glass rounded-lg hover:bg-purple-500/20 transition-colors">
                          <Heart className="w-4 h-4 text-gray-400" />
                        </button>
                      </div>
                    </div>

                    <button className="w-full glass border border-purple-500/30 text-white py-2 rounded-xl font-semibold hover-lift group">
                      <DollarSign className="w-4 h-4 mr-2 inline group-hover:animate-pulse" />
                      License
                    </button>
                  </div>
                </div>
              ))}
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}
