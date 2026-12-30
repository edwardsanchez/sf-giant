// swift-tools-version: 6.3
import PackageDescription

let package = Package(
    name: "SFGiant",
    platforms: [
        .iOS(.v17), .macCatalyst(.v17), .macOS(.v14), .tvOS(.v17), .watchOS(.v10), .visionOS(.v1)
    ],
    products: [
        .library(name: "SFGiant", targets: ["SFGiant"]),
        // SF Giant Rounded, for runs such as AB or 42 whose text is only known at
        // run time. The SFGiantBaker plugin adds it to an app whose source needs
        // it. Link this product for text the scanner cannot see.
        .library(name: "SFGiantRoundedFont", targets: ["SFGiantRoundedFont"]),
        // Required on each target using SF Giant. Generates the target's
        // Swift names and packages their artwork and metadata.
        .plugin(name: "SFGiantBaker", targets: ["SFGiantBaker"])
    ],
    targets: [
        .binaryTarget(name: "SFGiant", url: "https://sf-giant-releases.edwardsanchez.workers.dev/sf-giant/1.0.1/010666363bea/SFGiant.zip", checksum: "db6bcd8f5d0a4cfc60544761cff62864866c5c79bbdc35c5837e7ee3aec5072e"),
        .binaryTarget(name: "SFGiantRoundedFont", url: "https://sf-giant-releases.edwardsanchez.workers.dev/sf-giant/1.0.1/010666363bea/SFGiantRoundedFont.zip", checksum: "c73384fc72bee4d9f6679cef3b805d9f752f36c2e5a506670420aa4ade4c4f81"),
        .binaryTarget(name: "SFGiantBakerTools", url: "https://sf-giant-releases.edwardsanchez.workers.dev/sf-giant/1.0.1/010666363bea/SFGiantBaker.zip", checksum: "fab17e30c3dfc55ced6bd447d7f38478e2193857a4d05020014f807044e2d830"),
        .plugin(name: "SFGiantBaker", capability: .buildTool(), dependencies: ["SFGiantBakerTools"])
    ]
)
