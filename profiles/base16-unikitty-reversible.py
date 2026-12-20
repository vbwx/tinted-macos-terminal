#!/usr/bin/python3
# Unikitty Reversible for macOS Terminal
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
    "ANSIBlackColor": "0.29411765 0.28235294 0.30588235",
    "ANSIRedColor": "0.84705882 0.07450980 0.49803922",
    "ANSIGreenColor": "0.09019608 0.67843137 0.59607843",
    "ANSIYellowColor": "0.86274510 0.54117647 0.05490196",
    "ANSIBlueColor": "0.47058824 0.39215686 0.98039216",
    "ANSIMagentaColor": "0.70196078 0.23529412 0.90980392",
    "ANSICyanColor": "0.07843137 0.60784314 0.85490196",
    "ANSIWhiteColor": "0.88235294 0.87843137 0.88235294",
    "ANSIBrightBlackColor": "0.52941176 0.52156863 0.53725490",
    "ANSIBrightRedColor": "0.84705882 0.07450980 0.49803922",
    "ANSIBrightGreenColor": "0.09019608 0.67843137 0.59607843",
    "ANSIBrightYellowColor": "0.86274510 0.54117647 0.05490196",
    "ANSIBrightBlueColor": "0.47058824 0.39215686 0.98039216",
    "ANSIBrightMagentaColor": "0.70196078 0.23529412 0.90980392",
    "ANSIBrightCyanColor": "0.07843137 0.60784314 0.85490196",
    "ANSIBrightWhiteColor": "1.00000000 1.00000000 1.00000000",
    "BackgroundColor": "0.18039216 0.16470588 0.19215686",
    "TextColor": "0.76470588 0.76078431 0.76862745",
    "TextBoldColor": "0.76470588 0.76078431 0.76862745",
    "CursorColor": "0.76470588 0.76078431 0.76862745",
    "SelectionColor": "0.41176471 0.40000000 0.41960784"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Unikitty Reversible"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Unikitty Reversible.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
