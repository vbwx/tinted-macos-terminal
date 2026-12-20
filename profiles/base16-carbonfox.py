#!/usr/bin/python3
# carbonfox for macOS Terminal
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
    "ANSIBlackColor": "0.14509804 0.14509804 0.14509804",
    "ANSIRedColor": "0.93333333 0.32549020 0.58823529",
    "ANSIGreenColor": "0.14509804 0.74509804 0.41568627",
    "ANSIYellowColor": "0.03137255 0.74117647 0.72941176",
    "ANSIBlueColor": "0.47058824 0.66274510 1.00000000",
    "ANSIMagentaColor": "0.74509804 0.58431373 1.00000000",
    "ANSICyanColor": "0.20000000 0.69411765 1.00000000",
    "ANSIWhiteColor": "0.71372549 0.72156863 0.73333333",
    "ANSIBrightBlackColor": "0.28235294 0.28235294 0.28235294",
    "ANSIBrightRedColor": "0.93333333 0.32549020 0.58823529",
    "ANSIBrightGreenColor": "0.14509804 0.74509804 0.41568627",
    "ANSIBrightYellowColor": "0.03137255 0.74117647 0.72941176",
    "ANSIBrightBlueColor": "0.47058824 0.66274510 1.00000000",
    "ANSIBrightMagentaColor": "0.74509804 0.58431373 1.00000000",
    "ANSIBrightCyanColor": "0.20000000 0.69411765 1.00000000",
    "ANSIBrightWhiteColor": "0.89411765 0.89411765 0.89803922",
    "BackgroundColor": "0.08627451 0.08627451 0.08627451",
    "TextColor": "0.94901961 0.95686275 0.97254902",
    "TextBoldColor": "0.94901961 0.95686275 0.97254902",
    "CursorColor": "0.94901961 0.95686275 0.97254902",
    "SelectionColor": "0.20784314 0.20784314 0.20784314"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "carbonfox"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "carbonfox.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
