# Kivy Android Template

Fork or use as a GitHub template to build Kivy APKs via GitHub Actions.

## Starting a new project

1. Click "Use this template" → create a new repo.
2. Edit `buildozer.spec`: set `title`, `package.name`, `package.domain`,
   `requirements`, `android.permissions`.
3. Replace `main.py` with your app code, and add any assets it needs.
4. Push. The APK builds automatically and appears under Actions → Artifacts.

## Local development

    python -m venv .venv
    source .venv/bin/activate
    pip install "kivy==2.3.1"
    python main.py

## What's pinned and why

- `python3==3.13.9` — p4a recipes are only known-good on 3.13.
- `kivy==2.3.1` — matches the p4a Kivy recipe.
- `android.archs = arm64-v8a` — single arch avoids the shared venv pip corruption.
- `p4a-recipes/kivy/__init__.py` — strips `requests` (whose
  charset-normalizer transitive dep breaks Android wheels), keeps `filetype`
  (needed by kivy.core.image at runtime).

## Troubleshooting

- Runtime crash after splash screen → `adb logcat -c && adb logcat | grep I/python`
- Build says "Command failed: git config --get remote.origin.url" → bump the cache key in `.github/workflows/build.yml`
- Build takes 20+ min every time → cache keys must include `${{ hashFiles('buildozer.spec') }}`
