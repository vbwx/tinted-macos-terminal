#!/usr/bin/python3
# UwUnicorn for macOS Terminal
# License: MIT
# Scheme author: Fernando Marques (https://github.com/RakkiUwU) and Gabriel Fontes (https://github.com/Misterio77)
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
    "ANSIBlackColor": "0.18431373 0.16470588 0.24705882",
    "ANSIRedColor": "0.52941176 0.48235294 0.71372549",
    "ANSIGreenColor": "0.78823529 0.39607843 0.74901961",
    "ANSIYellowColor": "0.65882353 0.29019608 0.45098039",
    "ANSIBlueColor": "0.41568627 0.61960784 0.70980392",
    "ANSIMagentaColor": "0.47058824 0.63921569 0.56078431",
    "ANSICyanColor": "0.61176471 0.37254902 0.80784314",
    "ANSIWhiteColor": "0.85098039 0.76078431 0.77647059",
    "ANSIBrightBlackColor": "0.42352941 0.23529412 0.69803922",
    "ANSIBrightRedColor": "0.52941176 0.48235294 0.71372549",
    "ANSIBrightGreenColor": "0.78823529 0.39607843 0.74901961",
    "ANSIBrightYellowColor": "0.65882353 0.29019608 0.45098039",
    "ANSIBrightBlueColor": "0.41568627 0.61960784 0.70980392",
    "ANSIBrightMagentaColor": "0.47058824 0.63921569 0.56078431",
    "ANSIBrightCyanColor": "0.61176471 0.37254902 0.80784314",
    "ANSIBrightWhiteColor": "0.89411765 0.80000000 0.81568627",
    "BackgroundColor": "0.14117647 0.10588235 0.14901961",
    "TextColor": "0.93333333 0.83529412 0.85098039",
    "TextBoldColor": "0.93333333 0.83529412 0.85098039",
    "CursorColor": "0.93333333 0.83529412 0.85098039",
    "SelectionColor": "0.27450980 0.20784314 0.29019608"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "UwUnicorn"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "UwUnicorn.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
