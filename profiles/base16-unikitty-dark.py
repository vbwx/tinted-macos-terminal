#!/usr/bin/python3
# Unikitty Dark for macOS Terminal
# License: MIT
# Scheme author: Josh W Lewis (@joshwlewis)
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
    "ANSIBlackColor": "0.29019608 0.27450980 0.30196078",
    "ANSIRedColor": "0.84705882 0.07450980 0.49803922",
    "ANSIGreenColor": "0.09019608 0.67843137 0.59607843",
    "ANSIYellowColor": "0.86274510 0.54117647 0.05490196",
    "ANSIBlueColor": "0.47450980 0.41568627 0.96078431",
    "ANSIMagentaColor": "0.73333333 0.37647059 0.91764706",
    "ANSICyanColor": "0.07843137 0.60784314 0.85490196",
    "ANSIWhiteColor": "0.84705882 0.84313725 0.85490196",
    "ANSIBrightBlackColor": "0.51372549 0.50196078 0.52156863",
    "ANSIBrightRedColor": "0.84705882 0.07450980 0.49803922",
    "ANSIBrightGreenColor": "0.09019608 0.67843137 0.59607843",
    "ANSIBrightYellowColor": "0.86274510 0.54117647 0.05490196",
    "ANSIBrightBlueColor": "0.47450980 0.41568627 0.96078431",
    "ANSIBrightMagentaColor": "0.73333333 0.37647059 0.91764706",
    "ANSIBrightCyanColor": "0.07843137 0.60784314 0.85490196",
    "ANSIBrightWhiteColor": "0.96078431 0.95686275 0.96862745",
    "BackgroundColor": "0.18039216 0.16470588 0.19215686",
    "TextColor": "0.73725490 0.72941176 0.74509804",
    "TextBoldColor": "0.73725490 0.72941176 0.74509804",
    "CursorColor": "0.73725490 0.72941176 0.74509804",
    "SelectionColor": "0.40000000 0.38823529 0.41176471"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Unikitty Dark"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Unikitty Dark.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
