#!/usr/bin/python3
# Material Palenight for macOS Terminal
# License: MIT
# Scheme author: Nate Peterson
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
    "ANSIBlackColor": "0.26666667 0.25882353 0.40392157",
    "ANSIRedColor": "0.94117647 0.44313725 0.47058824",
    "ANSIGreenColor": "0.76470588 0.90980392 0.55294118",
    "ANSIYellowColor": "1.00000000 0.79607843 0.41960784",
    "ANSIBlueColor": "0.50980392 0.66666667 1.00000000",
    "ANSIMagentaColor": "0.78039216 0.57254902 0.91764706",
    "ANSICyanColor": "0.53725490 0.86666667 1.00000000",
    "ANSIWhiteColor": "0.58431373 0.61568627 0.79607843",
    "ANSIBrightBlackColor": "0.40392157 0.43137255 0.58431373",
    "ANSIBrightRedColor": "0.94117647 0.44313725 0.47058824",
    "ANSIBrightGreenColor": "0.76470588 0.90980392 0.55294118",
    "ANSIBrightYellowColor": "1.00000000 0.79607843 0.41960784",
    "ANSIBrightBlueColor": "0.50980392 0.66666667 1.00000000",
    "ANSIBrightMagentaColor": "0.78039216 0.57254902 0.91764706",
    "ANSIBrightCyanColor": "0.53725490 0.86666667 1.00000000",
    "ANSIBrightWhiteColor": "1.00000000 1.00000000 1.00000000",
    "BackgroundColor": "0.16078431 0.17647059 0.24313725",
    "TextColor": "0.58431373 0.61568627 0.79607843",
    "TextBoldColor": "0.58431373 0.61568627 0.79607843",
    "CursorColor": "0.58431373 0.61568627 0.79607843",
    "SelectionColor": "0.19607843 0.21568627 0.30196078"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Material Palenight"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Material Palenight.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
