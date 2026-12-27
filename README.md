# MEDINCRAFT

**MEDINCRAFT** — Android launcher project for Minecraft: Java Edition.

The target is a native Android APK that can install Java Edition versions from inside the launcher, start the game on-device, manage mods and change the player's skin. The compatibility base will be the open-source PojavLauncher / Amethyst Android runtime stack, not a newly invented block-game engine.

## Project status

The current `main` branch is an early Kotlin + Rust JNI shell. It is **not yet a playable launcher**. The actual Java runtime, LWJGL/graphics bridge, version installer, Microsoft authentication and game launch integration still need to be brought in and tested.

See [`docs/PORTING_PLAN.md`](docs/PORTING_PLAN.md) for the architecture, feature requirements, upstream references, licensing notes and staged implementation plan.

## Build

The GitHub Actions workflow currently builds only the starter shell. A successful APK artifact from that workflow does not mean Minecraft Java Edition is included or playable.

## Upstream and licenses

- [PojavLauncher](https://github.com/PojavLauncherTeam/PojavLauncher) (LGPL-3.0; archived)
- [Amethyst Android](https://github.com/AngelAuraMC/Amethyst-Android) (PojavLauncher successor; LGPL-3.0)

All upstream license notices and dependency licenses must be preserved when integrating code. Minecraft game files are not bundled; users must obtain them through official Minecraft services.