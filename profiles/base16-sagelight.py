#!/usr/bin/python3
# Sagelight for macOS Terminal
# License: MIT
# Scheme author: Carter Veldhuizen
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
    "ANSIBlackColor": "0.90980392 0.90980392 0.90980392",
    "ANSIRedColor": "0.98039216 0.51764706 0.50196078",
    "ANSIGreenColor": "0.62745098 0.82352941 0.78431373",
    "ANSIYellowColor": "1.00000000 0.86274510 0.38039216",
    "ANSIBlueColor": "0.62745098 0.65490196 0.82352941",
    "ANSIMagentaColor": "0.78431373 0.62745098 0.82352941",
    "ANSICyanColor": "0.63529412 0.83921569 0.96078431",
    "ANSIWhiteColor": "0.15686275 0.15686275 0.15686275",
    "ANSIBrightBlackColor": "0.72156863 0.72156863 0.72156863",
    "ANSIBrightRedColor": "0.98039216 0.51764706 0.50196078",
    "ANSIBrightGreenColor": "0.62745098 0.82352941 0.78431373",
    "ANSIBrightYellowColor": "1.00000000 0.86274510 0.38039216",
    "ANSIBrightBlueColor": "0.62745098 0.65490196 0.82352941",
    "ANSIBrightMagentaColor": "0.78431373 0.62745098 0.82352941",
    "ANSIBrightCyanColor": "0.63529412 0.83921569 0.96078431",
    "ANSIBrightWhiteColor": "0.09411765 0.09411765 0.09411765",
    "BackgroundColor": "0.97254902 0.97254902 0.97254902",
    "TextColor": "0.21960784 0.21960784 0.21960784",
    "TextBoldColor": "0.21960784 0.21960784 0.21960784",
    "CursorColor": "0.21960784 0.21960784 0.21960784",
    "SelectionColor": "0.84705882 0.84705882 0.84705882"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Sagelight"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Sagelight.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
