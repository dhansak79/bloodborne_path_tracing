# Bloodborne Path Tracing for Windows v1.0.0

**Unofficial Windows project based on [Supermedo’s Bloodborne for Windows 1.9.9](https://github.com/Supermedo/bloodborne_pc/releases/tag/windows-v1.9.9)** · [base source](https://github.com/Supermedo/bloodborne_pc/tree/17b8264ff178d46a90024a046293d16e35865fb6)

The renderer adds real-time path tracing with bounced light, dynamic shadows,
reflections, traced water and volumetric fog. Press **F10** to switch path tracing off and
return to the game’s original lighting.

The game is not included. You need your own decrypted retail copy of Bloodborne, such as
CUSA00900, CUSA00207 or CUSA03173, with game update **1.09** for the community frame-rate,
resolution and effects patches. This project is unaffiliated with Sony Interactive Entertainment
and FromSoftware.

## Player guide

Join [BigYig's Discord](https://discord.gg/U3JJJhCj8) for help with path tracing and to report bugs.

Download `Bloodborne-Path-Tracing-v1.0.0-Windows.zip` from Releases. Back up your saves
before playing. See `RELEASE_NOTES.md` for preset tips, known issues and reporting instructions.

Read [the graphics component terms](COMPONENT_TERMS.md) before using the Windows package.
On first start, the launcher asks you to review the terms for the included graphics files.
See [third-party software and sources](THIRD_PARTY.md) for the matching source packages,
their manifests and the licenses for the individual components.

Extract the Windows package to a writable folder kept separate from other port installations.
Open `Bloodborne.exe`, select the game folder containing `eboot.bin`, choose a PT quality preset
and upscaler, then press **Play**. Use **Insert** or **L3 + R3** for in-game settings.
The [Windows guide](packaging/windows/README-Windows.txt) covers controls, saves, DLC and mods.
See the [input guide](docs/INPUT.md) for keyboard and mouse bindings.

PT presets control bounce count, reflections, fog and foliage. **Custom** exposes individual
settings including PT Water, player and fill lights, exposure and glare. F10 toggles PT at runtime.
If the RT scene was not enabled at startup, restart after enabling it. Some water types also need
a restart after PT Water is enabled. The built-in denoiser does not require DLSS. DLSS Ray
Reconstruction is optional on supported GeForce RTX hardware.

Use 64-bit Windows 10 (1903+) or Windows 11, a Haswell or Ryzen CPU or newer, and a Vulkan 1.3 GPU
with hardware ray tracing, ray queries, acceleration structures and ray tracing position fetch.
Use a current graphics driver. AMD FSR 4 and frame generation may require the x64 Microsoft Visual
C++ Redistributable.

The PT launcher stores preferences in `%APPDATA%\bbport-pt-launcher\settings.json`.
Saves and caches default to the installation's `user` folder. PT keeps backups in
`user\save_backups` by default and a second copy in `%APPDATA%\bbport-pt-launcher\save_backups`.
It leaves the original launcher's AppData backups in place and does not install upstream updates.
Keep the four `rt_*.txt` world settings files beside the launcher.

For black screens, try **Help → Clear the shader cache**. When reporting an issue, include the
scene, GPU and driver, PT preset, upscaler, and whether it also happens with F10 off.
Use **Report** beside Play or **Help → Report an earlier session**. Review the ZIP in
`reports` for personal details before sharing it with this fork’s maintainers.
**Expert view → Advanced → Diagnostics → Detailed PT diagnostics** adds frame statistics
and GPU timing for one Play session. Developer builds always print detailed renderer logs.

## Building from source

Install the MSYS2 CLANG64 packages in the [Windows build guide](packaging/windows/README.md).
The six [pinned dependencies](docs/DEPENDENCIES.md) are included. From the project root, run

```bash
bash build.sh --public
```

This builds `out/gpu-public/bb-probe.exe` with the public PT controls. Use `bash build.sh --dev`
for the World Editor. The [PT guide](docs/PATH_TRACING.md) explains settings and the
[renderer guide](docs/RT_SHADOWS.md) maps the lighting passes to their source files.
To create a Windows package, follow the packaging prerequisites in the build guide and run
`bash packaging/windows/package.sh`.

## Code Health refactoring campaign

We are working toward [Code Health 10.0 across the codebase](docs/refactoring/README.md)
through incremental, measured refactoring. Contributors working on the campaign can
follow the [refactoring playbook](docs/refactoring/PLAYBOOK.md) and [agent guidance](AGENTS.md).

## Credits

Thank you to FromSoftware and Japan Studio for the original game, and to everyone who
worked on [the Windows port by Mohammed Albarghouthi (Supermedo)](https://github.com/Supermedo/bloodborne_pc/releases/tag/windows-v1.9.9),
[bbport](https://github.com/deadinside28/bloodborne_pc) and [shadPS4](https://github.com/shadps4-emu/shadPS4).
The [original bbport README](https://github.com/Supermedo/bloodborne_pc/blob/windows-v1.9.9/docs/original-readme/README.md) records the history of the port.

Bloodborne Path Tracing v1.0.0 adds path-traced lighting, reflections, water, volumetric
fog, quality presets and optional DLSS Ray Reconstruction to Windows 1.9.9.

Online play uses the network, NP and shadNet code of [shadPS4](https://github.com/shadps4-emu/shadPS4)
0.20 and the shadNet server of the [shadPS4](https://shadps4.net) team, put together for this port
by **Awaken** ([BloodBorneButPc](https://github.com/Awakenchan/BloodBorneButPc)), whose online code
bbport now uses (see [gpu/bbnet/SHADNET-PORT.md](gpu/bbnet/SHADNET-PORT.md)). Thanks to Wozzardman's
[shadp2p](https://github.com/Wozzardman/shadp2p), which bbport's first online version was built on.

The low-VRAM profile for 4 GB graphics cards comes from the 4 GB mod by **fixdag** and
**bashiku**.

The optional `bbport_dlss.dll` bridge is adapted from
[IFreemz/shadPS4-Bloodborne-DLSS-FSR](https://github.com/IFreemz/shadPS4-Bloodborne-DLSS-FSR).
The bridge source uses the [MIT license](gpu/dlss_bridge/LICENSE.txt). It uses the
[NVIDIA DLSS SDK and NGX](https://github.com/NVIDIA/DLSS) for Super Resolution
(`nvngx_dlss.dll`), Frame Generation (`nvngx_dlssg.dll`) and Ray Reconstruction
(`nvngx_dlssd.dll`). NVIDIA's SDK and runtimes are separately licensed by NVIDIA.
Windows packages with DLSS include `licenses/bbport_dlss-LICENSE.txt` and
`licenses/NVIDIA-DLSS-LICENSE.txt`.

Other components include [FSR-Vulkan](https://github.com/FireBurn/FSR-Vulkan), the AMD FidelityFX SDK
(FSR), FSR 4 assets from [FireBurn/Q2RTX](https://github.com/FireBurn/Q2RTX),
[LibAtrac9](https://github.com/Thealexbarney/LibAtrac9), [SDL3](https://github.com/libsdl-org/SDL),
[FFmpeg](https://ffmpeg.org), [Dear ImGui](https://github.com/ocornut/imgui),
[sirit](https://github.com/shadps4-emu/sirit), [magic_enum](https://github.com/Neargye/magic_enum),
[miniz](https://github.com/richgel999/miniz), [xbyak](https://github.com/herumi/xbyak),
[wepoll](https://github.com/piscisaureus/wepoll), [cpp-httplib](https://github.com/yhirose/cpp-httplib),
[Protocol Buffers](https://protobuf.dev), [OpenSSL](https://www.openssl.org),
[miniupnpc](https://miniupnp.tuxfamily.org), [JSON for Modern C++](https://github.com/nlohmann/json),
[Vulkan Memory Allocator](https://github.com/GPUOpen-LibrariesAndSDKs/VulkanMemoryAllocator),
[MSYS2](https://www.msys2.org) / [LLVM](https://llvm.org), [PyInstaller](https://pyinstaller.org)
and [Pillow](https://python-pillow.org). Game patches by Kyo, Lance McDonald, auser1337,
illusion, emoose and the Bloodborne community. The offline Chalice catalog comes from
BB.Chalices.Reborn. The package includes its license in `licenses/LICENSE-BB.Chalices.Reborn.txt`.

NVIDIA, GeForce RTX and DLSS are trademarks of NVIDIA Corporation. The icon is original
artwork.

## License

The port’s own code is GNU GPL v2 or later ([LICENSE](LICENSE)). The FSR 4.1 launcher files (`launcher/bbport_fsr41*.py`, `launcher/bbport_fsr412.py`,
`launcher/bbport_driver_runtime.py`) use GPL v3 or later. The program built from them together is therefore distributed
under the GNU GPL v3 or later (`licenses\GPL-3.0.txt` in the download). Third-party components keep their own
licenses (see `licenses\` in the download).
