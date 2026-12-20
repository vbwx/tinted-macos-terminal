#!/usr/bin/python3
# Porple for macOS Terminal
# License: MIT
# Scheme author: Niek den Breeje (https://github.com/AuditeMarlow)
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
    "ANSIBlackColor": "0.20000000 0.20000000 0.26666667",
    "ANSIRedColor": "0.97254902 0.27058824 0.27843137",
    "ANSIGreenColor": "0.58431373 0.78039216 0.43529412",
    "ANSIYellowColor": "0.93725490 0.63137255 0.41960784",
    "ANSIBlueColor": "0.51764706 0.52156863 0.80784314",
    "ANSIMagentaColor": "0.71764706 0.28627451 0.53725490",
    "ANSICyanColor": "0.39215686 0.52941176 0.56078431",
    "ANSIWhiteColor": "0.90980392 0.90980392 0.90980392",
    "ANSIBrightBlackColor": "0.39607843 0.33725490 0.54117647",
    "ANSIBrightRedColor": "0.97254902 0.27058824 0.27843137",
    "ANSIBrightGreenColor": "0.58431373 0.78039216 0.43529412",
    "ANSIBrightYellowColor": "0.93725490 0.63137255 0.41960784",
    "ANSIBrightBlueColor": "0.51764706 0.52156863 0.80784314",
    "ANSIBrightMagentaColor": "0.71764706 0.28627451 0.53725490",
    "ANSIBrightCyanColor": "0.39215686 0.52941176 0.56078431",
    "ANSIBrightWhiteColor": "0.97254902 0.97254902 0.97254902",
    "BackgroundColor": "0.16078431 0.17254902 0.21176471",
    "TextColor": "0.84705882 0.84705882 0.84705882",
    "TextBoldColor": "0.84705882 0.84705882 0.84705882",
    "CursorColor": "0.84705882 0.84705882 0.84705882",
    "SelectionColor": "0.27843137 0.25490196 0.37647059"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Porple"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Porple.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
