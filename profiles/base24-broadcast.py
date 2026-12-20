#!/usr/bin/python3
# Broadcast for macOS Terminal
# License: MIT
# Scheme author: FredHappyface (https://github.com/fredHappyface)
# Scheme system: base24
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
profile_path = os.path.normpath(path + ("/../custom_profiles" if len(sys.argv) > 1 else "") + "/base24")
os.makedirs(profile_path, exist_ok=True)

colors = {
    "ANSIBlackColor": "0.00000000 0.00000000 0.00000000",
    "ANSIRedColor": "0.85490196 0.28627451 0.22352941",
    "ANSIGreenColor": "0.31764706 0.62352941 0.31372549",
    "ANSIYellowColor": "0.62352941 0.80784314 0.94117647",
    "ANSIBlueColor": "0.42745098 0.61176471 0.74509804",
    "ANSIMagentaColor": "0.81568627 0.81568627 1.00000000",
    "ANSICyanColor": "0.43137255 0.61176471 0.74509804",
    "ANSIWhiteColor": "1.00000000 1.00000000 1.00000000",
    "ANSIBrightBlackColor": "0.39607843 0.39607843 0.39607843",
    "ANSIBrightRedColor": "1.00000000 0.48235294 0.41960784",
    "ANSIBrightGreenColor": "0.51372549 0.81960784 0.50980392",
    "ANSIBrightYellowColor": "1.00000000 1.00000000 0.48627451",
    "ANSIBrightBlueColor": "0.62352941 0.80784314 0.94117647",
    "ANSIBrightMagentaColor": "1.00000000 1.00000000 1.00000000",
    "ANSIBrightCyanColor": "0.62745098 0.80784314 0.94117647",
    "ANSIBrightWhiteColor": "1.00000000 1.00000000 1.00000000",
    "BackgroundColor": "0.16862745 0.16862745 0.16862745",
    "TextColor": "0.79607843 0.79607843 0.79607843",
    "TextBoldColor": "0.79607843 0.79607843 0.79607843",
    "CursorColor": "0.79607843 0.79607843 0.79607843",
    "SelectionColor": "0.19607843 0.19607843 0.19607843"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Broadcast"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Broadcast.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
