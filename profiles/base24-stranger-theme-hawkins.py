#!/usr/bin/python3
# Stranger Theme Hawkins for macOS Terminal
# License: MIT
# Scheme author: Stranger Theme (https://github.com/stranger-theme/stranger-theme)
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
    "ANSIBlackColor": "0.25098039 0.21176471 0.17254902",
    "ANSIRedColor": "0.74901961 0.38039216 0.41568627",
    "ANSIGreenColor": "0.63921569 0.74509804 0.54901961",
    "ANSIYellowColor": "0.92156863 0.79607843 0.54509804",
    "ANSIBlueColor": "0.50588235 0.63137255 0.75686275",
    "ANSIMagentaColor": "0.70588235 0.55686275 0.67843137",
    "ANSICyanColor": "0.53333333 0.75294118 0.81568627",
    "ANSIWhiteColor": "0.95686275 0.90980392 0.83137255",
    "ANSIBrightBlackColor": "0.61960784 0.52941176 0.40000000",
    "ANSIBrightRedColor": "0.86666667 0.49803922 0.53333333",
    "ANSIBrightGreenColor": "0.75686275 0.86274510 0.66666667",
    "ANSIBrightYellowColor": "1.00000000 0.91372549 0.66274510",
    "ANSIBrightBlueColor": "0.62352941 0.74901961 0.87450980",
    "ANSIBrightMagentaColor": "0.82352941 0.67450980 0.79607843",
    "ANSIBrightCyanColor": "0.65098039 0.87058824 0.93333333",
    "ANSIBrightWhiteColor": "1.00000000 1.00000000 1.00000000",
    "BackgroundColor": "0.17254902 0.13333333 0.09411765",
    "TextColor": "0.90980392 0.86274510 0.78431373",
    "TextBoldColor": "0.90980392 0.86274510 0.78431373",
    "CursorColor": "0.90980392 0.86274510 0.78431373",
    "SelectionColor": "0.30196078 0.26274510 0.22352941"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Stranger Theme Hawkins"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Stranger Theme Hawkins.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
