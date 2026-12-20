#!/usr/bin/python3
# Solarized Light for macOS Terminal
# License: MIT
# Scheme author: Ethan Schoonover (modified by aramisgithub)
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
    "ANSIBlackColor": "0.93333333 0.90980392 0.83529412",
    "ANSIRedColor": "0.86274510 0.19607843 0.18431373",
    "ANSIGreenColor": "0.52156863 0.60000000 0.00000000",
    "ANSIYellowColor": "0.70980392 0.53725490 0.00000000",
    "ANSIBlueColor": "0.14901961 0.54509804 0.82352941",
    "ANSIMagentaColor": "0.42352941 0.44313725 0.76862745",
    "ANSICyanColor": "0.16470588 0.63137255 0.59607843",
    "ANSIWhiteColor": "0.02745098 0.21176471 0.25882353",
    "ANSIBrightBlackColor": "0.51372549 0.58039216 0.58823529",
    "ANSIBrightRedColor": "0.86274510 0.19607843 0.18431373",
    "ANSIBrightGreenColor": "0.52156863 0.60000000 0.00000000",
    "ANSIBrightYellowColor": "0.70980392 0.53725490 0.00000000",
    "ANSIBrightBlueColor": "0.14901961 0.54509804 0.82352941",
    "ANSIBrightMagentaColor": "0.42352941 0.44313725 0.76862745",
    "ANSIBrightCyanColor": "0.16470588 0.63137255 0.59607843",
    "ANSIBrightWhiteColor": "0.00000000 0.16862745 0.21176471",
    "BackgroundColor": "0.99215686 0.96470588 0.89019608",
    "TextColor": "0.34509804 0.43137255 0.45882353",
    "TextBoldColor": "0.34509804 0.43137255 0.45882353",
    "CursorColor": "0.34509804 0.43137255 0.45882353",
    "SelectionColor": "0.57647059 0.63137255 0.63137255"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Solarized Light"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Solarized Light.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
