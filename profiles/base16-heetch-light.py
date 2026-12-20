#!/usr/bin/python3
# Heetch Light for macOS Terminal
# License: MIT
# Scheme author: Geoffrey Teale (tealeg@gmail.com), Tinted Theming (https://github.com/tinted-theming)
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
    "ANSIBlackColor": "0.87058824 0.85490196 0.88627451",
    "ANSIRedColor": "0.97254902 0.00000000 0.34901961",
    "ANSIGreenColor": "0.35686275 0.71372549 0.41568627",
    "ANSIYellowColor": "0.74117647 0.59215686 0.00392157",
    "ANSIBlueColor": "0.35686275 0.63529412 0.71372549",
    "ANSIMagentaColor": "0.56078431 0.42352941 0.59215686",
    "ANSICyanColor": "0.27843137 0.97647059 0.96078431",
    "ANSIWhiteColor": "0.22352941 0.14509804 0.31764706",
    "ANSIBrightBlackColor": "0.61176471 0.57254902 0.65882353",
    "ANSIBrightRedColor": "0.97254902 0.00000000 0.34901961",
    "ANSIBrightGreenColor": "0.35686275 0.71372549 0.41568627",
    "ANSIBrightYellowColor": "0.74117647 0.59215686 0.00392157",
    "ANSIBrightBlueColor": "0.35686275 0.63529412 0.71372549",
    "ANSIBrightMagentaColor": "0.56078431 0.42352941 0.59215686",
    "ANSIBrightCyanColor": "0.27843137 0.97647059 0.96078431",
    "ANSIBrightWhiteColor": "0.09803922 0.00392157 0.20392157",
    "BackgroundColor": "0.99607843 1.00000000 1.00000000",
    "TextColor": "0.35294118 0.28627451 0.43137255",
    "TextBoldColor": "0.35294118 0.28627451 0.43137255",
    "CursorColor": "0.35294118 0.28627451 0.43137255",
    "SelectionColor": "0.74117647 0.71372549 0.77254902"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Heetch Light"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Heetch Light.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
