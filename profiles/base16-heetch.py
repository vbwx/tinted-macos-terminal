#!/usr/bin/python3
# Heetch Dark for macOS Terminal
# License: MIT
# Scheme author: Geoffrey Teale (tealeg@gmail.com)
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
    "ANSIBlackColor": "0.22352941 0.14509804 0.31764706",
    "ANSIRedColor": "0.15294118 0.85098039 0.83529412",
    "ANSIGreenColor": "0.76470588 0.21176471 0.47058824",
    "ANSIYellowColor": "0.56078431 0.42352941 0.59215686",
    "ANSIBlueColor": "0.74117647 0.00392157 0.32156863",
    "ANSIMagentaColor": "0.50980392 0.01176471 0.29803922",
    "ANSICyanColor": "0.97254902 0.00000000 0.34901961",
    "ANSIWhiteColor": "0.87058824 0.85490196 0.88627451",
    "ANSIBrightBlackColor": "0.48235294 0.42745098 0.54509804",
    "ANSIBrightRedColor": "0.15294118 0.85098039 0.83529412",
    "ANSIBrightGreenColor": "0.76470588 0.21176471 0.47058824",
    "ANSIBrightYellowColor": "0.56078431 0.42352941 0.59215686",
    "ANSIBrightBlueColor": "0.74117647 0.00392157 0.32156863",
    "ANSIBrightMagentaColor": "0.50980392 0.01176471 0.29803922",
    "ANSIBrightCyanColor": "0.97254902 0.00000000 0.34901961",
    "ANSIBrightWhiteColor": "0.99607843 1.00000000 1.00000000",
    "BackgroundColor": "0.09803922 0.00392157 0.20392157",
    "TextColor": "0.74117647 0.71372549 0.77254902",
    "TextBoldColor": "0.74117647 0.71372549 0.77254902",
    "CursorColor": "0.74117647 0.71372549 0.77254902",
    "SelectionColor": "0.35294118 0.28627451 0.43137255"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Heetch Dark"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Heetch Dark.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
