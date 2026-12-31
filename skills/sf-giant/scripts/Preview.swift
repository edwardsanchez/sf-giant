import AppKit
import SFGiant
import SwiftUI

@main
struct Preview {
    @MainActor static func main() throws {
        let args = CommandLine.arguments
        let sheet = Sheet(labels: Array(args.dropFirst(3)), rtl: args[2] == "rtl")
        let renderer = ImageRenderer(content: sheet)
        renderer.scale = 2
        guard let image = renderer.cgImage,
              let data = NSBitmapImageRep(cgImage: image).representation(using: .png, properties: [:])
        else { throw CocoaError(.fileWriteUnknown) }
        try data.write(to: URL(fileURLWithPath: args[1]))
    }
}

private struct Sheet: View {
    let labels: [String]
    let rtl: Bool

    var body: some View {
        VStack(spacing: 0) {
            HStack(spacing: 12) {
                Text("44 pt").frame(width: 92)
                Text("17 pt").frame(width: 54)
                Text("Black 17").frame(width: 64)
                Text(rtl ? "Swift  ·  Right to left" : "Swift").frame(width: 508, alignment: .leading)
            }
            .font(.system(size: 12, weight: .semibold))
            .foregroundStyle(.secondary)
            .padding(.bottom, 12)
            ForEach(candidates.indices, id: \.self) { i in
                Divider()
                HStack(spacing: 12) {
                    Group {
                        SFGiant(candidates[i]).font(.system(size: 44)).frame(width: 92)
                        SFGiant(candidates[i]).font(.system(size: 17)).frame(width: 54)
                        SFGiant(candidates[i]).font(.system(size: 17, weight: .black)).frame(width: 64)
                    }
                    .environment(\.layoutDirection, rtl ? .rightToLeft : .leftToRight)
                    Text(verbatim: labels[i].replacingOccurrences(of: ".", with: "\u{200B}."))
                        .font(.system(size: 13, design: .monospaced))
                        .fixedSize(horizontal: false, vertical: true)
                        .frame(width: 508, alignment: .leading)
                }
                .frame(minHeight: 72)
                .padding(.vertical, 6)
            }
        }
        .fixedSize()
        .padding(20)
        .foregroundStyle(.black)
        .background(.white)
        .environment(\.colorScheme, .light)
        .environment(\.layoutDirection, .leftToRight)
    }
}
