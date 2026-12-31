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
        .binaryTarget(name: "SFGiant", url: "https://sf-giant-releases.edwardsanchez.workers.dev/sf-giant/1.2.0/f59ed74003f6/SFGiant.zip", checksum: "344863fee0d232b4b3239ea3152e3aae48cbd9450168510f7c3bcc3db744e03e"),
        .binaryTarget(name: "SFGiantRoundedFont", url: "https://sf-giant-releases.edwardsanchez.workers.dev/sf-giant/1.2.0/f59ed74003f6/SFGiantRoundedFont.zip", checksum: "dc2e7089143019bd8ed6d7d7d13f0fb0f0de11a352ff1ea8850d0032d0a97bbd"),
        .binaryTarget(name: "SFGiantBakerTools", url: "https://sf-giant-releases.edwardsanchez.workers.dev/sf-giant/1.2.0/f59ed74003f6/SFGiantBaker.zip", checksum: "b6e4865dbbd599fd209c6da1742f165c7f1aca5211ea5f2d448e9612972905c9"),
        .plugin(name: "SFGiantBaker", capability: .buildTool(), dependencies: ["SFGiantBakerTools"])
    ]
)
