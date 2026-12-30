# SF Giant

Browse SwiftUI icons in the [free Mac app](https://sfgiant.app/SFGiant.zip).

1. In Xcode 26.4 or newer, choose **File → Add Package Dependencies**.
2. Enter `https://github.com/edwardsanchez/sf-giant.git` and select **Exact Version** `1.0.1`.
3. Link **SFGiant**. Keep your target’s asset catalog.
4. Add **SFGiantBaker** under **Build Phases → Run Build Tool Plug-ins**. Review and trust the required plug-in when prompted.

On trusted CI builds, pass `-skipPackagePluginValidation` to `xcodebuild`.

```swift
import SwiftUI
import SFGiant

SFGiant(.bee.fill)
```

[Read the docs](https://sfgiant.app/docs/) for [SwiftPM setup](https://sfgiant.app/docs/#build-plugin), [runtime names](https://sfgiant.app/docs/#runtime-symbols), [backports](https://sfgiant.app/docs/#backports), [animation](https://sfgiant.app/docs/#animation), [local artwork](https://sfgiant.app/docs/#extend-locally) and [SF Builder](https://sfgiant.app/docs/#sf-builder).

## App size

Xcode downloads the full catalog to your Mac. SFGiantBaker bundles only the custom symbols you use and their supporting artwork. SF Giant added **about 1.8 MB** to [our sample iPhone app](https://sfgiant.app/docs/#app-size).

Free for any app. See the [license](LICENSE.md).

## Support SF Giant

<a href="https://sfgiant.app/tip/"><img align="right" width="100" src="https://sfgiant.app/support.svg" alt="Send a tip to SF Giant"></a>

Pay what works for you. Tips help me keep drawing symbols.

**[Send a tip →](https://sfgiant.app/tip/)**
