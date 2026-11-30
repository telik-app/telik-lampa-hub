# TELIK Lampa Hub

Independent, first-party Lampa bootstrap **candidate 0.1.0**. GitHub Actions validates/builds the candidate every six hours, but **does not automatically deploy unverified JavaScript**. It is not a ready online cinema or source discovery engine.

The first version registers TELIK Quick Start settings; online/radio/TV are placeholders (disabled by default), not working playback adapters.

## Build
```bash
python3 scripts/build_plugin.py
python3 scripts/build_plugin.py --check
node tests/smoke.js
```

Android integration Alpha101 / Build131 bundles a pinned copy of this candidate in the APK to avoid remote code execution. No external URL needed; external Lampa users will get a stable link only after Pages and release signing are enabled.

Do not count browser smoke tests as Android TV acceptance. Never include third-party plugin JS without explicit review, provenance and compatibility tests.
