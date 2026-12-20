#!/usr/bin/python3
# Jabuti for macOS Terminal
# License: MIT
# Scheme author: https://github.com/notusknot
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
    "ANSIBlackColor": "0.20392157 0.20784314 0.27058824",
    "ANSIRedColor": "0.92549020 0.41568627 0.53333333",
    "ANSIGreenColor": "0.24705882 0.85490196 0.64313725",
    "ANSIYellowColor": "0.88235294 0.77647059 0.59215686",
    "ANSIBlueColor": "0.24705882 0.77647059 0.87058824",
    "ANSIMagentaColor": "0.74509804 0.58431373 1.00000000",
    "ANSICyanColor": "1.00000000 0.49411765 0.71372549",
    "ANSIWhiteColor": "0.85098039 0.87843137 0.93333333",
    "ANSIBrightBlackColor": "0.27058824 0.27843137 0.36470588",
    "ANSIBrightRedColor": "0.92549020 0.41568627 0.53333333",
    "ANSIBrightGreenColor": "0.24705882 0.85490196 0.64313725",
    "ANSIBrightYellowColor": "0.88235294 0.77647059 0.59215686",
    "ANSIBrightBlueColor": "0.24705882 0.77647059 0.87058824",
    "ANSIBrightMagentaColor": "0.74509804 0.58431373 1.00000000",
    "ANSIBrightCyanColor": "1.00000000 0.49411765 0.71372549",
    "ANSIBrightWhiteColor": "1.00000000 1.00000000 1.00000000",
    "BackgroundColor": "0.16078431 0.16470588 0.21568627",
    "TextColor": "0.75294118 0.79607843 0.89019608",
    "TextBoldColor": "0.75294118 0.79607843 0.89019608",
    "CursorColor": "0.75294118 0.79607843 0.89019608",
    "SelectionColor": "0.23529412 0.24313725 0.31764706"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Jabuti"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Jabuti.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
