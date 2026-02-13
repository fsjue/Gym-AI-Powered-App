# Formaxxing — React Native App

Phase 1: basic project structure. Vision Camera and Skia in later phases.

## Setup

This folder is a **skeleton**. To get a full React Native project:

1. **Option A — Use React Native CLI (recommended)**  
   From the repo root (one level up):
   ```bash
   npx @react-native-community/cli@latest init FormaxxingApp --directory mobile-temp --skip-git-init
   ```
   Then copy over from `mobile-temp` any native files (e.g. `android/`, `ios/`) into this `mobile/` folder, merge `package.json` if needed, and remove `mobile-temp`.

2. **Option B — Start from this skeleton**  
   ```bash
   cd mobile
   npm install
   npx react-native init FormaxxingApp --directory ../mobile-rn
   ```
   Then merge the generated `android/` and `ios/` from `../mobile-rn` into this `mobile/` directory.

After you have `android/` and `ios/` in place:

```bash
cd mobile
npm install
npm start
# In another terminal: npm run ios  or  npm run android
```

## Adding Vision Camera (Phase 1 / 3)

When ready for `react-native-vision-camera`:

```bash
npm install react-native-vision-camera react-native-reanimated
```

- Add Reanimated plugin to `babel.config.js` (see comment there).
- Configure iOS: `ios/FormaxxingApp/Info.plist` — add `NSCameraUsageDescription` and (if needed) `NSMicrophoneUsageDescription`.
- Configure Android: `android/app/src/main/AndroidManifest.xml` — add camera permission.
- Rebuild native projects.

## Folder structure

- `src/screens/` — Screen components
- `src/components/` — Reusable UI (e.g. skeleton overlay later)
- `src/store/` — Zustand stores
- `src/types/` — Shared TypeScript types
