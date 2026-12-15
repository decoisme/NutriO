/** @type {import('next').NextConfig} */
const nextConfig = {
  reactStrictMode: true,
  images: {
    remotePatterns: [
      {
        protocol: 'https',
        hostname: 'nutrio-backend-31c2.onrender.com',
      },
      {
        protocol: 'http',
        hostname: 'localhost',
        port: '8000',
      },
    ],
  },
  // Production optimizations
  compress: true,
  poweredByHeader: false,
  // NEXT_PUBLIC_* variables are automatically available in browser
  // No need to explicitly define them in env config
}

module.exports = nextConfig
