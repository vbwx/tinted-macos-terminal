#!/usr/bin/python3
# Edge Light for macOS Terminal
# License: MIT
# Scheme author: cjayross (https://github.com/cjayross), Tinted Theming (https://github.com/tinted-theming)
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
    "ANSIBlackColor": "0.89019608 0.89803922 0.90980392",
    "ANSIRedColor": "0.85882353 0.43921569 0.43921569",
    "ANSIGreenColor": "0.48627451 0.62352941 0.29411765",
    "ANSIYellowColor": "0.92156863 0.80000000 0.10196078",
    "ANSIBlueColor": "0.39607843 0.52941176 0.74901961",
    "ANSIMagentaColor": "0.72156863 0.43921569 0.80784314",
    "ANSICyanColor": "0.31372549 0.61176471 0.57647059",
    "ANSIWhiteColor": "0.22745098 0.22745098 0.27450980",
    "ANSIBrightBlackColor": "0.56862745 0.59215686 0.63137255",
    "ANSIBrightRedColor": "0.85882353 0.43921569 0.43921569",
    "ANSIBrightGreenColor": "0.48627451 0.62352941 0.29411765",
    "ANSIBrightYellowColor": "0.92156863 0.80000000 0.10196078",
    "ANSIBrightBlueColor": "0.39607843 0.52941176 0.74901961",
    "ANSIBrightMagentaColor": "0.72156863 0.43921569 0.80784314",
    "ANSIBrightCyanColor": "0.31372549 0.61176471 0.57647059",
    "ANSIBrightWhiteColor": "0.18039216 0.18039216 0.21960784",
    "BackgroundColor": "0.98039216 0.98039216 0.98039216",
    "TextColor": "0.27843137 0.27843137 0.32156863",
    "TextBoldColor": "0.27843137 0.27843137 0.32156863",
    "CursorColor": "0.27843137 0.27843137 0.32156863",
    "SelectionColor": "0.67450980 0.69411765 0.72549020"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Edge Light"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Edge Light.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
