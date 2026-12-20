#!/usr/bin/python3
# Ayu Light for macOS Terminal
# License: MIT
# Scheme author: Tinted Theming (https://github.com/tinted-theming), Ayu Theme (https://github.com/ayu-theme)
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
    "ANSIBlackColor": "0.92941176 0.93725490 0.94509804",
    "ANSIRedColor": "0.94117647 0.44313725 0.44313725",
    "ANSIGreenColor": "0.42352941 0.74901961 0.28627451",
    "ANSIYellowColor": "0.94901961 0.68235294 0.28627451",
    "ANSIBlueColor": "0.22352941 0.61960784 0.90196078",
    "ANSIMagentaColor": "0.63921569 0.47843137 0.80000000",
    "ANSICyanColor": "0.29803922 0.74901961 0.60000000",
    "ANSIWhiteColor": "0.30588235 0.32156863 0.34117647",
    "ANSIBrightBlackColor": "0.62745098 0.65098039 0.67450980",
    "ANSIBrightRedColor": "1.00000000 0.45098039 0.51372549",
    "ANSIBrightGreenColor": "0.52549020 0.70196078 0.00000000",
    "ANSIBrightYellowColor": "1.00000000 0.66666667 0.20000000",
    "ANSIBrightBlueColor": "0.27843137 0.54117647 0.80000000",
    "ANSIBrightMagentaColor": "0.70980392 0.58431373 0.83921569",
    "ANSIBrightCyanColor": "0.33333333 0.70588235 0.83137255",
    "ANSIBrightWhiteColor": "0.25098039 0.26666667 0.27843137",
    "BackgroundColor": "0.97254902 0.97647059 0.98039216",
    "TextColor": "0.36078431 0.38039216 0.40000000",
    "TextBoldColor": "0.36078431 0.38039216 0.40000000",
    "CursorColor": "0.36078431 0.38039216 0.40000000",
    "SelectionColor": "0.82352941 0.83137255 0.84705882"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Ayu Light"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Ayu Light.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
