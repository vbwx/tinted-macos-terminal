#!/usr/bin/python3
# Synth Midnight Terminal Light for macOS Terminal
# License: MIT
# Scheme author: Michaël Ball (http://github.com/michael-ball/)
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
    "ANSIBlackColor": "0.81176471 0.81960784 0.82352941",
    "ANSIRedColor": "0.70980392 0.23137255 0.31372549",
    "ANSIGreenColor": "0.02352941 0.91764706 0.38039216",
    "ANSIYellowColor": "0.78823529 0.82745098 0.39215686",
    "ANSIBlueColor": "0.01176471 0.68235294 1.00000000",
    "ANSIMagentaColor": "0.91764706 0.36078431 0.88627451",
    "ANSICyanColor": "0.25882353 1.00000000 0.97647059",
    "ANSIWhiteColor": "0.10196078 0.10588235 0.10980392",
    "ANSIBrightBlackColor": "0.63921569 0.64705882 0.65098039",
    "ANSIBrightRedColor": "0.70980392 0.23137255 0.31372549",
    "ANSIBrightGreenColor": "0.02352941 0.91764706 0.38039216",
    "ANSIBrightYellowColor": "0.78823529 0.82745098 0.39215686",
    "ANSIBrightBlueColor": "0.01176471 0.68235294 1.00000000",
    "ANSIBrightMagentaColor": "0.91764706 0.36078431 0.88627451",
    "ANSIBrightCyanColor": "0.25882353 1.00000000 0.97647059",
    "ANSIBrightWhiteColor": "0.01960784 0.02352941 0.03137255",
    "BackgroundColor": "0.86666667 0.87450980 0.87843137",
    "TextColor": "0.15686275 0.16078431 0.16470588",
    "TextBoldColor": "0.15686275 0.16078431 0.16470588",
    "CursorColor": "0.15686275 0.16078431 0.16470588",
    "SelectionColor": "0.75686275 0.76470588 0.76862745"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Synth Midnight Terminal Light"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Synth Midnight Terminal Light.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
