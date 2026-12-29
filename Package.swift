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
        .binaryTarget(name: "SFGiant", url: "https://sf-giant-releases.edwardsanchez.workers.dev/sf-giant/1.0.0/c7df3f44b5c8/SFGiant.zip", checksum: "a8ff3516b6c47971970db8e76ac7e38b44eb0fa7711d3ab7a9cc1d3243ece94b"),
        .binaryTarget(name: "SFGiantRoundedFont", url: "https://sf-giant-releases.edwardsanchez.workers.dev/sf-giant/1.0.0/c7df3f44b5c8/SFGiantRoundedFont.zip", checksum: "8f42db3ec54241e29d1f3a028a69df30cee6d826a5df95b9e731a6a60b2a28e2"),
        .binaryTarget(name: "SFGiantBakerTools", url: "https://sf-giant-releases.edwardsanchez.workers.dev/sf-giant/1.0.0/c7df3f44b5c8/SFGiantBaker.zip", checksum: "0b20739d3bea4fb1fe2b338c1fffcad0ee5787184b857d66a6b016c27d3aabe5"),
        .plugin(name: "SFGiantBaker", capability: .buildTool(), dependencies: ["SFGiantBakerTools"])
    ]
)
