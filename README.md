# MEDINCRAFT

**MEDINCRAFT** is a branded Android launcher for Minecraft: Java Edition, built on the open-source Amethyst Android runtime (the PojavLauncher successor).

## What is in this repository

- `upstream/` is a pinned Git submodule containing the full Amethyst Android launcher/runtime source.
- The launcher retains upstream Java Edition version installation, Microsoft sign-in, game launch, touch controls, graphics settings and supported mod-loader/modpack workflows.
- `tools/brand_upstream.py` applies MEDINCRAFT package branding, launcher icon and an in-launcher Minecraft skin upload action.
- `.github/workflows/medincraft-apk.yml` builds a debug APK on GitHub Actions and uploads it as the `MEDINCRAFT-Android-debug` artifact.

Clone with submodules:

```bash
git clone --recurse-submodules https://github.com/sanosanvalera940-a11y/medincraft-rust.git
```

If already cloned:

```bash
git submodule update --init --recursive
```

## Build APK

Open **Actions → MEDINCRAFT Android APK**, choose **Run workflow**, and download the `MEDINCRAFT-Android-debug` artifact when the job succeeds. Pushes affecting the workflow, tools or submodule configuration also start a build.

The APK is an unsigned-for-store debug build, intended for testing and direct installation. A successful CI build confirms compilation and packaging, not that every Android device/GPU can run every Minecraft version. Test game download, Microsoft sign-in and game launch on a real device before calling a release stable.

## Launcher features

The upstream runtime supplies version selection and installation, Microsoft authentication, game execution, touch controls, renderer settings, local JAR installation and supported mod-loader/modpack flows. MEDINCRAFT adds its own app ID/name/icon and an in-launcher skin upload to the official Minecraft Services profile endpoint for signed-in Microsoft accounts.

Supported mod loaders and Minecraft versions depend on the upstream runtime and the selected game version. Skin upload requires ownership of Minecraft Java Edition and a valid online Microsoft account. The current skin uploader accepts standard PNG skin dimensions and uploads the classic model.

## Licensing and game files

Amethyst Android is licensed under **LGPL-3.0**. Its source is tracked as a submodule, preserving its upstream history and license file. Keep all upstream notices and dependency licenses when distributing builds; publish modifications to LGPL-covered components as required by the license.

MEDINCRAFT does not bundle proprietary Minecraft game files. Users sign in with their own Microsoft account and download game files through the launcher from official services. MEDINCRAFT is an independent community project and is not affiliated with Mojang or Microsoft.

## Upstream

- [Amethyst Android](https://github.com/AngelAuraMC/Amethyst-Android)
- [PojavLauncher](https://github.com/PojavLauncherTeam/PojavLauncher)
