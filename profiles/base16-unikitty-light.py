#!/usr/bin/python3
# Unikitty Light for macOS Terminal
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
    "ANSIBlackColor": "0.88235294 0.88235294 0.88627451",
    "ANSIRedColor": "0.84705882 0.07450980 0.49803922",
    "ANSIGreenColor": "0.09019608 0.67843137 0.59607843",
    "ANSIYellowColor": "0.86274510 0.54117647 0.05490196",
    "ANSIBlueColor": "0.46666667 0.36470588 1.00000000",
    "ANSIMagentaColor": "0.66666667 0.09019608 0.90196078",
    "ANSICyanColor": "0.07843137 0.60784314 0.85490196",
    "ANSIWhiteColor": "0.30980392 0.29411765 0.31764706",
    "ANSIBrightBlackColor": "0.65490196 0.64705882 0.65882353",
    "ANSIBrightRedColor": "0.84705882 0.07450980 0.49803922",
    "ANSIBrightGreenColor": "0.09019608 0.67843137 0.59607843",
    "ANSIBrightYellowColor": "0.86274510 0.54117647 0.05490196",
    "ANSIBrightBlueColor": "0.46666667 0.36470588 1.00000000",
    "ANSIBrightMagentaColor": "0.66666667 0.09019608 0.90196078",
    "ANSIBrightCyanColor": "0.07843137 0.60784314 0.85490196",
    "ANSIBrightWhiteColor": "0.19607843 0.17647059 0.20392157",
    "BackgroundColor": "1.00000000 1.00000000 1.00000000",
    "TextColor": "0.42352941 0.41176471 0.43137255",
    "TextBoldColor": "0.42352941 0.41176471 0.43137255",
    "CursorColor": "0.42352941 0.41176471 0.43137255",
    "SelectionColor": "0.76862745 0.76470588 0.77254902"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Unikitty Light"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Unikitty Light.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
