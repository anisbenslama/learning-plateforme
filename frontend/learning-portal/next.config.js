/** @type {import('next').NextConfig} */
const nextConfig = {
  reactStrictMode: true,
  swcMinify: true,
  images: {
    domains: ['localhost', 'minio'],
  },
  async rewrites() {
    return [
      {
        source: '/api/courses/:path*',
        destination: 'http://course-service:8000/:path*',
      },
      {
        source: '/api/auth/:path*',
        destination: 'http://user-service:3001/api/auth/:path*',
      },
      {
        source: '/api/analytics/:path*',
        destination: 'http://analytics-service:8002/:path*',
      },
      {
        source: '/api/ai-tutor/:path*',
        destination: 'http://ai-tutor-service:8003/:path*',
      },
    ];
  },
};

module.exports = nextConfig;
