import Foundation
import PackagePlugin

/// Package each target's custom symbols, backports and compiled compositions.
@main
struct SFGiantBaker: BuildToolPlugin {
    func createBuildCommands(context: PluginContext, target: Target) async throws -> [Command] {
        guard let module = target as? SourceModuleTarget else { return [] }
        return try command(work: context.pluginWorkDirectoryURL, sources: module.sourceFiles(withSuffix: "swift").map(\.url),
                           baker: context.tool(named: "SFGiantBakerTool").url, reader: context.tool(named: "SFGiantSymbolReader").url)
    }

    func command(work: URL, sources: [URL], baker: URL, reader: URL, xcode: Bool = false) throws -> [Command] {
        let catalog = work.appending(path: "SFGiantBaked.xcassets")
        let members = work.appending(path: "SFGiantBackports.swift")
        let list = work.appending(path: "SFGiantSources.json")
        let data = try JSONEncoder().encode(sources.map(\.path))
        if (try? Data(contentsOf: list)) != data {
            try FileManager.default.createDirectory(at: work, withIntermediateDirectories: true)
            try data.write(to: list, options: .atomic)
        }
        // The binary tool carries its own table. During source development
        // an edit to the catalog alone must also rerun the build command.
        let root = URL(fileURLWithPath: #filePath).deletingLastPathComponent()
            .deletingLastPathComponent().deletingLastPathComponent()
        let tables = ["SFGiant/Variants.json", "SFGiant/BadgePlacements.json",
                      "SFGiantBakerTool/Backports.json", "SFGiant/Symbols.xcassets"].compactMap { path in
            let source = root.appending(path: "Sources/" + path)
            let binary = baker.deletingLastPathComponent().appending(path: source.lastPathComponent)
            return [binary, source].first { FileManager.default.fileExists(atPath: $0.path) }
        }
        var commands: [Command] = []
        let inputs = try sourceInputs(sources, work: work, xcodeTool: xcode ? baker : nil, commands: &commands)
        return commands + [.buildCommand(
            displayName: "Package SF Giant symbols and compositions",
            executable: baker,
            arguments: [catalog.path, reader.path, "--source-list", list.path],
            inputFiles: inputs + [list] + tables,
            outputFiles: [catalog, members])]
    }

    // SwiftPM puts every input in sandbox-exec's profile, Xcode in the
    // environment. Bound both while tracking every file. Empty catalogs
    // stay in the resource target and add no assets to the app.
    private func sourceInputs(_ sources: [URL], work: URL, xcodeTool: URL?, commands: inout [Command]) throws -> [URL] {
        let longest = sources.lazy.map { $0.path.utf8.count }.max() ?? 0
        let batch = max(1, 384 * 1024 / (longest + 32))
        guard sources.count > batch else { return sources }
        return try stride(from: 0, to: sources.count, by: batch).map { start in
            let stamp = work.appending(path: "SFGiantBakerInputs\(start).xcassets")
            try FileManager.default.createDirectory(at: stamp, withIntermediateDirectories: true)
            commands.append(.buildCommand(
                displayName: "Track SF Giant sources \(start / batch + 1)",
                executable: xcodeTool ?? URL(filePath: "/usr/bin/touch"),
                arguments: xcodeTool == nil ? [stamp.path] : ["--track-sources", stamp.path],
                inputFiles: Array(sources[start...].prefix(batch)), outputFiles: [stamp]))
            return stamp
        }
    }
}

#if canImport(XcodeProjectPlugin)
import XcodeProjectPlugin

extension SFGiantBaker: XcodeBuildToolPlugin {
    func createBuildCommands(context: XcodePluginContext, target: XcodeTarget) throws -> [Command] {
        // A bare Xcode library or command-line executable has no bundle
        // to carry actool's output. SwiftPM builds its own resource bundle.
        switch target.product?.kind {
        case .library, .executable, .other("com.apple.product-type.framework.static"):
            Diagnostics.error("SFGiantBaker requires a resource bundle. Move the symbol declarations from \(target.displayName) to an app, dynamic framework or Swift package target with the plug-in enabled.")
            return []
        default: break
        }
        // Xcode only schedules actool when the target already has an
        // asset catalog. Otherwise it compiles the generated Swift file
        // while silently ignoring every generated symbol set.
        guard target.inputFiles.contains(where: { $0.url.pathExtension == "xcassets" }) else {
            Diagnostics.error("SFGiantBaker requires an asset catalog in \(target.displayName). Add an empty Assets.xcassets to this target and rebuild.")
            return []
        }
        let sources = target.inputFiles.map(\.url).filter { $0.pathExtension == "swift" }
        return try command(work: context.pluginWorkDirectoryURL, sources: sources,
                           baker: context.tool(named: "SFGiantBakerTool").url, reader: context.tool(named: "SFGiantSymbolReader").url, xcode: true)
    }
}
#endif
