#!/usr/bin/python3
# Da One Black for macOS Terminal
# License: MIT
# Scheme author: NNB (https://github.com/NNBnh)
# Scheme system: base16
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
profile_path = os.path.normpath(path + ("/../custom_profiles" if len(sys.argv) > 1 else "") + "/base16")
os.makedirs(profile_path, exist_ok=True)

colors = {
    "ANSIBlackColor": "0.15686275 0.15686275 0.15686275",
    "ANSIRedColor": "0.98039216 0.47058824 0.51372549",
    "ANSIGreenColor": "0.59607843 0.76470588 0.47450980",
    "ANSIYellowColor": "1.00000000 0.58039216 0.43921569",
    "ANSIBlueColor": "0.41960784 0.72156863 1.00000000",
    "ANSIMagentaColor": "0.90588235 0.60000000 1.00000000",
    "ANSICyanColor": "0.54117647 0.96078431 1.00000000",
    "ANSIWhiteColor": "1.00000000 1.00000000 1.00000000",
    "ANSIBrightBlackColor": "0.53333333 0.53333333 0.53333333",
    "ANSIBrightRedColor": "0.98039216 0.47058824 0.51372549",
    "ANSIBrightGreenColor": "0.59607843 0.76470588 0.47450980",
    "ANSIBrightYellowColor": "1.00000000 0.58039216 0.43921569",
    "ANSIBrightBlueColor": "0.41960784 0.72156863 1.00000000",
    "ANSIBrightMagentaColor": "0.90588235 0.60000000 1.00000000",
    "ANSIBrightCyanColor": "0.54117647 0.96078431 1.00000000",
    "ANSIBrightWhiteColor": "1.00000000 1.00000000 1.00000000",
    "BackgroundColor": "0.00000000 0.00000000 0.00000000",
    "TextColor": "1.00000000 1.00000000 1.00000000",
    "TextBoldColor": "1.00000000 1.00000000 1.00000000",
    "CursorColor": "1.00000000 1.00000000 1.00000000",
    "SelectionColor": "0.34509804 0.34509804 0.34509804"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Da One Black"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Da One Black.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
