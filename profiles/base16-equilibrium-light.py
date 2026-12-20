#!/usr/bin/python3
# Equilibrium Light for macOS Terminal
# License: MIT
# Scheme author: Carlo Abelli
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
    "ANSIBlackColor": "0.90588235 0.88627451 0.85098039",
    "ANSIRedColor": "0.81568627 0.12549020 0.13725490",
    "ANSIGreenColor": "0.38823529 0.44705882 0.00000000",
    "ANSIYellowColor": "0.61568627 0.43529412 0.00000000",
    "ANSIBlueColor": "0.00000000 0.45098039 0.70980392",
    "ANSIMagentaColor": "0.30588235 0.40000000 0.71372549",
    "ANSICyanColor": "0.00000000 0.47843137 0.44705882",
    "ANSIWhiteColor": "0.17254902 0.19215686 0.21960784",
    "ANSIBrightBlackColor": "0.45098039 0.46666667 0.49803922",
    "ANSIBrightRedColor": "0.81568627 0.12549020 0.13725490",
    "ANSIBrightGreenColor": "0.38823529 0.44705882 0.00000000",
    "ANSIBrightYellowColor": "0.61568627 0.43529412 0.00000000",
    "ANSIBrightBlueColor": "0.00000000 0.45098039 0.70980392",
    "ANSIBrightMagentaColor": "0.30588235 0.40000000 0.71372549",
    "ANSIBrightCyanColor": "0.00000000 0.47843137 0.44705882",
    "ANSIBrightWhiteColor": "0.09411765 0.10980392 0.13333333",
    "BackgroundColor": "0.96078431 0.94117647 0.90588235",
    "TextColor": "0.26274510 0.27843137 0.30588235",
    "TextBoldColor": "0.26274510 0.27843137 0.30588235",
    "CursorColor": "0.26274510 0.27843137 0.30588235",
    "SelectionColor": "0.84705882 0.83137255 0.79607843"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Equilibrium Light"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Equilibrium Light.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
