# Composition

Use the complete expression in one place, as in `SFGiant(.folder(container: .bee))`, so the build plug-in can see each part. Check the whole result with `preview`. Keep an identifying silhouette and add only the detail needed to distinguish the state.

## Choose the operation

- **Inside.** Use `.folder(container: .bee)` or `.book.closed(container: .person)`. Search with `--kind container` to check the outer shape. The inset uses its filled cut when available. A plain inset can turn or flip. For a laptop use `.laptopcomputer(container: .person)`.
- **In front.** In `.photo.on(.camera)` the photo goes in front. Two layers stagger by default. Use `.arrow.down.on(.laptopcomputer, position: .top, overlap: .erase)` to cross an edge or `.heart.on(.circle, position: .center, scale: 0.6)` to center. Adjust with `offset: .percent(x: 3, y: 6)`.
- **Overlap.** Two outlines default to `.normal`, which hides the back inside the front outline without adding a gap. Filling either symbol defaults to `.erase`, which adds a transparent gap. Use `.hammer.on(.house, overlap: .erase)` for a gap around an outline, `overlap: .normal` for no gap or `overlap: .intersect` to clear only shared ink. An explicit choice survives a later fill.
- **Badge.** Use one approved badge from `--kind badge`. Start with `.folder.badge(.plus.circle)`. For deliberate placement use `.folder.badge(.person, scale: .large, position: .bottomTrailing, x: 1, y: -2)`. Positive y moves down. Omit position and offsets for a native match.
- **States.** Check that the fill exists. Try `.folder(container: .heart).fill` or `.folder(container: .person).slash.badge(.gearshape)`. A slash can resolve to an existing slashed symbol. Preserve the original meaning and avoid redundant badges or slashes.
- **Turn or reflect.** Use `.leaf.flip(.horizontally).on(.jar)` for a single layer, `.photo.on(.rectangle).rotated(degrees: 30)` for the pair. Positive angles are clockwise. An added slash and badge stay upright. To turn only an inset, use `.folder(container: .person.rotated(degrees: 45))`.
- **Letters and numbers.** Try `.letter(.m).folder`, `.character(.ampersand).square`, `.number(67).circle` or `.text("AB").circle`. Numbers clamp to 0…999. Text keeps up to three letters and digits and displays capitals. Use literals to compare representative values.

## Build and diagnose

The required `SFGiantBaker` plug-in supplies Apple and custom names on each consuming target. Keep an asset catalog in Xcode targets. Unused names are absent from autocomplete. For a missing member, check spelling, the target’s plug-in and the build log before changing APIs. For a Swift package use `swift build --build-system swiftbuild --target TARGET`. To launch a Mac executable, use `swift run --build-system swiftbuild -Xlinker -rpath -Xlinker @executable_path PRODUCT` so it can load the framework beside it. See [setup](https://sfgiant.app/docs/#build-plugin) and [backports](https://sfgiant.app/docs/#backports).

Use `SFName(.bee.fill)` for type erasure after composing. Start with `SFName.folder` where Swift needs explicit context. Write each branch in full, for example `selected ? SFName(.folder.fill) : SFName(.folder)`. Effects on a live composition can animate layers separately.

For runtime strings, list possible artwork in Swift with `SFGiant.include(.squirrel, .folder(container: .bee))`. Handle nil from `SFName(named: "squirrel")` or `SFName(spec: "folder(bee)")`. A spec accepts a name or a plain inset, without modifiers. If live runs such as initials are invisible to the scanner, list one the same way, as in `SFGiant.include(.text(initials).circle)`, so the plugin adds their font. Pass a `String` variable. A literal is compiled into a symbol and doesn’t add the font. See [runtime names](https://sfgiant.app/docs/#runtime-symbols) and [live text](https://sfgiant.app/docs/#rounded).
