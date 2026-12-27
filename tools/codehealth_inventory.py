"""Classify every path in a committed tree for the Code Health campaign."""

import os
from pathlib import Path, PurePosixPath
import subprocess


# Keep this in sync with the CodeScene CLI supported extensions in the Git hook.
SCORABLE = frozenset("""
.c .cc .cpp .cxx .h .hh .hpp .hxx .ipp .cs .java .groovy .js .mjs .cjs .sj
.ts .mts .cts .jsx .tsx .vue .m .mm .scala .py .pyi .swift .go .dart .vb
.php .rs .rb .kt .kts .pl .pm .erl .hrl .ex .exs .clj .cljc .cljs .ps1
.psm1 .psd1 .tcl .cls .trigger .tgr .brs .bs .efx .emx
""".split())
OTHER_CODE = frozenset("""
.hlsl .glsl .comp .frag .vert .inc .sh .bat .lua .nix .cmake .rc .proto
.bazel .gn .bf .d .hpp11 .vcxproj .vcproj .sln .filters .in .manifest
""".split())
OTHER_CODE_NAMES = {"CMakeLists.txt", "Makefile", "Doxyfile", "CMakePresets.json", "WORKSPACE"}
FSR_VULKAN = "gpu/third_party/fsr-vulkan/"
BBNET_VENDOR = "gpu/bbnet/vendor/shadps4/"

UPSTREAM_PREFIXES = {
    FSR_VULKAN + "upstream/": "Pinned AMD SDK, see fsr-vulkan/UPSTREAM.md and checksum manifests",
    "gpu/bbnet/vendor/": "shadPS4 v0.20.0, see gpu/bbnet/SHADNET-PORT.md",
    "gpu/fsr24/sdk/": "Unmodified AMD SDK 2.4.0 headers, see sdk/README.md",
    "gpu/fsr411_dx12/sdk/": "Unmodified AMD SDK 2.3.0 headers, see sdk/README.md",
    "gpu/shadps4/video_core/host_shaders/fsr/": "Imported AMD FSR shader headers",
    "gpu/third_party/": "Bundled dependency, see docs/DEPENDENCIES.md and gpu/VENDOR.txt",
    "third_party/": "Bundled dependency, see docs/DEPENDENCIES.md",
}


def git(*args):
    return subprocess.check_output(["git", *args])


def at_revision(revision, path):
    return git("show", f"{revision}:{path}").decode("utf-8")


def checksums(revision, path):
    lines = at_revision(revision, path).splitlines()
    return {name: digest for digest, name in (line.split(maxsplit=1) for line in lines
                                              if line and not line.startswith("#"))}


def patched_fsr_files(revision):
    modified = set()
    for version in ("ffx-1.1.4", "ffx-2.3.0"):
        prefix = f"{FSR_VULKAN}upstream/{version}/"
        original = checksums(revision, prefix + "ORIGINAL_SHA256SUMS")
        current = checksums(revision, prefix + "CURRENT_SHA256SUMS")
        modified.update(prefix + name for name, digest in current.items() if original.get(name) != digest)
    return modified


def patched_network_files(revision):
    patch = at_revision(revision, "gpu/bbnet/vendor-changes.diff")
    prefix = "+++ b/b/"
    paths = {BBNET_VENDOR + line[len(prefix):] for line in patch.splitlines() if line.startswith(prefix)}
    marked = subprocess.run(["git", "grep", "-il", "bbport:", revision, "--", BBNET_VENDOR],
                            capture_output=True, check=False)
    if marked.returncode not in (0, 1):
        raise RuntimeError(marked.stderr.decode(errors="replace"))
    paths.update(line.split(":", 1)[1] for line in os.fsdecode(marked.stdout).splitlines())
    return paths


def source_kind(path):
    name = PurePosixPath(path)
    if name.suffix.lower() in SCORABLE:
        return "pending"
    if name.suffix.lower() in OTHER_CODE or name.name in OTHER_CODE_NAMES:
        return "unsupported"
    if path.startswith(".githooks/"):
        return "unsupported"
    return "non-code"


def provenance(path, patched):
    if path.startswith(FSR_VULKAN + "generated/"):
        return "generated", "Generated shader binaries, headers and associated manifests"
    if path in patched:
        return "maintained", "Imported source with documented local modifications"
    if path.startswith(FSR_VULKAN) and not path.startswith(FSR_VULKAN + "upstream/"):
        return "maintained", "Inherited FSR-Vulkan integration module outside the AMD SDK"
    for prefix, reason in UPSTREAM_PREFIXES.items():
        if path.startswith(prefix):
            return "upstream", reason
    return "maintained", "Project-owned or maintained inherited port code"


def classify(path, patched, mode):
    scope, reason = provenance(path, patched)
    kind = source_kind(path)
    if scope == "generated":
        return scope, "generated", reason
    if not mode.startswith("100") or kind == "non-code":
        return "non-code", "non-code", "Documentation, configuration, asset, fixture or other data"
    return scope, kind, reason


def inventory(revision):
    patched = patched_fsr_files(revision) | patched_network_files(revision)
    tree = git("ls-tree", "-r", "-z", "--full-tree", revision)
    entries = []
    for entry in tree.rstrip(b"\0").split(b"\0"):
        metadata, name = entry.split(b"\t", 1)
        mode, _, oid = metadata.decode().split()
        path = os.fsdecode(name)
        scope, status, reason = classify(path, patched, mode)
        entries.append(dict(path=path, blob=oid, scope=scope, status=status, reason=reason, score=None))
    return entries


def rule_fingerprint(root):
    import hashlib

    path = Path(root) / ".codescene/code-health-rules.json"
    return hashlib.sha256(path.read_bytes()).hexdigest() if path.is_file() else "default"
