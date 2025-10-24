/** @type {import('next').NextConfig} */
const nextConfig = {
  // Disable Turbopack completely to avoid errors
  experimental: {
    // Remove invalid turbo config
  },
  // Allow cross-origin requests
  async headers() {
    return [
      {
        source: "/_next/:path*",
        headers: [
          {
            key: "Access-Control-Allow-Origin",
            value: "*",
          },
        ],
      },
    ];
  },
};

module.exports = nextConfig;
