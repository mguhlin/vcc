# Go and Wails standalone applications

Read when planning, building, porting, or packaging a standalone Go/Wails application (Windows, macOS, or Linux desktop) or evaluating Wails mobile/server modes. Read alongside [desktop.md](desktop.md) for OS-level authority, signing, and runtime contracts, and [ios.md](ios.md) or [android.md](android.md) when mobile targets are in scope.

## Pin the Wails version and standalone deliverable

Resolve the pinned Wails major/minor release before generating code, build tags, or packaging tasks. Do not mix v2 and v3 conventions:

- **Wails v2:** `wails.json`, single-window `wails.Run`, `runtime.*` helpers, `wails build`, and Linux WebKit2GTK 4.0/4.1 tags (`webkit2_41`).
- **Wails v3:** `wails.yaml` or `build/` Taskfiles, procedural multi-window `application.New`, Services with static TypeScript/JavaScript binding generation, `wails3 build` / `wails3 package`, GTK4/WebKitGTK 6.0 defaults (with version-limited GTK3 support), optional headless/HTTP `-tags server`, and experimental iOS/Android hosts. ([Wails status](https://wails.io/status/), [Wails v3 build guide](https://wails.io/guides/build/building/), [Wails v3 server build](https://wails.io/guides/server-build/))

Clarify which standalone deliverable is actually promised before designing storage or installers:

1. **Portable standalone binary/folder:** zero-install, runnable from an ordinary folder or removable drive, with an explicit writable data-directory rule and stated OS webview prerequisite.
2. **Offline native installer:** NSIS/MSIX, DMG, or Linux package/bundle that installs and runs cleanly without internet access, including any required webview runtime installer.
3. **Bundled-runtime package:** carries its own webview or library closure (such as Windows WebView2 Fixed Version or a self-contained AppImage) with explicit servicing, license, and size obligations.

## Keep the frontend lean and prove production embeds

Match frontend complexity to the task. For small, durable standalone utilities, embedded vanilla HTML/CSS/ES modules with zero Node/npm build toolchain can be easier to audit, reproduce, and maintain than a full bundler stack. When using a frontend toolchain (such as Vite/TypeScript), pin lockfiles and treat generated bindings as build-checked outputs that must stay synchronized with exported Go methods. ([Wails services](https://wails.io/features/bindings/services/), [bindings best practices](https://wails.io/features/bindings/best-practices/))

Wails development mode reverse-proxies a local frontend server, whereas production embeds static assets via `//go:build production` and `embed.FS`. **Always qualify the production embedded build, not only `dev` mode:**

- Verify relative asset paths, SPA fallback routing, fonts, icons, and MIME types from embedded assets.
- Confirm zero external CDN scripts, remote fonts, or undisclosed telemetry requests during offline launch.
- Confirm DevTools/inspector flags, dev-server proxies, and unrequested source maps are disabled or explicitly gated in release builds.

## Enforce Wails-specific security boundaries

Apply [desktop.md](desktop.md) for OS-selected file capabilities and forged drag-and-drop provenance testing, plus these Wails-specific controls: ([Wails security guide](https://wails.io/guides/security/))

- **Bind a narrow adapter struct:** Wails exposes every exported method on a bound struct/service to the renderer. Wrap the Go core in a small, explicit UI-adapter facade rather than binding domain repositories, filesystem helpers, or OS utilities directly.
- **Constrain CSP and WebView navigation:** Set a strict Content Security Policy through Asset Server middleware that permits required Wails runtime injection while blocking unintended remote origins or script injection. Prevent drag-navigation or unconstrained `<a href>` links from replacing the app UI with arbitrary local files or external pages. Open external links only through a Go helper that allowlists safe schemes (`https://`, rejecting `file://`, `javascript:`, and arbitrary OS protocol handlers).
- **Avoid large JSON/base64 bridge copies:** Passing large documents through JSON-serialized Wails bindings multiplies memory across Go and JavaScript. Keep heavy file reads/writes in Go behind capability handles, or stream through capability-scoped Asset Server handlers with explicit size and concurrency bounds.
- **Treat second-instance and OS launch inputs as untrusted:** Standalone desktop apps commonly use `SingleInstanceOptions` (`OnSecondInstanceLaunch`) for file associations, custom URL schemes, or CLI arguments. Validate `Args`, `WorkingDir`, and `AdditionalData` as untrusted external input, and use Wails v3's `EncryptionKey` option when sensitive payloads could cross instance IPC. ([Wails single instance](https://wails.io/guides/single-instance/))

## Design desktop ergonomics and writable state

- **Writable state directories:** Installed apps in `Program Files` or `/Applications` (and macOS App Translocation) cannot write beside the executable. Use OS-standard locations (`os.UserConfigDir`, `os.UserCacheDir`, or platform app-data directories) by default; enable side-by-side portable storage only when explicitly designed and tested for read-only failure.
- **Windows WebView2 `UserDataFolder`:** Configure an explicit, writable, app-scoped WebView2 user data directory rather than letting WebView2 default beside a read-only installed executable. Verify ordinary non-admin launch, cleanup on reset/uninstall, and behavior when the data folder is unwritable. ([WebView2 user data folder](https://learn.microsoft.com/en-us/microsoft-edge/webview2/concepts/user-data-folder))
- **macOS native menus and shortcuts:** Wire a native macOS Application and Edit menu (`Cmd+C/V/X/A/Z/Q`); without an Edit menu in a macOS `WKWebView`, standard clipboard and undo shortcuts inside inputs can silently fail. ([Wails application menus](https://wails.io/features/menus/application/))
- **Window lifecycle, dialogs, and printing:** Use native file/message dialogs (`app.Dialog`) for OS-authenticated resource selection. Coordinate `ShouldClose` / `OnBeforeClose` / `ShouldQuit` with unsaved-work prompts, multi-window teardown, system-tray persistence, and Go context cancellation so quitting neither loses unsaved edits nor hangs on shutdown. Because `window.print()` may fail in desktop webviews, test Wails native printing or provide an explicit PDF/document export fallback. ([Wails file dialogs](https://wails.io/features/dialogs/file/), [Wails frontend runtime](https://wails.io/reference/frontend-runtime/))

## Verify Wails packaging and native CI pipelines

Wails builds depend on CGO and platform-native packaging tools (`makensis`, `hdiutil`, GTK/WebKit headers). Do not treat `GOOS=... go build` as a complete standalone Wails release pipeline; use native OS build runners or explicitly qualified cross-build containers and test the produced installer on each target OS. ([Wails cross-platform builds](https://wails.io/guides/build/cross-platform/), [Wails signing guide](https://wails.io/guides/build/signing/))

- **Windows (`build/windows/`):** Inspect NSIS/MSIX scripts before promising offline installation. Default NSIS templates that invoke the online WebView2 Evergreen bootstrapper fail offline-install claims; package a publisher-verified full offline Evergreen installer or a Fixed Version strategy instead. Sign the compiled `.exe` *before* NSIS packs it, then sign the installer itself, and verify DPI awareness (`PerMonitorV2`) and icons. ([Wails Windows builds](https://wails.io/guides/build/windows/))
- **macOS (`build/darwin/`):** Verify `Info.plist` metadata (bundle ID, minimum OS, document types/URL schemes), universal `arm64`+`amd64` slices across the launcher *and* every bundled helper/library when promising universal support, inside-out Developer ID signing, notarization, stapling, and post-extraction launch. ([Wails macOS builds](https://wails.io/guides/build/macos/))
- **Linux (`build/linux/`):** Pin the exact GTK/WebKit ABI (`libwebkitgtk-6.0` vs `libwebkit2gtk-4.1`), verify `.desktop`, icon, and `WMClass` integration, and test actual Wayland and X11 sessions (including WebKitGTK GPU/DMABUF rendering and AppImage bubblewrap sandbox paths on clean non-developer systems). ([Wails Linux builds](https://wails.io/guides/build/linux/))

Original educational prose by Miguel Guhlin for [VCC](https://mguhlin.github.io/vcc/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Linked materials retain their own terms.
