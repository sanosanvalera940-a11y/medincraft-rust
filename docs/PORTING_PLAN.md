# MEDINCRAFT Android — implementation notes

## Architecture

MEDINCRAFT uses the open-source **Amethyst Android** launcher/runtime (successor to PojavLauncher) as a Git submodule at `upstream/`. This avoids attempting to reimplement Minecraft Java's ARM Java runtimes, LWJGL bridge, graphics translation, input/audio integration, version metadata and native dependencies from scratch.

The pinned upstream source is in `.gitmodules` and the `upstream` gitlink. Update it deliberately: review upstream changes, preserve LGPL-3.0 notices, then rebuild and test.

## Current integration

- [x] Track the upstream Android source as a pinned Git submodule.
- [x] Add a reproducible GitHub Actions Android debug APK workflow.
- [x] Apply MEDINCRAFT application ID, app label and launcher icon during CI.
- [x] Preserve upstream Microsoft sign-in, version installation, game launching, touch controls, renderer settings and supported mod-loader/modpack functionality.
- [x] Add a native image picker and upload action for Minecraft Java skins using the signed-in Microsoft account's Minecraft Services access token.
- [ ] Run and inspect the branded APK on physical Android devices.
- [ ] Verify vanilla install/launch across supported versions and GPU renderers.
- [ ] Exercise Fabric/Forge and modpack flows on compatible versions.
- [ ] Add slim/classic skin model selection, skin preview and post-upload refresh.
- [ ] Add release signing and publish a versioned GitHub Release after device testing.

## Existing launcher capabilities inherited from upstream

The upstream launcher contains the Java Edition runtime and launch pipeline, version/profile selection, Microsoft authentication, mod-loader installers and modpack support, file access, touch-control editor, renderer settings and logs. Availability of individual loaders depends on Minecraft version and upstream support. The skin action added by MEDINCRAFT uses the official `POST /minecraft/profile/skins` service endpoint and requires an authenticated online Microsoft account that owns the game.

## Build

GitHub Actions workflow: `.github/workflows/medincraft-apk.yml`.

It checks out the repository with recursive submodules, installs JDK 21 and Gradle, downloads the upstream ARM Java 8 runtime component, applies MEDINCRAFT customizations, builds `:app_pojavlauncher:assembleDebug`, and uploads `medincraft-debug.apk` as artifact `MEDINCRAFT-Android-debug`.

A successful CI build is not a substitute for real-device testing. The debug artifact is not a store-signed release.

## Licensing and distribution

Amethyst Android is LGPL-3.0. Preserve the upstream license and notices, include corresponding source for modifications to LGPL-covered components, and review all bundled dependency licenses before redistribution. Minecraft's proprietary game files are not bundled; users must authenticate and obtain game files through official Minecraft services. Do not include Microsoft credentials or signing secrets in the repository.
