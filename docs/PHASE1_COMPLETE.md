# How to Complete Phase 1

Three tasks: **Supabase** → **Railway** → **React Native + Vision Camera**. Do them in this order.

---

## 1. Set up Supabase (DB, Auth, Storage)

1. Go to [supabase.com](https://supabase.com) and sign in. Create a **New project**.
2. Pick org, project name (e.g. `formaxxing`), DB password, and region. Wait for the project to finish provisioning.
3. In the dashboard:
   - **Database:** Note the connection string (Project Settings → Database). You’ll use it later for backend env (e.g. Phase 3).
   - **Auth:** Leave defaults for now. You can enable Email, Google, etc. under Authentication → Providers.
   - **Storage:** Go to Storage and create a bucket, e.g. `videos` (for raw uploads in Phase 3). Set policy to private; you’ll scope access with RLS/Auth later.
4. In **Project Settings → API**, copy:
   - **Project URL**
   - **anon (public) key**

Save these (and the DB password) in a `.env` or password manager. The React Native app will use the URL + anon key; the backend may use the service role key for server-side work later.

**Done when:** You have a Supabase project with Auth and at least one Storage bucket, and you’ve saved URL + anon key.

---

## 2. Deploy FastAPI to Railway

1. Push your code to GitHub (if you haven’t). Ensure the `backend/` folder is in the repo.
2. Go to [railway.app](https://railway.app), sign in with GitHub.
3. **New Project** → **Deploy from GitHub repo**. Select your Formaxxing repo.
4. After the service is created:
   - **Settings** (or **Variables**): set **Root Directory** to `backend` (so Railway uses `backend/Dockerfile`).
   - **Settings** → ensure the service exposes a **public HTTP port** (e.g. 8000). Railway usually assigns a port; confirm “Generate domain” is on so you get a URL like `https://xxx.up.railway.app`.
5. Deploy. Railway will build from `backend/Dockerfile` and run `uvicorn app.main:app --host 0.0.0.0 --port 8000`.
6. Open `https://<your-app>.up.railway.app/` and `https://<your-app>.up.railway.app/health`. You should see the Hello World and health JSON.

**Done when:** The deployed URL returns the API response and `/health` returns `{"status":"healthy"}`.

---

## 3. Complete React Native app + Vision Camera

The `mobile/` folder has the JS/TS structure but not the native `android/` and `ios/` projects. Add them, then add Vision Camera.

### 3a. Get native projects (choose one)

**Option A — Generate into a temp folder, then copy**

From the **Formaxxing repo root** (parent of `mobile/`):

```bash
npx @react-native-community/cli@latest init FormaxxingApp --directory mobile-temp --skip-git-init --pm npm
```

Then:

- Copy `mobile-temp/android` and `mobile-temp/ios` into `mobile/`.
- Optionally merge `mobile-temp/package.json` dependencies into `mobile/package.json` (e.g. keep your Zustand and add any new RN deps), then run `npm install` in `mobile/`.
- Delete `mobile-temp`.

**Option B — Fresh init and move app code**

```bash
npx @react-native-community/cli@latest init FormaxxingApp --directory mobile-full --skip-git-init --pm npm
```

Then move your app code from `mobile/` into `mobile-full/` (e.g. `App.tsx`, `src/`, `app.json`), replace `mobile-full/App.tsx` with your version, and rename `mobile-full` to `mobile` (and delete or replace the old `mobile`).

### 3b. Install dependencies and run

```bash
cd mobile
npm install
npm start
```

In another terminal: `npm run ios` or `npm run android`. Confirm the app runs.

### 3c. Add Vision Camera

```bash
cd mobile
npm install react-native-vision-camera react-native-reanimated
```

- **Babel:** In `babel.config.js`, add the Reanimated plugin (it must be last):

  ```js
  module.exports = {
    presets: ['module:@react-native/babel-preset'],
    plugins: ['react-native-reanimated/plugin'],
  };
  ```

- **iOS:** In `ios/FormaxxingApp/Info.plist` add (adjust text if you like):

  ```xml
  <key>NSCameraUsageDescription</key>
  <string>Formaxxing needs camera access to record your lifts for form analysis.</string>
  <key>NSMicrophoneUsageDescription</key>
  <string>Formaxxing may use the microphone when recording video.</string>
  ```

- **Android:** In `android/app/src/main/AndroidManifest.xml` add (inside `<manifest>`):

  ```xml
  <uses-permission android:name="android.permission.CAMERA" />
  ```

- Rebuild:

  ```bash
  npm run ios
  # or
  npm run android
  ```

**Done when:** The app builds and runs, and you can import and use `react-native-vision-camera` (e.g. render a `<Camera>` component on a test screen) without build errors.

---

## Checklist

- [ ] Supabase project created; Auth and Storage bucket set up; URL + anon key saved.
- [ ] FastAPI deployed to Railway; root = `backend`; `/` and `/health` work on the public URL.
- [ ] React Native has `android/` and `ios/`; `npm run ios` or `npm run android` runs the app.
- [ ] Vision Camera + Reanimated installed; permissions set; app rebuilds and can use the camera.

When all four are checked, Phase 1 is complete.
