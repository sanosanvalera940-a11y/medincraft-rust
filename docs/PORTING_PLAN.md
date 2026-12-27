# MEDINCRAFT Android

MEDINCRAFT is an Android launcher project intended to run **Minecraft: Java Edition** on-device. The goal is a branded launcher with in-app version installation, mod management, and skin selection.

## Technical direction

This project will use the open-source Android launcher/runtime stack from **PojavLauncher** as its compatibility foundation. Reimplementing the Java Edition engine from scratch is not the plan: the difficult parts are the ARM-compatible Java runtimes, LWJGL/OpenGL translation, audio/input bridges, version metadata, libraries, and native dependencies.

Upstream references:
- PojavLauncher Android source: https://github.com/PojavLauncherTeam/PojavLauncher
- PojavLauncher successor (Amethyst Android): https://github.com/AngelAuraMC/Amethyst-Android

PojavLauncher was archived in September 2025. Before importing or redistributing upstream code, preserve its LGPL-3.0 notices and each dependency's license. The project must keep required source/notice availability and publish modifications to LGPL-covered components under the applicable license terms. Minecraft game files are not included; users must sign in with a Microsoft account and obtain game files through official services.

## Product requirements

1. **Launcher home** — account status, selected game version, Java runtime, memory settings, Play button, download progress.
2. **Version installer** — fetch Mojang's version manifest, show release/snapshot versions, download selected version metadata, client JAR, libraries, assets and required native runtime files into app-private storage.
3. **Game launch** — invoke the Pojav-compatible launch/runtime layer with the selected version and user session; render inside the Android app.
4. **Mods** — separate mod folders per game instance; install local JAR files and supported mod loaders (Fabric/Forge/Quilt/NeoForge where upstream runtime supports them); enable/disable/remove mods safely.
5. **Skins** — account skin upload/change using the authenticated Minecraft profile service; show the active skin preview. Never ask the user to paste a Microsoft password into MEDINCRAFT.
6. **Worlds and saves** — preserve standard Java Edition game directory structure and provide import/export.
7. **Settings** — touch controls, key mapping, resolution, renderer, RAM allocation, Java runtime selection and logs.

## Implementation stages

- [ ] Stage 0 — establish upstream source, licenses, reproducible Android build and ARM64 CI.
- [ ] Stage 1 — replace the current JNI demo shell with the actual launcher/runtime project and make a debug APK build.
- [ ] Stage 2 — version manifest, download/install pipeline, progress, cancellation and integrity checks.
- [ ] Stage 3 — Microsoft authentication and launching an installed vanilla version.
- [ ] Stage 4 — instances, mods and supported mod-loader installers.
- [ ] Stage 5 — skin management, world management and polished MEDINCRAFT UI.
- [ ] Stage 6 — performance, crash reporting, device compatibility and release signing.

## Current repository status

The existing repository is only a small Kotlin + Rust JNI demonstration app. It does **not** yet contain PojavLauncher, a Java runtime, LWJGL, Minecraft assets, authentication, a version installer, or a working game launch pipeline. A successful build of the current shell is not a playable Minecraft APK.

The next engineering step is to bring in and build the licensed upstream Android launcher/runtime source, then rebrand and modify it in small, build-tested commits. Do not replace the runtime with a fake screen or a custom block-game demo.