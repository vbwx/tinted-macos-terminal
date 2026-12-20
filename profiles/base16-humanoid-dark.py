#!/usr/bin/python3
# Humanoid dark for macOS Terminal
# License: MIT
# Scheme author: Thomas (tasmo) Friese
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
    "ANSIBlackColor": "0.20000000 0.23137255 0.23921569",
    "ANSIRedColor": "0.94509804 0.07058824 0.20784314",
    "ANSIGreenColor": "0.00784314 0.84705882 0.28627451",
    "ANSIYellowColor": "1.00000000 0.71372549 0.15294118",
    "ANSIBlueColor": "0.00000000 0.65098039 0.98431373",
    "ANSIMagentaColor": "0.94509804 0.36862745 0.89019608",
    "ANSICyanColor": "0.05098039 0.85098039 0.83921569",
    "ANSIWhiteColor": "0.98823529 0.98823529 0.96470588",
    "ANSIBrightBlackColor": "0.37647059 0.38039216 0.36470588",
    "ANSIBrightRedColor": "0.94509804 0.07058824 0.20784314",
    "ANSIBrightGreenColor": "0.00784314 0.84705882 0.28627451",
    "ANSIBrightYellowColor": "1.00000000 0.71372549 0.15294118",
    "ANSIBrightBlueColor": "0.00000000 0.65098039 0.98431373",
    "ANSIBrightMagentaColor": "0.94509804 0.36862745 0.89019608",
    "ANSIBrightCyanColor": "0.05098039 0.85098039 0.83921569",
    "ANSIBrightWhiteColor": "0.98823529 0.98823529 0.98823529",
    "BackgroundColor": "0.13725490 0.14901961 0.16078431",
    "TextColor": "0.97254902 0.97254902 0.94901961",
    "TextBoldColor": "0.97254902 0.97254902 0.94901961",
    "CursorColor": "0.97254902 0.97254902 0.94901961",
    "SelectionColor": "0.28235294 0.30588235 0.32941176"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Humanoid dark"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Humanoid dark.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
