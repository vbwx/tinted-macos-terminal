#!/usr/bin/python3
# Ascendancy for macOS Terminal
# License: MIT
# Scheme author: EmergentMind (https://github.com/emergentmind/ascendancy-scheme)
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
    "ANSIBlackColor": "0.12941176 0.18431373 0.23921569",
    "ANSIRedColor": "0.81568627 0.31372549 0.00000000",
    "ANSIGreenColor": "0.72156863 0.73333333 0.14901961",
    "ANSIYellowColor": "1.00000000 0.80000000 0.10588235",
    "ANSIBlueColor": "0.27058824 0.52156863 0.53333333",
    "ANSIMagentaColor": "0.98039216 0.74117647 0.18431373",
    "ANSICyanColor": "0.56078431 0.24705882 0.44313725",
    "ANSIWhiteColor": "0.92156863 0.85882353 0.69803922",
    "ANSIBrightBlackColor": "0.57254902 0.51372549 0.45490196",
    "ANSIBrightRedColor": "0.81568627 0.31372549 0.00000000",
    "ANSIBrightGreenColor": "0.72156863 0.73333333 0.14901961",
    "ANSIBrightYellowColor": "1.00000000 0.80000000 0.10588235",
    "ANSIBrightBlueColor": "0.27058824 0.52156863 0.53333333",
    "ANSIBrightMagentaColor": "0.98039216 0.74117647 0.18431373",
    "ANSIBrightCyanColor": "0.56078431 0.24705882 0.44313725",
    "ANSIBrightWhiteColor": "0.98431373 0.94509804 0.78039216",
    "BackgroundColor": "0.15686275 0.15686275 0.15686275",
    "TextColor": "0.83529412 0.78039216 0.63137255",
    "TextBoldColor": "0.83529412 0.78039216 0.63137255",
    "CursorColor": "0.83529412 0.78039216 0.63137255",
    "SelectionColor": "0.31372549 0.28627451 0.27058824"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Ascendancy"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Ascendancy.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
