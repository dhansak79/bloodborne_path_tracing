# Code Health snapshot

Source revision `2395d6be9cf0532474f5f47133bede238306b7ee`. Completed `2026-12-27T08:23:26.755270+00:00`.

Analyzer `cs version 1.0.41 (341169b662167b7a7f07c2ecc06fb560ef96c71a)`. Rules `default`.

Sweep complete **True**. The full per-path status, provenance and score are in the JSON snapshot.

## Repository scope

| Scope / area | Paths | Scored / eligible | No scorable code | Unresolved | Unsupported | Red | Yellow | Green | Optimal | Optimal % | Mean | Minimum |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| maintained | 1111 | 830/1036 | 206 | 0 | 75 | 40 | 262 | 168 | 360 | 43.4% | 8.660 | 1.000 |
| upstream | 590 | 276/466 | 190 | 0 | 124 | 21 | 80 | 54 | 121 | 43.8% | 8.508 | 1.000 |
| generated | 403 | — | 0 | 0 | 0 | 0 | 0 | 0 | 0 | — | — | — |
| non-code | 229 | — | 0 | 0 | 0 | 0 | 0 | 0 | 0 | — | — | — |
| All | 2333 | 1106/1502 | 396 | 0 | 199 | 61 | 342 | 222 | 481 | 43.5% | 8.622 | 1.000 |

Eligible means supported source paths selected for analysis. All eligible paths have been analysed when unresolved is zero. No-scorable-code is an explicit analyzer result, with no numeric score. Optimal percentage uses files with numeric scores. Generated outputs and unsupported languages have separate dispositions.

## Maintained subsystems

