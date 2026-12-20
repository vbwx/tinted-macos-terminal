#!/usr/bin/python3
# Windows 10 for macOS Terminal
# License: MIT
# Scheme author: Fergus Collins (https://github.com/ferguscollins)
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
    "ANSIBlackColor": "0.18431373 0.18431373 0.18431373",
    "ANSIRedColor": "0.90588235 0.28235294 0.33725490",
    "ANSIGreenColor": "0.08627451 0.77647059 0.04705882",
    "ANSIYellowColor": "0.97647059 0.94509804 0.64705882",
    "ANSIBlueColor": "0.23137255 0.47058824 1.00000000",
    "ANSIMagentaColor": "0.70588235 0.00000000 0.61960784",
    "ANSICyanColor": "0.38039216 0.83921569 0.83921569",
    "ANSIWhiteColor": "0.87450980 0.87450980 0.87450980",
    "ANSIBrightBlackColor": "0.46274510 0.46274510 0.46274510",
    "ANSIBrightRedColor": "0.90588235 0.28235294 0.33725490",
    "ANSIBrightGreenColor": "0.08627451 0.77647059 0.04705882",
    "ANSIBrightYellowColor": "0.97647059 0.94509804 0.64705882",
    "ANSIBrightBlueColor": "0.23137255 0.47058824 1.00000000",
    "ANSIBrightMagentaColor": "0.70588235 0.00000000 0.61960784",
    "ANSIBrightCyanColor": "0.38039216 0.83921569 0.83921569",
    "ANSIBrightWhiteColor": "0.94901961 0.94901961 0.94901961",
    "BackgroundColor": "0.04705882 0.04705882 0.04705882",
    "TextColor": "0.80000000 0.80000000 0.80000000",
    "TextBoldColor": "0.80000000 0.80000000 0.80000000",
    "CursorColor": "0.80000000 0.80000000 0.80000000",
    "SelectionColor": "0.32549020 0.32549020 0.32549020"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Windows 10"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Windows 10.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
