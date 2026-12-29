# Vibe-Coding Center (VCC)

Practical, educator-friendly guidance for creating websites with AI: purposeful design, safer code, student privacy, accessibility, and evidence before release.

**[Open VCC](https://mguhlin.github.io/vcc/)** · **[Complete download](https://mguhlin.github.io/vcc/downloads/vcc-complete.zip)**

## Start with your project

1. Read the educator introductions and open **Supplementals → Start here** on the site.
2. Download `WEB_DESIGN.md`, `EDU_COMPLIANCE.md`, and `securevcc/securevcc.md` into your project root. The last file should be named `securevcc.md` there.
3. Copy `templates/PROJECT_BRIEF.md` into your project root and complete it without student information.
4. Explicitly ask your coding assistant to read and apply all three instruction files. If it cannot access files, attach or paste them. Presence alone is not activation.
5. Use `templates/PROMPTS.md` and `templates/LAUNCH_REVIEW.md` to gather evidence and unresolved decisions. Engineering checks do not replace school authorization or legal review.

## What is included

- Four featured Markdown guides: Web Design, Security, Education Privacy, and Vibe-Code Rescue
- 32 reusable skills with full Markdown, project prompts, concept images, and a sidebar browser
- 36 agent-ready skill exports with individual setup and use prompts
- All SecureVCC reference and provenance materials, including its original upstream archive
- Project brief, prompt pack, launch review, and instruction-pointer examples
- Four-checks cartoon hero and a coordinated series of four featured-guide illustrations
- Classroom-sharing and publishing cartoons with text walkthroughs, optimized web images, and PNG downloads
- A focused GitHub shelf with optional additions labeled by instruction-file coverage
- Supplemental resource library, start, classroom-sharing, and blog pages in a shared navigation dropdown
- An About page linked from every site footer
- Resource notes preserving the decisions for the original supplied bookmarks
- Static HTML/CSS/JS, Markdown sources, rebuild and packaging scripts

Third-party recommended repositories are linked, not installed or redistributed. See [CREDITS.md](CREDITS.md) for reuse details and [RESOURCE_REVIEW.md](RESOURCE_REVIEW.md) for review scope.

## Open or host the center

Unzip the complete bundle and open `index.html`. The guides, relative links, search, and reminders work directly as local files; clipboard copying may require a secure hosted context. External references require internet access. No service worker or installable PWA is provided.

To preview with HTTP, run `python3 -m http.server 4186 --bind 127.0.0.1` from this folder. Host the folder as static files; GitHub Pages publishes this repository’s main branch root. The `.nojekyll` file preserves static file paths.

## Rebuild

Python 3.10 or newer and `markdown-it-py` (see `requirements.txt`) are needed to refresh the readable guides. They are build tools, not visitor dependencies.

```sh
python3 -m pip install -r requirements.txt
python3 scripts/build.py
python3 scripts/validate.py
python3 scripts/package.py
python3 scripts/verify_package.py
```

Optional browser verification: install the development dependencies with `npm install`, install a Playwright Chromium browser with `npx playwright install chromium`, serve the site locally, and run `npm test`. Set `VCC_URL` to the local or authorized live site. `VCC_CHROME` can point to an existing Chrome executable. The browser checks cover primary interactions, a sampled keyboard flow, mobile/reflow, and automated axe scans; they do not replace assistive-technology or full WCAG review.

Packaging puts every public project component except Git metadata, caches, local environment files, Python/Node environments, and the output archive itself into `downloads/vcc-complete.zip`, with a SHA-256 manifest. Do not include credentials or private project data.

## AI agent setup and use

The [VCC agent directions page](https://mguhlin.github.io/vcc/guides/ai-agent.html) links to `AGENT_GUIDE.md`, generated `llms.txt`, and `agent-skills.json`. The four featured guides and each of the 32 reusable skills include a visible agent section with a direct `SKILL.md` download and separate copyable setup/use prompts. These prompts create local skill files only when requested and apply workflows within existing project instructions and user authorization.

Edit `AGENT_GUIDE.md`, `agent-resources/featured.json`, `agent-resources/HOME_PROMPT.md`, the original guide Markdown, and `skills/catalog.json` as appropriate. `scripts/agent_resources.py` generates all 34 `agent-skills/<name>/SKILL.md` exports, normalizing frontmatter and adding source/reuse footers. The original bodies and attribution are retained. Exported Web Design receives skill metadata; the Education report template uses a project revision field. The generated files are distribution copies, not independently maintained sources or skills installed in this checkout. Rebuild with `scripts/build.py` before validating and packaging.

`downloads/vcc-agent-skills.zip` contains all 36 exported skill folders, an agent readme, and the directory. The existing 32-skill project-starter ZIP remains available. The complete VCC bundle and SHA-256 manifest include both collections and the machine-readable entry points. Codex project/personal scope and invocation guidance cites OpenAI's documentation; other hosts should use their supported locations. No installer, dependency, backend, or external AI connection is added.

## Vibe-Code Rescue

[Vibe-Code Rescue](https://mguhlin.github.io/vcc/guides/rescue.html) is the fourth front-page guide. Its maintained source is `rescue/VIBE_CODE_RESCUE.md`, adapted from the supplied ZIP; provenance and changes are in `rescue/SOURCES.md`. It focuses on reproducible setup, useful diagnostics, focused repairs, and repair/rebuild/retire decisions. The security-specific baseline and new `SUPPLY-03` / `OPS-04` checks are integrated into `securevcc/securevcc.md`, which generates the existing security page. Both guides link to each other and remain usable as standalone Markdown. The complete VCC ZIP and checksum manifest include the maintained files and original rescue illustration. The 32 reusable skills remain in their sidebar collection.

SecureVCC also integrates the creator-supplied `agysecurity.md` framework. Its [browser-local audit](https://mguhlin.github.io/vcc/guides/security.html#browser-local-security-and-privacy-audit) includes a five-phase workflow, 12-domain crosswalk, privacy/import/state checks, synthetic regression cases, and a copyable audit prompt. The maintained Markdown, agent-ready export, and both VCC bundles carry the integrated guidance. The original input and adaptation notes live in `securevcc/sources/agysecurity.md` and `securevcc/SOURCES.md`.

## Reusable skills

[The One-Page Reflection](https://mguhlin.github.io/vcc/guides/skills.html#one-page-reflection) compares three predictions with observed results and identifies a next step. [Download the skill and prompt](downloads/one-page-reflection.zip).

[Illustrated Field Guide](https://mguhlin.github.io/vcc/guides/skills.html#illustrated-field-guide) turns any topic into a printable lesson or series. [Download the skill and prompt](downloads/illustrated-field-guide.zip).

[Write With a Clear Voice](https://mguhlin.github.io/vcc/guides/skills.html#write-with-a-clear-voice) includes ten writing exercises, a revision checklist and a [standalone workshop download](downloads/write-with-a-clear-voice.zip).

Open [Reusable skills](https://mguhlin.github.io/vcc/guides/skills.html). The seven original supplied files, two CC0 repository adaptations, 14 creator adaptations, supplied Build Texas Classroom Crosswalk skill, original Go App Builder workflow, and Lance Eaton Audiobook Maker adaptation live under `skills/<name>/SKILL.md`. Each folder includes an authored `PROJECT_PROMPT.md`. The catalog lives in `skills/catalog.json`; the introduction is `supplementals/REUSABLE_SKILLS.md`. Edit these Markdown and catalog sources before rebuilding. `scripts/skills_library.py` renders the workspace and original SVG wireframes, includes the new WebP hero artwork, and creates a deterministic `downloads/reusable-skills.zip`. The complete archive includes all of them. Attribution and adaptation notes are in `skills/SOURCES.md`.

The [PageSpindle companion app](https://mguhlin.github.io/pagespindle/) supplies local narration for Audiobook Maker. It skips Markdown formatting in derived speech without requiring AI cleanup, while retaining source formatting and project backups. Browser and desktop capabilities, downloads and verification limits are maintained in its separate repository.

The skills workspace lists titles alphabetically. On desktop, the reading rail keeps search and downloads in view while the title list scrolls. On phones and narrow windows, open the skill picker and scroll the page to browse. Selecting a skill closes the picker, and Browse skills opens it again. Copy buttons preserve the complete source; the fallback selects text for manual copying. Direct fragment links, browser history, search, individual downloads, and a no-JavaScript reading route keep the collection usable. Navy text, silver surfaces, and a blue selection marker carry through the shared theme and skill concept sketches. Alternatives considered were an accordion and a sequential wizard; the sidebar supports repeated browsing and copying with fewer steps. Twelve entries use vector interface plans. The 14 creator adaptations use editorial hero artwork with descriptive alternatives. Neither represents a working application. Hero generation prompts are preserved in `assets/skills/heroes/PROMPTS.json`. The library remains public/static (Tier 0); filter state stays in memory, and clipboard writes occur only on request. The proposed projects default to local manual scaffolds and require separate review before external AI integration.

## Add a resource

Add its Markdown source, introduction, and build mapping in `scripts/build.py`. Supplemental pages use `supplementals/` for Markdown and `guides/` for rendered HTML; add their links to `SUPPLEMENTALS` in the build script to update navigation everywhere. Add a catalog entry in `supplementals/RESOURCE_LIBRARY.json` with a category and download link; paths are relative to the project root. Document sources, licensing, the intended audience, and testing limits. Rebuild, validate, and package so online and downloaded copies agree. Keep public material free of maintenance timestamps and dated status labels.

VCC is a public/static resource library. It uses no visitor account, uploads, analytics, remote fonts, or application backend. GitHub Pages receives hosting requests. Search and reminder values remain in page memory. External services receive requests only when their links are followed.

## Design decision

VCC’s primary job is helping an educator find a useful guide or download in under a minute. A searchable field-guide library was chosen over a step-by-step wizard or a promotional landing page: visitors can enter at the task they already have, keep the full reference nearby, and download immediately. This is a design goal, not a measured user-study result.

The character is practical, warm, and deliberate. The interface uses white pages, a dark blue header with silver text, and blue and silver accents, with readable system text and serif headings. The Four Checks Before You Share cartoon introduces the four featured guides in a navy-and-silver two-by-two comic. It displays beside the hero text with full-size and text-version links. The original Three Essential Checks image is retained in the classroom-sharing guide. The GitHub and Netlify cartoons share a supplemental publishing page with text walkthroughs and original downloads. Four instruction-guide cards pair titles and short descriptions with matching navy-and-silver workbench illustrations. The same artwork appears in the guides. Each complete card links to its explanation page; on mobile, the cards stack for readable images. The reusable-skills introduction and download section follow the cards. The searchable eight-resource catalog lives under Supplementals → Resource library, with numbered entries and direct file downloads. Supplemental workflows live on their own reading pages, reached through a native disclosure dropdown shared by the homepage and all guides. The homepage keeps the three core guides, companion rescue guide, download, and Flipboard preview easy to scan. The Supplemental menu links to the repository shelf, agent directions, and About. Spacing follows a 4-pixel scale, controls share clear focus states, and motion is unnecessary. Mobile stacks the same content in reading order. English is the authored interface language. The engineering accessibility target is WCAG 2.2 AA, without a conformance claim. The site is public/static (Tier 0) and has no student-data collection workflow.

The rescue addition extends the established guide layout and palette. The primary educator tasks are choosing audit versus repair, downloading the workflow, and reaching detailed security checks. The existing reading rail, native links, and a copyable audit prompt support those tasks without new dependencies, accounts, or data collection. Verification covers the fourth card, linked guides and downloads, copy action, keyboard access, narrow-screen reflow, and automated accessibility checks.

The Web Design featured guide incorporates a focused Modern Web Guidance adaptation in `WEB_DESIGN.md` and an educator explanation in `supplementals/MODERN_WEB_GUIDANCE.md`. It covers platform features, browser targets, fallbacks, text scaling, and measured loading/interaction improvements. The same source flows into `agent-skills/vcc-web-design/SKILL.md` and the all-skills bundle. Upstream code and CLI packages are linked resources, not runtime dependencies.

The Web Design workflow also covers preservation baselines, task-based navigation, focused homepages, substantive topic collections, authentic trust evidence, and conditional guidance for learning catalogs and purchase journeys. It preserves product-specific terms and intent through sign-in, separates purchase consent from newsletters and release notifications, and distinguishes fixture results from observed provider delivery. These are reusable design lessons; no private business records, provider credentials, fixed homepage template, or new commerce/tracking integration is included.

The Reusable Skills introduction pairs its explanation with compact toolbox artwork, capped at 320 CSS pixels on desktop and 280 on stacked layouts. It uses the open space beside the copy without enlarging the page hero.

See [MAINTAINING.md](MAINTAINING.md) for isolated setup, maintained-versus-generated file boundaries, diagnostics, complete-archive verification, publishing checks, and recovery without discarding work.

## Go App Builder

[Go App Builder](https://mguhlin.github.io/vcc/guides/skills.html#go-app-builder) is a generic workflow for standalone Go/Wails desktop applications and shared-Go Windows, macOS, Linux, Android APK/AAB, iOS, and browser adapters. Its maintained folder is `skills/go-app-builder/`; the main instructions, project prompt, platform references, source guide, and optional agent metadata are available in [one skill ZIP](downloads/go-app-builder.zip), both collection bundles, and the complete VCC download. Reading the files requires no installation and does not execute an app.

The workflow separates feature parity from framework labels, offline operation from clean-machine offline installation, and passing compilation from installed-platform evidence. It integrates the four VCC review tracks and current upstream guidance without promising universal file-provider atomicity, secure erasure, native-event provenance, accessibility conformance, or app-store acceptance. The website itself remains a public static library; no application runtime, visitor upload, analytics, or external AI service is added.

## WebDecks

[WebDecks](https://mguhlin.github.io/vcc/guides/skills.html#webdecks) adds Miguel Guhlin’s MIT-licensed Web Deck v5 presentation system. The [complete skill ZIP](https://mguhlin.github.io/vcc/downloads/webdecks.zip) includes the skill, project prompt, specification, standalone chatbot edition, framework CSS/JavaScript, starter markup, and license. The starter is downloaded as `.html.txt`; rename it to `.html` in your project. These files also travel in both skill collections and the complete VCC download. Maintain framework behavior in [mguhlin/webdecks](https://github.com/mguhlin/webdecks), then refresh these distribution snapshots.

SecureVCC also includes installed-mobile release checks inspired by the App Store Compliance Playbook. Read [the mobile worksheet](securevcc/ANDROID_RELEASE.md) and use `scripts/check_android_release.py` on final signed APK bytes with official Android build-tools. Reports distinguish scoped static evidence from runtime, privacy, accessibility and store-account decisions. No upstream hooks or rule packs are installed or bundled.
