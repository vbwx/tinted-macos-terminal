#!/usr/bin/python3
# dawnfox for macOS Terminal
# License: MIT
# Scheme author: EdenEast (https://github.com/EdenEast)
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
    "ANSIBlackColor": "0.92156863 0.87843137 0.87450980",
    "ANSIRedColor": "0.70588235 0.38823529 0.47843137",
    "ANSIGreenColor": "0.38039216 0.52941176 0.45490196",
    "ANSIYellowColor": "0.91764706 0.61568627 0.20392157",
    "ANSIBlueColor": "0.15686275 0.41176471 0.51372549",
    "ANSIMagentaColor": "0.56470588 0.47843137 0.66274510",
    "ANSICyanColor": "0.33725490 0.58039216 0.62352941",
    "ANSIWhiteColor": "0.38431373 0.36078431 0.52941176",
    "ANSIBrightBlackColor": "0.37254902 0.33725490 0.58431373",
    "ANSIBrightRedColor": "0.70588235 0.38823529 0.47843137",
    "ANSIBrightGreenColor": "0.38039216 0.52941176 0.45490196",
    "ANSIBrightYellowColor": "0.91764706 0.61568627 0.20392157",
    "ANSIBrightBlueColor": "0.15686275 0.41176471 0.51372549",
    "ANSIBrightMagentaColor": "0.56470588 0.47843137 0.66274510",
    "ANSIBrightCyanColor": "0.33725490 0.58039216 0.62352941",
    "ANSIBrightWhiteColor": "0.90196078 0.92156863 0.95294118",
    "BackgroundColor": "0.98039216 0.95686275 0.92941176",
    "TextColor": "0.34117647 0.32156863 0.47450980",
    "TextBoldColor": "0.34117647 0.32156863 0.47450980",
    "CursorColor": "0.34117647 0.32156863 0.47450980",
    "SelectionColor": "0.92156863 0.87450980 0.89411765"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "dawnfox"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "dawnfox.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
