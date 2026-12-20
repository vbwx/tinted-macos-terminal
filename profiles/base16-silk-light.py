#!/usr/bin/python3
# Silk Light for macOS Terminal
# License: MIT
# Scheme author: Gabriel Fontes (https://github.com/Misterio77)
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
    "ANSIBlackColor": "0.80000000 0.83137255 0.82745098",
    "ANSIRedColor": "0.81176471 0.26274510 0.18039216",
    "ANSIGreenColor": "0.42352941 0.63921569 0.54901961",
    "ANSIYellowColor": "0.81176471 0.67843137 0.14509804",
    "ANSIBlueColor": "0.22352941 0.66666667 0.78823529",
    "ANSIMagentaColor": "0.43137255 0.39607843 0.50980392",
    "ANSICyanColor": "0.19607843 0.61176471 0.63529412",
    "ANSIWhiteColor": "0.05490196 0.23529412 0.27450980",
    "ANSIBrightBlackColor": "0.36078431 0.47058824 0.48235294",
    "ANSIBrightRedColor": "0.81176471 0.26274510 0.18039216",
    "ANSIBrightGreenColor": "0.42352941 0.63921569 0.54901961",
    "ANSIBrightYellowColor": "0.81176471 0.67843137 0.14509804",
    "ANSIBrightBlueColor": "0.22352941 0.66666667 0.78823529",
    "ANSIBrightMagentaColor": "0.43137255 0.39607843 0.50980392",
    "ANSIBrightCyanColor": "0.19607843 0.61176471 0.63529412",
    "ANSIBrightWhiteColor": "0.82352941 0.98039216 1.00000000",
    "BackgroundColor": "0.91372549 0.94509804 0.93725490",
    "TextColor": "0.21960784 0.31764706 0.33725490",
    "TextBoldColor": "0.21960784 0.31764706 0.33725490",
    "CursorColor": "0.21960784 0.31764706 0.33725490",
    "SelectionColor": "0.56470588 0.71764706 0.71372549"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Silk Light"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Silk Light.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
