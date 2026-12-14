export default {
  base: '/',
  build: {
    assetsInlineLimit: 0,
    sourcemap: false
  },
  pwa: {
    workbox: {
      maximumFileSizeToCacheInBytes: 3000000
    }
  }
};
