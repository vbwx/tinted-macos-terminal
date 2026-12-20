#!/usr/bin/python3
# Edge Dark for macOS Terminal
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
    "ANSIBlackColor": "0.19215686 0.19607843 0.20784314",
    "ANSIRedColor": "0.90588235 0.44313725 0.44313725",
    "ANSIGreenColor": "0.63137255 0.74901961 0.47058824",
    "ANSIYellowColor": "0.85882353 0.71764706 0.45490196",
    "ANSIBlueColor": "0.45098039 0.70196078 0.90588235",
    "ANSIMagentaColor": "0.82745098 0.56470588 0.90588235",
    "ANSICyanColor": "0.36862745 0.72941176 0.64705882",
    "ANSIWhiteColor": "0.79215686 0.80000000 0.80784314",
    "ANSIBrightBlackColor": "0.29019608 0.29803922 0.30980392",
    "ANSIBrightRedColor": "0.90588235 0.44313725 0.44313725",
    "ANSIBrightGreenColor": "0.63137255 0.74901961 0.47058824",
    "ANSIBrightYellowColor": "0.85882353 0.71764706 0.45490196",
    "ANSIBrightBlueColor": "0.45098039 0.70196078 0.90588235",
    "ANSIBrightMagentaColor": "0.82745098 0.56470588 0.90588235",
    "ANSIBrightCyanColor": "0.36862745 0.72941176 0.64705882",
    "ANSIBrightWhiteColor": "0.89411765 0.89803922 0.90196078",
    "BackgroundColor": "0.14901961 0.15294118 0.16078431",
    "TextColor": "0.68627451 0.69803922 0.70980392",
    "TextBoldColor": "0.68627451 0.69803922 0.70980392",
    "CursorColor": "0.68627451 0.69803922 0.70980392",
    "SelectionColor": "0.23921569 0.24705882 0.25882353"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Edge Dark"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Edge Dark.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
