#!/usr/bin/python3
# Everforest Light (Medium) for macOS Terminal
# License: MIT
# Scheme author: Márcio Sobel (https://github.com/marciosobel)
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
    "ANSIBlackColor": "0.95686275 0.94117647 0.85098039",
    "ANSIRedColor": "0.97254902 0.33333333 0.32156863",
    "ANSIGreenColor": "0.55294118 0.63137255 0.00392157",
    "ANSIYellowColor": "0.87450980 0.62745098 0.00000000",
    "ANSIBlueColor": "0.22745098 0.58039216 0.77254902",
    "ANSIMagentaColor": "0.87450980 0.41176471 0.72941176",
    "ANSICyanColor": "0.20784314 0.65490196 0.48627451",
    "ANSIWhiteColor": "0.27843137 0.32156863 0.34509804",
    "ANSIBrightBlackColor": "0.57647059 0.62352941 0.56862745",
    "ANSIBrightRedColor": "0.97254902 0.33333333 0.32156863",
    "ANSIBrightGreenColor": "0.55294118 0.63137255 0.00392157",
    "ANSIBrightYellowColor": "0.87450980 0.62745098 0.00000000",
    "ANSIBrightBlueColor": "0.22745098 0.58039216 0.77254902",
    "ANSIBrightMagentaColor": "0.87450980 0.41176471 0.72941176",
    "ANSIBrightCyanColor": "0.20784314 0.65490196 0.48627451",
    "ANSIBrightWhiteColor": "0.17647059 0.20784314 0.23137255",
    "BackgroundColor": "0.99215686 0.96470588 0.89019608",
    "TextColor": "0.36078431 0.41568627 0.44705882",
    "TextBoldColor": "0.36078431 0.41568627 0.44705882",
    "CursorColor": "0.36078431 0.41568627 0.44705882",
    "SelectionColor": "0.90196078 0.88627451 0.80000000"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Everforest Light (Medium)"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Everforest Light (Medium).terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
