#!/usr/bin/python3
# Mellow Purple for macOS Terminal
# License: MIT
# Scheme author: gidsi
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
    "ANSIBlackColor": "0.10196078 0.03529412 0.17647059",
    "ANSIRedColor": "0.00000000 0.85098039 0.91372549",
    "ANSIGreenColor": "0.01960784 0.79607843 0.05098039",
    "ANSIYellowColor": "0.58431373 0.35294118 0.90588235",
    "ANSIBlueColor": "0.33333333 0.00000000 0.40784314",
    "ANSIMagentaColor": "0.53725490 0.56862745 0.73333333",
    "ANSICyanColor": "0.72549020 0.00000000 0.69411765",
    "ANSIWhiteColor": "1.00000000 0.93333333 1.00000000",
    "ANSIBrightBlackColor": "0.19607843 0.05882353 0.33333333",
    "ANSIBrightRedColor": "0.00000000 0.85098039 0.91372549",
    "ANSIBrightGreenColor": "0.01960784 0.79607843 0.05098039",
    "ANSIBrightYellowColor": "0.58431373 0.35294118 0.90588235",
    "ANSIBrightBlueColor": "0.33333333 0.00000000 0.40784314",
    "ANSIBrightMagentaColor": "0.53725490 0.56862745 0.73333333",
    "ANSIBrightCyanColor": "0.72549020 0.00000000 0.69411765",
    "ANSIBrightWhiteColor": "0.97254902 0.75294118 1.00000000",
    "BackgroundColor": "0.11764706 0.01960784 0.15686275",
    "TextColor": "1.00000000 0.93333333 1.00000000",
    "TextBoldColor": "1.00000000 0.93333333 1.00000000",
    "CursorColor": "1.00000000 0.93333333 1.00000000",
    "SelectionColor": "0.20000000 0.07450980 0.32941176"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Mellow Purple"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Mellow Purple.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