| Scope / area | Paths | Scored / eligible | No scorable code | Unresolved | Unsupported | Red | Yellow | Green | Optimal | Optimal % | Mean | Minimum |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| .githooks | 3 | 1/1 | 0 | 0 | 2 | 0 | 0 | 0 | 1 | 100.0% | 10.000 | 10.000 |
| gpu/CMakeLists.txt | 1 | — | 0 | 0 | 1 | 0 | 0 | 0 | 0 | — | — | — |
| gpu/CMakePresets.json | 1 | — | 0 | 0 | 1 | 0 | 0 | 0 | 0 | — | — | — |
| gpu/bbgpu.h | 1 | 0/1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | — | — | — |
| gpu/bbnet | 39 | 24/39 | 15 | 0 | 0 | 3 | 7 | 2 | 12 | 50.0% | 8.090 | 1.420 |
| gpu/dlss_bridge | 3 | 1/2 | 1 | 0 | 1 | 0 | 1 | 0 | 0 | 0.0% | 7.180 | 7.180 |
| gpu/fg401_dx12 | 12 | 7/11 | 4 | 0 | 1 | 0 | 5 | 1 | 1 | 14.3% | 7.946 | 5.620 |
| gpu/fsr411_dx12 | 6 | 5/6 | 1 | 0 | 0 | 0 | 3 | 2 | 0 | 0.0% | 8.274 | 6.470 |
| gpu/mingw_libcxx_compat.h | 1 | 0/1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | — | — | — |
| gpu/shadps4/common | 81 | 61/80 | 19 | 0 | 1 | 0 | 5 | 10 | 46 | 75.4% | 9.746 | 6.050 |
| gpu/shadps4/core | 36 | 18/36 | 18 | 0 | 0 | 1 | 6 | 3 | 8 | 44.4% | 8.536 | 2.860 |
| gpu/shadps4/shader_recompiler | 128 | 109/127 | 18 | 0 | 1 | 5 | 42 | 24 | 38 | 34.9% | 8.528 | 2.180 |
| gpu/shadps4/video_core | 7 | 6/7 | 1 | 0 | 0 | 0 | 2 | 1 | 3 | 50.0% | 9.370 | 8.150 |
| gpu/shadps4/video_core/amdgpu | 18 | 15/18 | 3 | 0 | 0 | 2 | 2 | 2 | 9 | 60.0% | 8.695 | 2.080 |
| gpu/shadps4/video_core/buffer_cache | 10 | 9/10 | 1 | 0 | 0 | 0 | 3 | 2 | 4 | 44.4% | 8.890 | 4.330 |
| gpu/shadps4/video_core/host_shaders | 40 | 0/1 | 1 | 0 | 39 | 0 | 0 | 0 | 0 | — | — | — |
| gpu/shadps4/video_core/renderer_vulkan | 158 | 131/157 | 26 | 0 | 1 | 12 | 52 | 15 | 52 | 39.7% | 8.020 | 1.000 |
| gpu/shadps4/video_core/texture_cache | 18 | 15/18 | 3 | 0 | 0 | 1 | 3 | 5 | 6 | 40.0% | 8.812 | 2.710 |
| gpu/shim | 81 | 61/81 | 20 | 0 | 0 | 2 | 9 | 18 | 32 | 52.5% | 9.114 | 1.450 |
| gpu/third_party/fsr-vulkan | 56 | 35/54 | 19 | 0 | 2 | 2 | 18 | 4 | 11 | 31.4% | 7.756 | 1.210 |
| gpu/tools | 1 | 1/1 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0.0% | 6.740 | 6.740 |
| launcher | 90 | 43/86 | 43 | 0 | 4 | 4 | 22 | 13 | 4 | 9.3% | 7.874 | 1.430 |
| packaging | 23 | 14/14 | 0 | 0 | 9 | 0 | 3 | 3 | 8 | 57.1% | 9.497 | 7.700 |
| root | 5 | 1/1 | 0 | 0 | 4 | 1 | 0 | 0 | 0 | 0.0% | 3.520 | 3.520 |
| scripts | 29 | 29/29 | 0 | 0 | 0 | 1 | 16 | 6 | 6 | 20.7% | 7.993 | 2.580 |
| src | 33 | 28/32 | 4 | 0 | 1 | 5 | 17 | 2 | 4 | 14.3% | 6.721 | 1.960 |
| tests | 196 | 193/195 | 2 | 0 | 1 | 0 | 36 | 47 | 110 | 57.0% | 9.450 | 4.240 |
| tools | 34 | 23/28 | 5 | 0 | 6 | 1 | 9 | 8 | 5 | 21.7% | 8.671 | 3.560 |

## First 25 ranked maintained debt files

Order is severity band, then change count since the initial import (descending), raw Code Health (ascending) and path. The complete queue includes upstream debt after maintained debt. Select tasks using behavioral evidence and the campaign risk tracks as well.

