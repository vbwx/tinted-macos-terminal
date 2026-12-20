#!/usr/bin/python3
# pinky for macOS Terminal
# License: MIT
# Scheme author: Benjamin (https://github.com/b3nj5m1n)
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
    "ANSIBlackColor": "0.10588235 0.09411765 0.10588235",
    "ANSIRedColor": "1.00000000 0.65098039 0.00000000",
    "ANSIGreenColor": "1.00000000 0.00000000 0.40000000",
    "ANSIYellowColor": "0.12549020 0.87450980 0.42352941",
    "ANSIBlueColor": "0.00000000 1.00000000 1.00000000",
    "ANSIMagentaColor": "0.00000000 0.49803922 1.00000000",
    "ANSICyanColor": "0.40000000 0.00000000 1.00000000",
    "ANSIWhiteColor": "1.00000000 1.00000000 1.00000000",
    "ANSIBrightBlackColor": "0.21960784 0.20000000 0.21960784",
    "ANSIBrightRedColor": "1.00000000 0.65098039 0.00000000",
    "ANSIBrightGreenColor": "1.00000000 0.00000000 0.40000000",
    "ANSIBrightYellowColor": "0.12549020 0.87450980 0.42352941",
    "ANSIBrightBlueColor": "0.00000000 1.00000000 1.00000000",
    "ANSIBrightMagentaColor": "0.00000000 0.49803922 1.00000000",
    "ANSIBrightCyanColor": "0.40000000 0.00000000 1.00000000",
    "ANSIBrightWhiteColor": "0.96862745 0.95294118 0.96862745",
    "BackgroundColor": "0.09019608 0.08235294 0.09019608",
    "TextColor": "0.96078431 0.96078431 0.96078431",
    "TextBoldColor": "0.96078431 0.96078431 0.96078431",
    "CursorColor": "0.96078431 0.96078431 0.96078431",
    "SelectionColor": "0.11372549 0.10588235 0.11372549"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "pinky"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "pinky.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
