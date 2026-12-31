---
name: sf-giant
description: Find, visually compare and compose Apple and SF Giant symbols for SwiftUI. Use when choosing icons by meaning, writing SFGiant expressions, or fixing symbol names, badges, layers or build plug-in integration. For drawing new artwork use SF Builder separately.
---

# SF Giant

Start with the action or state the person should recognize. Respect a requested symbol or composition. Otherwise prefer a clear existing symbol, then try a composition if it adds meaning. Suggest drawing with SF Builder only if the library cannot express the idea.

## Find candidates

Use the tool next to this file. The installer keeps it here. For a different checkout, use its own `scripts/sfgiant` inside this skill.

```sh
giant="$HOME/.local/share/sf-giant/skills/sf-giant/scripts/sfgiant"
"$giant" --version
"$giant" search 'recurring payments' --limit 5
"$giant" search 'save money' --source custom
"$giant" search 'add' --kind badge
"$giant" search 'folder' --kind container
```

Search works offline. Try the task, synonyms and a visual description separately. A suggestion is a partial match. Check the use and shape, especially for ambiguous words. Use `--source system` for Apple names, `--json` for structured results. With `--kind badge` or `--kind container` the Swift shows a working example with a sample base or inset. Replace that part.

## Compare the actual drawings

For a visual choice, preview a short list and **open the resulting PNG**. Compare silhouettes at the intended size, especially crowded details at 17 pt. The tool accepts catalog names and literal dot expressions. Put each expression in single quotes so the shell preserves it. It prints the Swift that compiled. Add `--rtl` to inspect a directional design right to left.

```sh
giant="$HOME/.local/share/sf-giant/skills/sf-giant/scripts/sfgiant"
"$giant" preview piggybank dollarsign.jar '.jar(container: .dollarsign)'
"$giant" preview '.folder(container: .bee).badge(.plus.circle)' '.photo.on(.camera)' '.text("AB").circle'
```

Previews build an isolated macOS client with Xcode 26.4 or later. SwiftPM needs to write to its cache and may download the package binaries on first use. No app edits, SF Builder or Mac viewer are needed.

- For a Swift diagnostic, correct the name or expression and retry.
- If the agent sandbox blocks SwiftPM’s sandbox or cache, request approval to run just the preview outside the agent sandbox. Keep SwiftPM’s protections enabled. If access is unavailable, continue with offline search and say which previews remain unverified.

## Use in the project

- Compare the tool version with the project's `sf-giant` pin in `Package.resolved`. When versions differ prefer the skill inside the resolved package if present. Otherwise check its public interface and build against the pin. Leave dependency checkouts and version pins alone.
- Import `SwiftUI` and `SFGiant`. Use `SFGiant(.bee.fill)`, `Label("Archive", sfGiant: .archivebox)` or, for a single catalog entry, `Image(sfGiant: .squirrel)`. Give standalone controls a localized action label. Start numeric parts with an underscore, as in `._42.circle` and `.sparkles._2.reversed`.
- Read [Composition](references/composition.md) when combining names, using runtime values or troubleshooting the plug-in. The [SwiftUI guide](https://sfgiant.app/docs/) covers the latest release.
- For implementation requests, make the change and build the actual target. Check the relevant deployment target and appearance. A Mac preview only verifies the expression on this Mac. For a recommendation, give the best choice, the Swift and the visual reason it fits.
