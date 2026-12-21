# Starried

[Download the plug-in for Mac](https://github.com/Mirror-Prismals/Starried/releases/latest)

Install VST3, CLAP or both. Each plug-in contains its own editor and audio engine.
You do not need to install the rack. Quit your DAW, copy the bundles to
`~/Library/Audio/Plug-Ins/VST3` or `~/Library/Audio/Plug-Ins/CLAP`, then reopen your DAW.

## Build from source

The implementation lives in [In The Box](https://github.com/Mirror-Prismals/In-The-Box/tree/b591400837b600339c0036b236d5883c83873900).
This release pins the same editor and audio code as the rack. Submit changes upstream.
The source includes license terms and third-party notices in that checkout.
GitHub's automatic ZIP omits submodules. Use the complete source link in the release or clone recursively.

On macOS with Python 3.11+, Xcode command line tools and a recent Rust toolchain, run

```sh
git clone --recursive https://github.com/Mirror-Prismals/Starried.git
cd Starried
rustup target add aarch64-apple-darwin x86_64-apple-darwin
python3 Build.py
```

Find the universal plug-in bundles under `dist/`.
