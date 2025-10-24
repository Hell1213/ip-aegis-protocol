"use client";

import { useState } from "react";
import { useAccount } from "wagmi";
import { ConnectButton } from "@rainbow-me/rainbowkit";
import {
  Upload,
  Shield,
  Bot,
  DollarSign,
  CheckCircle,
  Sparkles,
  Zap,
  Eye,
  Lock,
} from "lucide-react";
import { useDropzone } from "react-dropzone";
import Navigation from "@/components/Navigation";

const steps = [
  {
    id: 1,
    name: "Upload Asset",
    icon: Upload,
    description: "Upload your creative content",
  },
  {
    id: 2,
    name: "AI Analysis",
    icon: Bot,
    description: "AI analyzes and extracts metadata",
  },
  {
    id: 3,
    name: "Set Terms",
    icon: DollarSign,
    description: "Configure licensing terms",
  },
  { id: 4, name: "Mint NFT", icon: Shield, description: "Mint your IP-NFT" },
];

export default function MintPage() {
  const { isConnected } = useAccount();
  const [currentStep, setCurrentStep] = useState(1);
  const [uploadedFile, setUploadedFile] = useState<File | null>(null);
  const [analysis, setAnalysis] = useState<any>(null);
  const [isAnalyzing, setIsAnalyzing] = useState(false);

  const onDrop = (acceptedFiles: File[]) => {
    const file = acceptedFiles[0];
    if (file) {
      setUploadedFile(file);
      setCurrentStep(2);
      // Simulate AI analysis
      setIsAnalyzing(true);
      setTimeout(() => {
        setAnalysis({
          assetType: "image",
          dimensions: { width: 1024, height: 1024 },
          style: "digital art",
          colors: ["#3b82f6", "#8b5cf6", "#06b6d4"],
          aiModel: "Midjourney v6",
          commercialViability: 85,
          suggestedLicense: "commercial",
          estimatedValue: 150,
        });
        setIsAnalyzing(false);
        setCurrentStep(3);
      }, 3000);
    }
  };

  const { getRootProps, getInputProps, isDragActive } = useDropzone({
    onDrop,
    accept: {
      "image/*": [".png", ".jpg", ".jpeg", ".gif", ".webp"],
      "video/*": [".mp4", ".mov", ".avi"],
      "audio/*": [".mp3", ".wav", ".flac"],
    },
    maxSize: 100 * 1024 * 1024, // 100MB
    multiple: false,
  });

  if (!isConnected) {
    return (
      <div className="min-h-screen relative overflow-hidden">
        <Navigation />
        <div className="flex items-center justify-center min-h-screen pt-20 px-4">
          <div className="max-w-md mx-auto text-center glass-strong rounded-3xl p-8 relative">
            <div className="absolute inset-0 bg-gradient-to-r from-purple-500/10 to-cyan-500/10 rounded-3xl"></div>
            <div className="relative z-10">
              <div className="w-20 h-20 bg-gradient-to-br from-purple-500 to-cyan-500 rounded-2xl flex items-center justify-center mx-auto mb-6 animate-pulse-glow">
                <Shield className="h-10 w-10 text-white" />
              </div>
              <h1 className="text-3xl font-bold mb-4 text-white font-orbitron">
                Connect Your Wallet
              </h1>
              <p className="text-gray-300 mb-8 leading-relaxed">
                You need to connect your wallet to mint IP-NFTs and protect your
                content.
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

      <div className="pt-20 pb-16 px-4 sm:px-6 lg:px-8">
        <div className="container-responsive">
          {/* Header */}
          <div className="text-center mb-responsive">
            <h1 className="text-responsive-3xl font-bold text-white mb-6 font-orbitron">
              Mint Your <span className="gradient-text">IP-NFT</span>
            </h1>
            <p className="text-responsive-xl text-gray-300 max-w-3xl mx-auto leading-relaxed">
              Transform your creative content into protected intellectual
              property with blockchain technology
            </p>
          </div>

          {/* Progress Steps */}
          <div className="mb-responsive">
            <div className="flex flex-col sm:flex-row items-center justify-between gap-4 sm:gap-8">
              {steps.map((step, index) => {
                const Icon = step.icon;
                const isActive = currentStep === step.id;
                const isCompleted = currentStep > step.id;

                return (
                  <div
                    key={step.id}
                    className="flex flex-col items-center group flex-1"
                  >
                    <div
                      className={`flex items-center justify-center w-12 h-12 sm:w-16 sm:h-16 rounded-2xl border-2 transition-all duration-300 ${
                        isActive
                          ? "border-purple-500 bg-purple-500 text-white animate-pulse-glow"
                          : isCompleted
                            ? "border-green-500 bg-green-500 text-white"
                            : "border-gray-600 bg-gray-800 text-gray-400 group-hover:border-purple-400 group-hover:text-purple-400"
                      }`}
                    >
                      {isCompleted ? (
                        <CheckCircle className="h-6 w-6 sm:h-8 sm:w-8" />
                      ) : (
                        <Icon className="h-6 w-6 sm:h-8 sm:w-8" />
                      )}
                    </div>
                    <div className="mt-4 text-center">
                      <div
                        className={`text-sm font-medium ${
                          isActive
                            ? "text-purple-400"
                            : isCompleted
                              ? "text-green-400"
                              : "text-gray-400"
                        }`}
                      >
                        {step.name}
                      </div>
                      <div className="text-xs text-gray-500 mt-1 hidden sm:block">
                        {step.description}
                      </div>
                    </div>
                    {index < steps.length - 1 && (
                      <div
                        className={`hidden sm:block w-16 h-0.5 mt-8 ${
                          currentStep > step.id ? "bg-green-500" : "bg-gray-600"
                        }`}
                      />
                    )}
                  </div>
                );
              })}
            </div>
          </div>

          {/* Step Content */}
          <div className="glass-strong rounded-3xl p-responsive relative overflow-hidden">
            <div className="absolute inset-0 bg-gradient-to-r from-purple-500/5 to-cyan-500/5"></div>
            <div className="relative z-10">
              {currentStep === 1 && (
                <div>
                  <div className="text-center mb-responsive">
                    <h2 className="text-responsive-2xl font-bold text-white mb-6 font-orbitron">
                      Upload Your Asset
                    </h2>
                    <p className="text-lg text-gray-300 leading-relaxed">
                      Upload your creative content to begin the protection
                      process
                    </p>
                  </div>

                  <div
                    {...getRootProps()}
                    className={`border-2 border-dashed rounded-2xl p-8 sm:p-12 lg:p-16 text-center cursor-pointer transition-all duration-300 hover-lift ${
                      isDragActive
                        ? "border-purple-500 bg-purple-500/10 animate-pulse-glow"
                        : "border-gray-600 hover:border-purple-400 hover:bg-purple-500/5"
                    }`}
                  >
                    <input {...getInputProps()} />
                    <div className="w-20 h-20 sm:w-24 sm:h-24 lg:w-28 lg:h-28 bg-gradient-to-br from-purple-500 to-cyan-500 rounded-2xl flex items-center justify-center mx-auto mb-6 animate-float">
                      <Upload className="w-10 h-10 sm:w-12 sm:h-12 lg:w-14 lg:h-14 text-white" />
                    </div>
                    <p className="text-lg sm:text-xl lg:text-2xl font-semibold mb-4 text-white">
                      {isDragActive
                        ? "Drop your file here"
                        : "Drag & drop your file here"}
                    </p>
                    <p className="text-gray-300 mb-6 text-base sm:text-lg">
                      or click to browse (max 100MB)
                    </p>
                    <div className="flex flex-wrap justify-center gap-2 sm:gap-3 text-sm text-gray-400">
                      <span className="px-3 py-1 sm:px-4 sm:py-2 bg-gray-800 rounded-full">
                        Images
                      </span>
                      <span className="px-3 py-1 sm:px-4 sm:py-2 bg-gray-800 rounded-full">
                        Videos
                      </span>
                      <span className="px-3 py-1 sm:px-4 sm:py-2 bg-gray-800 rounded-full">
                        Audio
                      </span>
                      <span className="px-3 py-1 sm:px-4 sm:py-2 bg-gray-800 rounded-full">
                        3D Models
                      </span>
                      <span className="px-3 py-1 sm:px-4 sm:py-2 bg-gray-800 rounded-full">
                        Code
                      </span>
                    </div>
                  </div>
                </div>
              )}

              {currentStep === 2 && (
                <div>
                  <div className="text-center mb-responsive">
                    <h2 className="text-responsive-2xl font-bold text-white mb-6 font-orbitron">
                      AI Analysis
                    </h2>
                    <p className="text-lg text-gray-300 leading-relaxed">
                      Our AI is analyzing your content for uniqueness and
                      authenticity
                    </p>
                  </div>

                  {isAnalyzing ? (
                    <div className="text-center py-16">
                      <div className="w-24 h-24 bg-gradient-to-br from-purple-500 to-cyan-500 rounded-2xl flex items-center justify-center mx-auto mb-8 animate-pulse-glow">
                        <Bot className="w-12 h-12 text-white animate-bounce" />
                      </div>
                      <div className="spinner mx-auto mb-6"></div>
                      <p className="text-xl text-white mb-2">
                        Analyzing your asset with AI...
                      </p>
                      <p className="text-gray-300">
                        Extracting metadata, generating perceptual hash, and
                        suggesting license terms
                      </p>
                    </div>
                  ) : analysis ? (
                    <div className="space-y-8">
                      <div className="grid grid-cols-1 lg:grid-cols-2 gap-8">
                        <div className="card">
                          <h3 className="text-xl font-semibold mb-4 text-white flex items-center">
                            <Eye className="w-5 h-5 mr-2 text-purple-400" />
                            Asset Details
                          </h3>
                          <div className="space-y-3 text-sm">
                            <div className="flex justify-between">
                              <span className="text-gray-400">Type:</span>
                              <span className="text-white">
                                {analysis.assetType}
                              </span>
                            </div>
                            <div className="flex justify-between">
                              <span className="text-gray-400">Dimensions:</span>
                              <span className="text-white">
                                {analysis.dimensions.width} ×{" "}
                                {analysis.dimensions.height}
                              </span>
                            </div>
                            <div className="flex justify-between">
                              <span className="text-gray-400">Style:</span>
                              <span className="text-white">
                                {analysis.style}
                              </span>
                            </div>
                            <div className="flex justify-between">
                              <span className="text-gray-400">AI Model:</span>
                              <span className="text-white">
                                {analysis.aiModel}
                              </span>
                            </div>
                          </div>
                        </div>

                        <div className="card">
                          <h3 className="text-xl font-semibold mb-4 text-white flex items-center">
                            <Sparkles className="w-5 h-5 mr-2 text-cyan-400" />
                            Analysis Results
                          </h3>
                          <div className="space-y-3 text-sm">
                            <div className="flex justify-between">
                              <span className="text-gray-400">
                                Commercial Viability:
                              </span>
                              <span className="text-green-400">
                                {analysis.commercialViability}%
                              </span>
                            </div>
                            <div className="flex justify-between">
                              <span className="text-gray-400">
                                Suggested License:
                              </span>
                              <span className="text-white">
                                {analysis.suggestedLicense}
                              </span>
                            </div>
                            <div className="flex justify-between">
                              <span className="text-gray-400">
                                Estimated Value:
                              </span>
                              <span className="text-yellow-400">
                                ${analysis.estimatedValue}
                              </span>
                            </div>
                          </div>
                        </div>
                      </div>

                      <div className="flex flex-col sm:flex-row gap-4 justify-center">
                        <button
                          onClick={() => setCurrentStep(3)}
                          className="btn-primary btn-responsive rounded-xl font-semibold hover-lift"
                        >
                          Continue to Terms
                        </button>
                        <button
                          onClick={() => setCurrentStep(1)}
                          className="glass border border-gray-600 text-white btn-responsive rounded-xl font-semibold hover-lift"
                        >
                          Upload Different File
                        </button>
                      </div>
                    </div>
                  ) : null}
                </div>
              )}

              {currentStep === 3 && (
                <div>
                  <div className="text-center mb-responsive">
                    <h2 className="text-responsive-2xl font-bold text-white mb-6 font-orbitron">
                      Set License Terms
                    </h2>
                    <p className="text-lg text-gray-300 leading-relaxed">
                      Configure how others can use your content
                    </p>
                  </div>

                  <div className="max-w-2xl mx-auto space-y-8">
                    <div className="card">
                      <label className="block text-lg font-semibold mb-4 text-white">
                        License Type
                      </label>
                      <select className="w-full glass border border-gray-600 rounded-xl px-4 py-3 text-white bg-transparent focus:border-purple-500 focus:outline-none">
                        <option value="personal" className="bg-gray-800">
                          Personal Use Only
                        </option>
                        <option value="commercial" className="bg-gray-800">
                          Commercial Use
                        </option>
                        <option value="exclusive" className="bg-gray-800">
                          Exclusive Rights
                        </option>
                      </select>
                    </div>

                    <div className="card">
                      <label className="block text-lg font-semibold mb-4 text-white">
                        Royalty Percentage
                      </label>
                      <input
                        type="range"
                        min="0"
                        max="10"
                        step="0.5"
                        defaultValue="5"
                        className="w-full h-3 bg-gray-700 rounded-lg appearance-none cursor-pointer slider mb-4"
                      />
                      <div className="text-sm text-gray-400">
                        5% royalty on secondary sales
                      </div>
                    </div>

                    <div className="card">
                      <label className="block text-lg font-semibold mb-4 text-white">
                        Collaborators (Optional)
                      </label>
                      <input
                        type="text"
                        placeholder="Enter wallet addresses separated by commas"
                        className="w-full glass border border-gray-600 rounded-xl px-4 py-3 text-white bg-transparent focus:border-purple-500 focus:outline-none placeholder-gray-500"
                      />
                    </div>

                    <div className="flex flex-col sm:flex-row gap-4 justify-center">
                      <button
                        onClick={() => setCurrentStep(4)}
                        className="btn-primary btn-responsive rounded-xl font-semibold hover-lift"
                      >
                        Review & Mint
                      </button>
                      <button
                        onClick={() => setCurrentStep(2)}
                        className="glass border border-gray-600 text-white btn-responsive rounded-xl font-semibold hover-lift"
                      >
                        Back to Analysis
                      </button>
                    </div>
                  </div>
                </div>
              )}

              {currentStep === 4 && (
                <div>
                  <div className="text-center mb-responsive">
                    <h2 className="text-responsive-2xl font-bold text-white mb-6 font-orbitron">
                      Mint Your IP-NFT
                    </h2>
                    <p className="text-lg text-gray-300 leading-relaxed">
                      Review your transaction and mint your protected content
                    </p>
                  </div>

                  <div className="max-w-2xl mx-auto space-y-8">
                    <div className="card">
                      <h3 className="text-xl font-semibold mb-6 text-white flex items-center">
                        <Lock className="w-6 h-6 mr-2 text-purple-400" />
                        Transaction Summary
                      </h3>
                      <div className="space-y-4">
                        <div className="flex justify-between items-center py-2 border-b border-gray-700">
                          <span className="text-gray-400">Gas Fee:</span>
                          <span className="text-white">~$0.05</span>
                        </div>
                        <div className="flex justify-between items-center py-2 border-b border-gray-700">
                          <span className="text-gray-400">IPFS Storage:</span>
                          <span className="text-white">$0.10</span>
                        </div>
                        <div className="flex justify-between items-center py-2 border-b border-gray-700">
                          <span className="text-gray-400">Platform Fee:</span>
                          <span className="text-white">$10.00</span>
                        </div>
                        <div className="flex justify-between items-center py-4 text-lg font-semibold">
                          <span className="text-white">Total:</span>
                          <span className="text-purple-400">$10.15</span>
                        </div>
                      </div>
                    </div>

                    <button className="w-full btn-primary py-4 rounded-xl text-lg font-semibold hover-lift group">
                      <Zap className="w-6 h-6 mr-2 inline group-hover:animate-pulse" />
                      Mint IP-NFT
                    </button>
                  </div>
                </div>
              )}
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}