| Path | Code Health | Changes | Review categories |
| --- | --- | --- | --- |
| [gpu/shadps4/video_core/renderer_vulkan/vk_rasterizer.cpp](../../gpu/shadps4/video_core/renderer_vulkan/vk_rasterizer.cpp) | 1.000055005993485 | 3 | Brain Method, Bumpy Road Ahead, Deep, Nested Complexity, Overall Code Complexity, Complex Method, Complex Conditional, Excess Number of Function Arguments |
| [gpu/shadps4/video_core/renderer_vulkan/rt_bounce.cpp](../../gpu/shadps4/video_core/renderer_vulkan/rt_bounce.cpp) | 1.001246083351542 | 3 | Brain Method, Bumpy Road Ahead, Deep, Nested Complexity, Overall Code Complexity, Complex Method, Complex Conditional, Excess Number of Function Arguments |
| [launcher/bbport_launcher_win.py](../../launcher/bbport_launcher_win.py) | 1.43 | 2 | Number of Functions in a Single Module, Bumpy Road Ahead, Deep, Nested Complexity, Overall Code Complexity, Complex Method, Complex Conditional, Large Method, Excess Number of Function Arguments |
| [gpu/shim/bbport_overlay.cpp](../../gpu/shim/bbport_overlay.cpp) | 1.45 | 2 | Number of Functions in a Single Module, Bumpy Road Ahead, Deep, Nested Complexity, Overall Code Complexity, Complex Method, Complex Conditional, Excess Number of Function Arguments, Primitive Obsession |
| [gpu/shadps4/video_core/renderer_vulkan/rt_accel.cpp](../../gpu/shadps4/video_core/renderer_vulkan/rt_accel.cpp) | 1.25 | 1 | Lines of Code in a Single File, Bumpy Road Ahead, Deep, Nested Complexity, Overall Code Complexity, Complex Method, Complex Conditional, Excess Number of Function Arguments |
| [launcher/bbport_setup.py](../../launcher/bbport_setup.py) | 2.13 | 1 | Number of Functions in a Single Module, Bumpy Road Ahead, Deep, Nested Complexity, Overall Code Complexity, Complex Method, Complex Conditional, Large Method, Excess Number of Function Arguments |
| [gpu/shadps4/video_core/renderer_vulkan/vk_pipeline_cache.cpp](../../gpu/shadps4/video_core/renderer_vulkan/vk_pipeline_cache.cpp) | 2.62 | 1 | Lines of Code in a Single File, Bumpy Road Ahead, Deep, Nested Complexity, Overall Code Complexity, Complex Method, Complex Conditional, Excess Number of Function Arguments |
| [gpu/shim/bbport_settings.cpp](../../gpu/shim/bbport_settings.cpp) | 3.04 | 1 | Lines of Code in a Single File, Bumpy Road Ahead, Overall Code Complexity, Complex Method, Complex Conditional, Primitive Obsession |
| [gpu/shadps4/video_core/renderer_vulkan/rt_area_settings.cpp](../../gpu/shadps4/video_core/renderer_vulkan/rt_area_settings.cpp) | 3.61 | 1 | Bumpy Road Ahead, Deep, Nested Complexity, Overall Code Complexity, Complex Method, Complex Conditional, Primitive Obsession |
| [gpu/shadps4/video_core/renderer_vulkan/rt_mesh_marks_file.cpp](../../gpu/shadps4/video_core/renderer_vulkan/rt_mesh_marks_file.cpp) | 3.75 | 1 | Bumpy Road Ahead, Deep, Nested Complexity, Overall Code Complexity, Complex Method, Complex Conditional, Excess Number of Function Arguments, Primitive Obsession |
| [gpu/shadps4/video_core/renderer_vulkan/rt_geometry_cache.cpp](../../gpu/shadps4/video_core/renderer_vulkan/rt_geometry_cache.cpp) | 1.11 | 0 | Lines of Code in a Single File, Bumpy Road Ahead, Deep, Nested Complexity, Overall Code Complexity, Complex Method, Complex Conditional, Excess Number of Function Arguments |
| [gpu/third_party/fsr-vulkan/src/ffx_vk_fsr4_v07.c](../../gpu/third_party/fsr-vulkan/src/ffx_vk_fsr4_v07.c) | 1.21 | 0 | Lines of Code in a Single File, Bumpy Road Ahead, Deep, Nested Complexity, Overall Code Complexity, Complex Method, Complex Conditional, Excess Number of Function Arguments |
| [gpu/shadps4/video_core/renderer_vulkan/rt_map_files.cpp](../../gpu/shadps4/video_core/renderer_vulkan/rt_map_files.cpp) | 1.24 | 0 | Bumpy Road Ahead, Deep, Nested Complexity, Overall Code Complexity, Complex Method, Complex Conditional |
| [gpu/shadps4/video_core/renderer_vulkan/vk_temporal_upscaler.cpp](../../gpu/shadps4/video_core/renderer_vulkan/vk_temporal_upscaler.cpp) | 1.41 | 0 | Lines of Code in a Single File, Bumpy Road Ahead, Deep, Nested Complexity, Overall Code Complexity, Complex Method, Complex Conditional, Large Method, Excess Number of Function Arguments |
| [gpu/bbnet/vendor/shadps4/core/libraries/network/http.cpp](../../gpu/bbnet/vendor/shadps4/core/libraries/network/http.cpp) | 1.42 | 0 | Brain Method, Bumpy Road Ahead, Deep, Nested Complexity, Overall Code Complexity, Complex Method, Complex Conditional, Code Duplication, Large Method, Excess Number of Function Arguments, Primitive Obsession |
| [src/probe.c](../../src/probe.c) | 1.96 | 0 | Bumpy Road Ahead, Deep, Nested Complexity, Overall Code Complexity, Complex Method, Complex Conditional, Excess Number of Function Arguments |
| [gpu/third_party/fsr-vulkan/upstream/ffx-1.1.4/sdk/src/backends/vk/ffx_vk.cpp](../../gpu/third_party/fsr-vulkan/upstream/ffx-1.1.4/sdk/src/backends/vk/ffx_vk.cpp) | 1.99 | 0 | Number of Functions in a Single Module, Bumpy Road Ahead, Deep, Nested Complexity, Overall Code Complexity, Complex Method, Complex Conditional, Code Duplication, Large Method, Excess Number of Function Arguments |
| [gpu/shadps4/video_core/amdgpu/liverpool.cpp](../../gpu/shadps4/video_core/amdgpu/liverpool.cpp) | 2.08 | 0 | Lines of Code in a Single File, Bumpy Road Ahead, Deep, Nested Complexity, Overall Code Complexity, Complex Method, Complex Conditional |
| [gpu/shadps4/shader_recompiler/ir/passes/rt_alpha_analysis_pass.cpp](../../gpu/shadps4/shader_recompiler/ir/passes/rt_alpha_analysis_pass.cpp) | 2.18 | 0 | Bumpy Road Ahead, Deep, Nested Complexity, Overall Code Complexity, Complex Method, Complex Conditional |
| [gpu/bbnet/vendor/shadps4/core/libraries/np/signaling_handler.cpp](../../gpu/bbnet/vendor/shadps4/core/libraries/np/signaling_handler.cpp) | 2.33 | 0 | Lines of Code in a Single File, Bumpy Road Ahead, Deep, Nested Complexity, Overall Code Complexity, Complex Method, Complex Conditional, Excess Number of Function Arguments |
| [scripts/cpu_compat.py](../../scripts/cpu_compat.py) | 2.58 | 0 | Bumpy Road Ahead, Overall Code Complexity, Complex Method, Complex Conditional, Excess Number of Function Arguments |
| [src/runtime_memory.c](../../src/runtime_memory.c) | 2.66 | 0 | Bumpy Road Ahead, Deep, Nested Complexity, Overall Code Complexity, Complex Method, Complex Conditional, Excess Number of Function Arguments |
| [gpu/shadps4/video_core/texture_cache/texture_cache.cpp](../../gpu/shadps4/video_core/texture_cache/texture_cache.cpp) | 2.71 | 0 | Lines of Code in a Single File, Bumpy Road Ahead, Overall Code Complexity, Complex Method, Complex Conditional, Code Duplication |
| [src/runtime_pad.c](../../src/runtime_pad.c) | 2.81 | 0 | Bumpy Road Ahead, Deep, Nested Complexity, Overall Code Complexity, Complex Method, Complex Conditional, Excess Number of Function Arguments |
| [gpu/shadps4/core/libraries/gnmdriver/gnmdriver.cpp](../../gpu/shadps4/core/libraries/gnmdriver/gnmdriver.cpp) | 2.86 | 0 | Number of Functions in a Single Module, Bumpy Road Ahead, Deep, Nested Complexity, Complex Method, Complex Conditional, Code Duplication, Large Method, Excess Number of Function Arguments |
