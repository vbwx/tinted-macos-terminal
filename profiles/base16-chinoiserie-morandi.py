#!/usr/bin/python3
# Chinoiserie Morandi for macOS Terminal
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
    "ANSIBlackColor": "0.15686275 0.15686275 0.15686275",
    "ANSIRedColor": "0.75294118 0.37647059 0.38039216",
    "ANSIGreenColor": "0.54901961 0.62745098 0.48235294",
    "ANSIYellowColor": "0.89803922 0.73725490 0.51764706",
    "ANSIBlueColor": "0.51372549 0.61960784 0.78823529",
    "ANSIMagentaColor": "0.59607843 0.63137255 0.84705882",
    "ANSICyanColor": "0.36862745 0.54901961 0.60784314",
    "ANSIWhiteColor": "0.93333333 0.90588235 0.94901961",
    "ANSIBrightBlackColor": "0.56862745 0.50196078 0.44705882",
    "ANSIBrightRedColor": "0.75294118 0.37647059 0.38039216",
    "ANSIBrightGreenColor": "0.54901961 0.62745098 0.48235294",
    "ANSIBrightYellowColor": "0.89803922 0.73725490 0.51764706",
    "ANSIBrightBlueColor": "0.51372549 0.61960784 0.78823529",
    "ANSIBrightMagentaColor": "0.59607843 0.63137255 0.84705882",
    "ANSIBrightCyanColor": "0.36862745 0.54901961 0.60784314",
    "ANSIBrightWhiteColor": "1.00000000 0.99607843 0.97647059",
    "BackgroundColor": "0.11372549 0.11372549 0.11372549",
    "TextColor": "0.76862745 0.79607843 0.81176471",
    "TextBoldColor": "0.76862745 0.79607843 0.81176471",
    "CursorColor": "0.76862745 0.79607843 0.81176471",
    "SelectionColor": "0.21568627 0.21568627 0.21568627"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Chinoiserie Morandi"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Chinoiserie Morandi.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
