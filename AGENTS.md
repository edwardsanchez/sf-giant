# Using SF Giant

Read the [SF Giant documentation](https://sfgiant.app/docs/) for SwiftUI examples and the SF Builder guide.
The site covers only the latest release. Compare the package version shown at the top
of the page (`#package-version`) with this checkout’s `VERSION` (1.3.0) and the app’s
resolved dependency in `Package.resolved`.

For symbol selection and composition, use the [sf-giant skill](https://sfgiant.app/docs/#sf-giant)
in `skills/sf-giant` in this package. It can search by intent and preview SwiftUI
expressions without SF Builder or the Mac app.

If the versions differ or the site is unavailable, check the installed module’s
public interface and build against the resolved package before using an API.
Build with Xcode 26.4 (Swift 6.3) or newer. Older compilers cannot import the module.
Apply the required SFGiantBaker plug-in to each target using SF Giant. Follow the
[setup guide](https://sfgiant.app/docs/#build-plugin) and list runtime names with `SFGiant.include`.
On macOS, use `swift build --build-system swiftbuild` for command-line builds
so SwiftPM 6.3 compiles the symbol catalog.
Keep app-owned symbols in the app’s asset catalog. Leave dependency checkouts unchanged.
