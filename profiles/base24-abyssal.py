#!/usr/bin/python3
# Abyssal for macOS Terminal
# License: MIT
# Scheme author: Joss Wright (https://www.weirddatascience.net)
# Scheme system: base24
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
profile_path = os.path.normpath(path + ("/../custom_profiles" if len(sys.argv) > 1 else "") + "/base24")
os.makedirs(profile_path, exist_ok=True)

colors = {
    "ANSIBlackColor": "0.10588235 0.16862745 0.20392157",
    "ANSIRedColor": "1.00000000 0.45882353 0.09411765",
    "ANSIGreenColor": "0.22352941 0.66666667 0.38431373",
    "ANSIYellowColor": "1.00000000 0.80000000 0.00000000",
    "ANSIBlueColor": "0.00392157 0.62745098 0.89411765",
    "ANSIMagentaColor": "0.67058824 0.36078431 0.79607843",
    "ANSICyanColor": "0.25098039 0.87843137 0.81568627",
    "ANSIWhiteColor": "0.90588235 0.90588235 0.96862745",
    "ANSIBrightBlackColor": "0.30980392 0.35686275 0.40000000",
    "ANSIBrightRedColor": "0.99607843 0.67450980 0.34117647",
    "ANSIBrightGreenColor": "0.29803922 0.87843137 0.43921569",
    "ANSIBrightYellowColor": "1.00000000 0.93333333 0.31372549",
    "ANSIBrightBlueColor": "0.29411765 0.59215686 0.78431373",
    "ANSIBrightMagentaColor": "0.72941176 0.55686275 0.98039216",
    "ANSIBrightCyanColor": "0.12549020 0.69803922 0.66666667",
    "ANSIBrightWhiteColor": "0.96862745 0.96862745 1.00000000",
    "BackgroundColor": "0.00000000 0.00000000 0.00000000",
    "TextColor": "0.87843137 0.89411765 0.90588235",
    "TextBoldColor": "0.87843137 0.89411765 0.90588235",
    "CursorColor": "0.87843137 0.89411765 0.90588235",
    "SelectionColor": "0.20392157 0.23921569 0.27450980"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Abyssal"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Abyssal.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
