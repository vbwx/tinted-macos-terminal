#!/usr/bin/python3
# Spiderman for macOS Terminal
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
    "ANSIBlackColor": "0.10588235 0.11372549 0.11764706",
    "ANSIRedColor": "0.90196078 0.02745098 0.07058824",
    "ANSIGreenColor": "0.88627451 0.15686275 0.15686275",
    "ANSIYellowColor": "0.11372549 0.30980392 1.00000000",
    "ANSIBlueColor": "0.16862745 0.24705882 1.00000000",
    "ANSIMagentaColor": "0.14117647 0.20784314 0.85882353",
    "ANSICyanColor": "0.19607843 0.33333333 1.00000000",
    "ANSIWhiteColor": "1.00000000 0.99607843 0.96470588",
    "ANSIBrightBlackColor": "0.48235294 0.49019608 0.48627451",
    "ANSIBrightRedColor": "1.00000000 0.01176471 0.14509804",
    "ANSIBrightGreenColor": "1.00000000 0.19607843 0.21960784",
    "ANSIBrightYellowColor": "0.99607843 0.22352941 0.20784314",
    "ANSIBrightBlueColor": "0.11372549 0.30980392 1.00000000",
    "ANSIBrightMagentaColor": "0.45098039 0.48235294 1.00000000",
    "ANSIBrightCyanColor": "0.37647059 0.51372549 1.00000000",
    "ANSIBrightWhiteColor": "0.99607843 1.00000000 0.97647059",
    "BackgroundColor": "0.10588235 0.11372549 0.11764706",
    "TextColor": "0.82745098 0.82745098 0.80392157",
    "TextBoldColor": "0.82745098 0.82745098 0.80392157",
    "CursorColor": "0.82745098 0.82745098 0.80392157",
    "SelectionColor": "0.31372549 0.32549020 0.32941176"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Spiderman"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Spiderman.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
