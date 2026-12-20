#!/usr/bin/python3
# Black Metal (Dark Funeral) for macOS Terminal
# License: MIT
# Scheme author: metalelf0 (https://github.com/metalelf0)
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
    "ANSIBlackColor": "0.07058824 0.07058824 0.07058824",
    "ANSIRedColor": "0.37254902 0.52941176 0.52941176",
    "ANSIGreenColor": "0.81568627 0.87450980 0.93333333",
    "ANSIYellowColor": "0.37254902 0.50588235 0.64705882",
    "ANSIBlueColor": "0.53333333 0.53333333 0.53333333",
    "ANSIMagentaColor": "0.60000000 0.60000000 0.60000000",
    "ANSICyanColor": "0.66666667 0.66666667 0.66666667",
    "ANSIWhiteColor": "0.60000000 0.60000000 0.60000000",
    "ANSIBrightBlackColor": "0.20000000 0.20000000 0.20000000",
    "ANSIBrightRedColor": "0.37254902 0.52941176 0.52941176",
    "ANSIBrightGreenColor": "0.81568627 0.87450980 0.93333333",
    "ANSIBrightYellowColor": "0.37254902 0.50588235 0.64705882",
    "ANSIBrightBlueColor": "0.53333333 0.53333333 0.53333333",
    "ANSIBrightMagentaColor": "0.60000000 0.60000000 0.60000000",
    "ANSIBrightCyanColor": "0.66666667 0.66666667 0.66666667",
    "ANSIBrightWhiteColor": "0.75686275 0.75686275 0.75686275",
    "BackgroundColor": "0.00000000 0.00000000 0.00000000",
    "TextColor": "0.75686275 0.75686275 0.75686275",
    "TextBoldColor": "0.75686275 0.75686275 0.75686275",
    "CursorColor": "0.75686275 0.75686275 0.75686275",
    "SelectionColor": "0.13333333 0.13333333 0.13333333"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Black Metal (Dark Funeral)"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Black Metal (Dark Funeral).terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
