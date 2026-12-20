#!/usr/bin/python3
# Tokyo Night Moon for macOS Terminal
# License: MIT
# Scheme author: Michaël Ball, based on Tokyo Night by enkia (https://github.com/enkia/tokyo-night-vscode-theme)
# Scheme system: base24
# Template author: vbwx (https://github.com/vbwx)

import plistlib, sys, os

def color_plist(color):
    plist = {
        "$archiver": "NSKeyedArchiver",
        "$objects": [
            "$null",
            {
                "$class": plistlib.UID(2),
                "NSColorSpace": 2,
                "NSRGB": color.encode("ascii") + b"\0"
            },
            {
                "$classes": ["NSColor", "NSObject"],
                "$classname": "NSColor"
            }
        ],
        "$top": {
            "root": plistlib.UID(1),
        },
        "$version": 100000
    }
    return plistlib.dumps(plist, fmt=plistlib.FMT_BINARY)

path = os.path.dirname(os.path.abspath(__file__))
template_path = os.path.normpath(path + "/../templates")
profile_path = os.path.normpath(path + ("/../custom_profiles" if len(sys.argv) > 1 else "") + "/base24")
os.makedirs(profile_path, exist_ok=True)

colors = {
    "ANSIBlackColor": "0.11764706 0.12549020 0.18823529",
    "ANSIRedColor": "0.75294118 0.60000000 1.00000000",
    "ANSIGreenColor": "0.76470588 0.90980392 0.55294118",
    "ANSIYellowColor": "1.00000000 0.78039216 0.46666667",
    "ANSIBlueColor": "0.50980392 0.66666667 1.00000000",
    "ANSIMagentaColor": "0.98823529 0.65490196 0.91764706",
    "ANSICyanColor": "0.52549020 0.88235294 0.98823529",
    "ANSIWhiteColor": "0.70588235 0.76078431 0.94117647",
    "ANSIBrightBlackColor": "0.26666667 0.29019608 0.45098039",
    "ANSIBrightRedColor": "1.00000000 0.45882353 0.49803922",
    "ANSIBrightGreenColor": "0.76470588 0.90980392 0.55294118",
    "ANSIBrightYellowColor": "1.00000000 0.84313725 0.57647059",
    "ANSIBrightBlueColor": "0.50980392 0.66666667 1.00000000",
    "ANSIBrightMagentaColor": "0.98823529 0.65490196 0.91764706",
    "ANSIBrightCyanColor": "0.52549020 0.88235294 0.98823529",
    "ANSIBrightWhiteColor": "0.78431373 0.82745098 0.96078431",
    "BackgroundColor": "0.13333333 0.14117647 0.21176471",
    "TextColor": "0.78431373 0.82745098 0.96078431",
    "TextBoldColor": "0.78431373 0.82745098 0.96078431",
    "CursorColor": "0.78431373 0.82745098 0.96078431",
    "SelectionColor": "0.18431373 0.20000000 0.30196078"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Tokyo Night Moon"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Tokyo Night Moon.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
