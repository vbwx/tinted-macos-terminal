#!/usr/bin/python3
# Hurtado for macOS Terminal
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
    "ANSIBlackColor": "0.34117647 0.34117647 0.34117647",
    "ANSIRedColor": "1.00000000 0.10588235 0.00000000",
    "ANSIGreenColor": "0.64705882 0.87450980 0.33333333",
    "ANSIYellowColor": "0.53725490 0.74117647 1.00000000",
    "ANSIBlueColor": "0.28235294 0.38823529 0.52941176",
    "ANSIMagentaColor": "0.98823529 0.36862745 0.94117647",
    "ANSICyanColor": "0.52156863 0.91372549 0.99607843",
    "ANSIWhiteColor": "0.79607843 0.79607843 0.79607843",
    "ANSIBrightBlackColor": "0.30588235 0.30588235 0.30588235",
    "ANSIBrightRedColor": "0.83137255 0.10980392 0.00000000",
    "ANSIBrightGreenColor": "0.64705882 0.87450980 0.33333333",
    "ANSIBrightYellowColor": "0.98431373 0.90588235 0.28627451",
    "ANSIBrightBlueColor": "0.53725490 0.74117647 1.00000000",
    "ANSIBrightMagentaColor": "0.74901961 0.00000000 0.75294118",
    "ANSIBrightCyanColor": "0.52156863 0.91372549 0.99607843",
    "ANSIBrightWhiteColor": "0.85882353 0.85882353 0.85882353",
    "BackgroundColor": "0.00000000 0.00000000 0.00000000",
    "TextColor": "0.63137255 0.63137255 0.63137255",
    "TextBoldColor": "0.63137255 0.63137255 0.63137255",
    "CursorColor": "0.63137255 0.63137255 0.63137255",
    "SelectionColor": "0.14509804 0.14509804 0.14509804"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Hurtado"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Hurtado.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
