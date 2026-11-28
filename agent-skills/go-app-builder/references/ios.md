# iOS delivery with a shared Go core

Use this reference for an installed iOS or iPadOS application sharing Go logic. Installed iOS apps, macOS apps, Android APKs/AABs, and iOS Safari/PWA web apps are distinct deliverables with different sandboxes, signing rules, and review constraints.

## Select and prove the iOS integration route

Choose and spike the native host boundary before porting features:

- **Native SwiftUI/UIKit host + Go XCFramework (recommended default for native UX/accessibility):** Build a narrow, binding-compatible Go facade with `gomobile bind -target=ios` into an `.xcframework` containing distinct `ios-arm64` device and simulator slices. Respect `gobind` exported type/error restrictions and recover/convert errors inside Go so panics cannot crash the host process. ([gomobile](https://pkg.go.dev/golang.org/x/mobile/cmd/gomobile), [gobind types](https://pkg.go.dev/golang.org/x/mobile/cmd/gobind#hdr-Type_restrictions), [XCFramework bundles](https://developer.apple.com/documentation/xcode/creating-a-multi-platform-binary-framework-bundle))
- **Experimental Wails v3 iOS host:** Compiles Go backend and web UI into a native UIKit host with `WKWebView`, serving embedded assets natively through a custom `wails://` scheme (`WKURLSchemeHandler`) with no open network port and configuration under `application.Options.IOS`. Official Wails guidance classifies mobile support as experimental; verify exact pinned-release behavior rather than assuming desktop dialog, window, or filesystem parity. ([Wails status](https://wails.io/status/), [Wails iOS guide](https://wails.io/guides/mobile/ios/))
- **Other Go toolkits (Fyne/Gio):** Document iOS packaging with separate rendering, accessibility, and App Store review tradeoffs; verify with a real-device spike before committing.

iOS builds require macOS and a full Xcode installation (command-line tools alone are insufficient). Pin Go, `x/mobile` or Wails revision, Xcode version, iOS deployment target, and Swift/CocoaPods/SPM dependencies. A simulator build does not prove physical-device execution, entitlements, or signing.

## Treat sandboxed files and security-scoped URLs as capabilities

iOS apps operate inside a strict app sandbox; external files are reached through user-mediated document pickers or share extensions, not arbitrary filesystem paths:

- Use `UIDocumentPickerViewController` (or SwiftUI `fileImporter` / `fileExporter`) for user-selected imports and exports. ([UIDocumentPickerViewController](https://developer.apple.com/documentation/uikit/uidocumentpickerviewcontroller))
- Call `startAccessingSecurityScopedResource()` before reading or writing a security-scoped URL and balance every successful call with `stopAccessingSecurityScopedResource()`. Persist access across launches only when justified by the product using security-scoped bookmarks, and handle stale, moved, deleted, or revoked bookmarks gracefully. ([startAccessingSecurityScopedResource](https://developer.apple.com/documentation/foundation/nsurl/1417051-startaccessingsecurityscopedreso))
- Use `NSFileCoordinator` when reading or writing files backed by iCloud Drive or third-party File Providers, and handle undownloaded cloud placeholders, offline provider errors, and permission revocation cleanly.
- Stage output privately inside the app's temporary or container directory, verify complete write/flush/close, and bind picker/save callbacks to operation IDs and workspace generations so cancelled or stale pickers cannot overwrite newer work or resurrect cleared data.

## Design lifecycle, background limits, and WKWebView boundaries

- **Suspension and process termination:** iOS suspends backgrounded apps quickly and can terminate them without notice; Go goroutines pause on suspension and do not grant unlimited background runtime. Handle scene transitions (`UISceneDelegate` / SwiftUI `scenePhase`) to checkpoint non-secret UI state, pause or cancel in-flight work cleanly, and explain when interrupted operations must restart. ([UISceneDelegate](https://developer.apple.com/documentation/uikit/uiscenedelegate))
- **Background work:** Use `BGTaskScheduler` (`BGAppRefreshTask` / `BGProcessingTask`) only for justified deferred work, implement cooperative expiration handlers that cancel Go contexts promptly, and make resumed work idempotent. ([BGTaskScheduler](https://developer.apple.com/documentation/backgroundtasks/bgtaskscheduler))
- **Constrain `WKWebView` hosts:** Serve packaged content through `WKURLSchemeHandler` rather than permissive `file://` access or unauthenticated loopback listeners. Enforce navigation and popup allowlists via `WKNavigationDelegate`, apply CSP to block untrusted origins/scripts, narrow JS-to-native message handlers to capability-gated actions, and disable `isInspectable` / debug tooling in release builds. ([WKWebView](https://developer.apple.com/documentation/webkit/wkwebview), [WKURLSchemeHandler](https://developer.apple.com/documentation/webkit/wkurlschemehandler))

## Keep Keychain, backups, and privacy manifests explicit

- **Keychain Services:** Store device-bound secrets in Keychain with deliberate accessibility attributes (`kSecAttrAccessible...`), not `UserDefaults` or plaintext container files. Distinguish device-bound Keychain protection and optional iCloud Keychain sync from portable cross-platform file formats and explicit user-approved recovery exports. ([Keychain Services](https://developer.apple.com/documentation/security/keychain-services))
- **Backups and cleanup:** App Documents and Application Support data can enter iCloud and encrypted device backups. Mark regenerable caches and sensitive scratch files with `isExcludedFromBackup`, clear only app-owned state on reset, and report cleanup failures truthfully without promising forensic erasure.
- **Privacy manifests (`PrivacyInfo.xcprivacy`):** Include an accurate privacy manifest for the app and verify bundled XCFrameworks/SDKs declare Required Reason API categories (such as file timestamp, system boot time, disk space, or user-defaults APIs exercised by Go/native runtimes) plus truthful App Privacy nutrition-label disclosures. Missing declarations can trigger automated App Store Connect warnings or rejections. ([Privacy manifest files](https://developer.apple.com/documentation/bundleresources/privacy-manifest-files), [Required Reason APIs](https://developer.apple.com/documentation/bundleresources/describing-use-of-required-reason-api))

## Verify signing, distribution channels, and physical devices

- **Signing and packaging identity:** Separate unsigned/simulator `.app` artifacts from signed `.xcarchive` / `.ipa` device packages. Verify bundle identifier, version/build numbers, entitlements, signing certificate (`Apple Development` vs `Apple Distribution`), provisioning profile, and nested framework signatures. Keep certificates, `.p12` keys, and App Store Connect API keys outside source, logs, and shipped archives.
- **Distribution and App Review constraints:** Distinguish Xcode local device installs, TestFlight beta distribution, enterprise/MDM distribution, and App Store release. iOS distribution prohibits downloading executable code or bypassing App Store updates; check current Xcode/iOS SDK submission minimums and App Review Guidelines at release time rather than hardcoding dated thresholds. ([TestFlight](https://developer.apple.com/testflight/), [App Review Guidelines](https://developer.apple.com/app-store/review/guidelines/))
- **Physical-device acceptance:** Qualify the signed installed artifact on real iOS/iPadOS hardware (not only Simulator) for offline launch, document picker open/save/cancel/revoke, VoiceOver, Dynamic Type (large text), safe areas/notch/split-view/orientation, keyboard/external-keyboard navigation, low-storage errors, background suspension/relaunch, and clean upgrade/reinstall. ([Accessibility testing](https://developer.apple.com/documentation/accessibility/performing-accessibility-testing-for-your-app))

Original educational prose by Miguel Guhlin for [VCC](https://mguhlin.github.io/vcc/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Linked materials retain their own terms.
