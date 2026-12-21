import type { NextConfig } from "next";

const nextConfig: NextConfig = {
  poweredByHeader: false,
  agentRules: false,
  experimental: { agentUpgrade: false },
  images: {
    formats: ["image/avif", "image/webp"],
  },
  // Keep the filesystem-discovered chapter JSON available in Vercel's dynamic route bundle.
  outputFileTracingIncludes: {
    "/chapters/[chapter]": ["./src/data/chapters/**/*.json"],
  },
};

export default nextConfig;
