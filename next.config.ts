import type { NextConfig } from "next";

const nextConfig: NextConfig = {
  poweredByHeader: false,
  // Arena's proxied preview uses a dynamic *.e2b.app host for the Next.js dev client.
  allowedDevOrigins: ["*.e2b.app"],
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
