#!/usr/bin/python3
# Madrid for macOS Terminal
# License: MIT
# Scheme author: xscriptor (https://github.com/xscriptor)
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
    "ANSIBlackColor": "0.91764706 0.91764706 0.91764706",
    "ANSIRedColor": "0.60000000 0.00000000 0.14901961",
    "ANSIGreenColor": "0.00000000 0.47843137 0.15686275",
    "ANSIYellowColor": "0.54117647 0.39215686 0.03137255",
    "ANSIBlueColor": "0.00000000 0.47843137 0.61960784",
    "ANSIMagentaColor": "0.30196078 0.14901961 0.60000000",
    "ANSICyanColor": "0.00000000 0.47843137 0.61960784",
    "ANSIWhiteColor": "0.07058824 0.07058824 0.07058824",
    "ANSIBrightBlackColor": "0.30196078 0.30196078 0.30196078",
    "ANSIBrightRedColor": "0.60000000 0.00000000 0.14901961",
    "ANSIBrightGreenColor": "0.00000000 0.47843137 0.15686275",
    "ANSIBrightYellowColor": "0.54117647 0.39215686 0.03137255",
    "ANSIBrightBlueColor": "0.00000000 0.47843137 0.61960784",
    "ANSIBrightMagentaColor": "0.30196078 0.14901961 0.60000000",
    "ANSIBrightCyanColor": "0.00000000 0.47843137 0.61960784",
    "ANSIBrightWhiteColor": "0.10196078 0.10196078 0.10196078",
    "BackgroundColor": "0.98039216 0.98039216 0.98039216",
    "TextColor": "0.10196078 0.10196078 0.10196078",
    "TextBoldColor": "0.10196078 0.10196078 0.10196078",
    "CursorColor": "0.10196078 0.10196078 0.10196078",
    "SelectionColor": "0.87450980 0.87450980 0.87450980"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Madrid"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Madrid.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
