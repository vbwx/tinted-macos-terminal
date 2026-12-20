#!/usr/bin/python3
# Chinoiserie for macOS Terminal
# License: MIT
# Scheme author: Di Wang (https://cs.cmu.edu/~diw3)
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
    "ANSIBlackColor": "0.87843137 0.87843137 0.87843137",
    "ANSIRedColor": "0.75294118 0.28235294 0.31764706",
    "ANSIGreenColor": "0.25882353 0.52549020 0.45882353",
    "ANSIYellowColor": "0.83921569 0.62745098 0.11372549",
    "ANSIBlueColor": "0.50588235 0.36078431 0.58039216",
    "ANSIMagentaColor": "0.75294118 0.55686275 0.68627451",
    "ANSICyanColor": "0.16862745 0.45098039 0.68627451",
    "ANSIWhiteColor": "0.18431373 0.18431373 0.20784314",
    "ANSIBrightBlackColor": "0.50196078 0.46274510 0.43137255",
    "ANSIBrightRedColor": "0.75294118 0.28235294 0.31764706",
    "ANSIBrightGreenColor": "0.25882353 0.52549020 0.45882353",
    "ANSIBrightYellowColor": "0.83921569 0.62745098 0.11372549",
    "ANSIBrightBlueColor": "0.50588235 0.36078431 0.58039216",
    "ANSIBrightMagentaColor": "0.75294118 0.55686275 0.68627451",
    "ANSIBrightCyanColor": "0.16862745 0.45098039 0.68627451",
    "ANSIBrightWhiteColor": "0.07450980 0.06666667 0.14117647",
    "BackgroundColor": "1.00000000 1.00000000 1.00000000",
    "TextColor": "0.29019608 0.25098039 0.20784314",
    "TextBoldColor": "0.29019608 0.25098039 0.20784314",
    "CursorColor": "0.29019608 0.25098039 0.20784314",
    "SelectionColor": "0.83921569 0.83921569 0.83921569"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Chinoiserie"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Chinoiserie.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
