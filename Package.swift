// swift-tools-version: 6.3
import PackageDescription

let package = Package(
    name: "SFGiant",
    platforms: [
        .iOS(.v17), .macCatalyst(.v17), .macOS(.v14), .tvOS(.v17), .watchOS(.v10), .visionOS(.v1)
    ],
    products: [
        .library(name: "SFGiant", targets: ["SFGiant"]),
        // The same library for apps that build for arm64e, with Xcode's Enhanced
        // Security and pointer authentication. Link it instead of SFGiant in
        // every target. Other apps must not embed it.
        .library(name: "SFGiant-arm64e", targets: ["SFGiant-arm64e"]),
        // SF Giant Rounded, for runs such as AB or 42 whose text is only known at
        // run time. The SFGiantBaker plugin adds it to an app whose source needs
        // it. For text the scanner cannot see, list an example such as
        // SFGiant.include(.text(initials).circle) with a String variable, or link
        // this product in an app that doesn't build for arm64e.
        .library(name: "SFGiantRoundedFont", targets: ["SFGiantRoundedFont"]),
        // Required on each target using SF Giant. Generates the target's
        // Swift names and packages their artwork and metadata.
        .plugin(name: "SFGiantBaker", targets: ["SFGiantBaker"])
    ],
    targets: [
        .binaryTarget(name: "SFGiant", url: "https://sf-giant-releases.edwardsanchez.workers.dev/sf-giant/1.3.0/339941549be3/SFGiant.zip", checksum: "0f45cb97e0d1df54d91d9fb400edfc859affabeb31bce4ef0d7e7206c63f87fd"),
        .binaryTarget(name: "SFGiantRoundedFont", url: "https://sf-giant-releases.edwardsanchez.workers.dev/sf-giant/1.3.0/339941549be3/SFGiantRoundedFont.zip", checksum: "8de54312f3c5c54038169df1b01c837daa1ec02645e2b613d0764a8becf8a132"),
        .binaryTarget(name: "SFGiant-arm64e", url: "https://sf-giant-releases.edwardsanchez.workers.dev/sf-giant/1.3.0/339941549be3/SFGiant-arm64e.zip", checksum: "dace7c159e6c33109d7f03510c8cb6b5d9474217fdbd9597f5f48b1d90dc1465"),
        .binaryTarget(name: "SFGiantBakerTools", url: "https://sf-giant-releases.edwardsanchez.workers.dev/sf-giant/1.3.0/339941549be3/SFGiantBaker.zip", checksum: "db03ef348c3bf0958f887376a49ebfb28610a6d57ed54fb30a3f4f7b32a463ed"),
        .plugin(name: "SFGiantBaker", capability: .buildTool(), dependencies: ["SFGiantBakerTools"])
    ]
)
