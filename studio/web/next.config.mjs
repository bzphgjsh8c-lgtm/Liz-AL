// Bound build parallelism and avoid retaining a second copy of the webpack graph.
export default {
  outputFileTracingRoot: import.meta.dirname,
  experimental: {cpus: 1},
  webpack(config) {
    config.cache = false;
    return config;
  },
};
