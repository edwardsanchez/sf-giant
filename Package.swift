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
        .binaryTarget(name: "SFGiant", url: "https://sf-giant-releases.edwardsanchez.workers.dev/sf-giant/1.1.0/b6c62636f6bb/SFGiant.zip", checksum: "61f850be86fecfaedfd88106c6f2599a7482a194c1ea160b993414f155d9bba8"),
        .binaryTarget(name: "SFGiantRoundedFont", url: "https://sf-giant-releases.edwardsanchez.workers.dev/sf-giant/1.1.0/b6c62636f6bb/SFGiantRoundedFont.zip", checksum: "f41922e20b34da2b2a37c87ec56687b31eeb64d16c3a19453e1a8429f462bfdf"),
        .binaryTarget(name: "SFGiantBakerTools", url: "https://sf-giant-releases.edwardsanchez.workers.dev/sf-giant/1.1.0/b6c62636f6bb/SFGiantBaker.zip", checksum: "e03d451dacc86fa3c7c1c16442d1628ab83aace05e5965bbf58bad00b8b958ee"),
        .plugin(name: "SFGiantBaker", capability: .buildTool(), dependencies: ["SFGiantBakerTools"])
    ]
)
