---
title: "Installation: Source builds and unsupported targets"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/installation.mdx
last_reviewed: 2026-10-06
verified_against: "headroom@0d7d61d (2026-10-06)"
task: "Use Installation: Source builds and unsupported targets."
relates_to: ["headroom-docs-content-docs-installation", "headroom-docs-content-docs-installation-2", "headroom-docs-content-docs-installation-4"]
---

# Installation

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/installation.mdx · Verified against: headroom@0d7d61d (2026-10-06) · Last reviewed: 2026-10-06 · Task: Use Installation: Source builds and unsupported targets.

## Source builds and unsupported targets

Windows x86_64, Intel/Apple Silicon macOS, and Linux x86_64/aarch64 have
release wheels. If pip selects the source distribution on another target (or
because a matching wheel is unavailable), the build needs Rust plus the
platform C/C++ toolchain. On Windows without MSVC on `PATH`, for example,
you'll see:

```text
error: linker `link.exe` not found
note: please ensure that Visual Studio 2017 or later, or Build Tools for
Visual Studio were installed with the Visual C++ option
```

To install the prerequisites:

1. **MSVC toolchain** — install **[Build Tools for Visual Studio](https://visualstudio.microsoft.com/visual-cpp-build-tools/)**
   and select the *"Desktop development with C++"* workload (this gives
   you `link.exe`). VS Code on its own is not enough.
2. **Rust** — install via [rustup](https://rustup.rs/). Choose the
   `stable-x86_64-pc-windows-msvc` toolchain so Cargo uses the MSVC
   linker you just installed.
3. **Open a fresh PowerShell** so the installer's PATH updates take
   effect, then run the install:

   ```powershell
   uv tool install --python 3.13 "headroom-ai[all]"
   # or
   pip install "headroom-ai[all]"
   ```

If you'd rather avoid a source build, use a supported interpreter/platform or
run Headroom through Docker — see the [Docker](#docker) section below.

## pipx

`pipx` creates one virtual environment per app. If that environment uses an
unsupported Python version, `pipx` may resolve an older compatible Headroom
release instead of the newest one.

Use Python 3.13 explicitly. If you already use uv, prefer the
[`uv tool`](#cli-install-with-uv) path above.

```bash
pipx install --python python3.13 "headroom-ai[all]"
```

For a pinned release, replace `<version>` with the version you require:

```bash
pipx install --python python3.13 "headroom-ai[all]==<version>"
```

Check which Python an existing `pipx` environment uses:

```bash
pipx list
```

## Verify the install

```bash
python -c "import headroom; print(headroom.__version__)"
```

## TypeScript / Node.js

The TypeScript SDK is published as `headroom-ai` on npm. It requires **Node.js 18+**. It is a library you import — it does **not** install the `headroom` CLI (`headroom wrap`, `headroom proxy`, etc.), which ships only with the Python package above.

```bash
npm install headroom-ai
```

Or with other package managers:

```bash
pnpm add headroom-ai
yarn add headroom-ai
```

<Callout type="info" title="The TS SDK needs a running proxy">
The TypeScript SDK sends messages to the Headroom proxy over HTTP for compression. The proxy runs the full compression pipeline (Python). Start it before using the SDK:

```bash
pip install "headroom-ai[proxy]"
headroom proxy --port 8787
```

Then point the SDK at it:

```ts
import { compress } from 'headroom-ai';

const result = await compress(messages, {
  baseUrl: 'http://localhost:8787',
});
```
</Callout>

### Verify the install

```bash
node -e "const h = require('headroom-ai'); console.log('headroom-ai loaded')"
```
