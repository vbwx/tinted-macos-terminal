#!/usr/bin/python3
# Jellybeans for macOS Terminal
# License: MIT
# Scheme author: FredHappyface (https://github.com/fredHappyface), converted to Base16 by https://github.com/nonetrix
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
    "ANSIBlackColor": "0.57254902 0.57254902 0.57254902",
    "ANSIRedColor": "1.00000000 0.63137255 0.63137255",
    "ANSIGreenColor": "0.74117647 0.87058824 0.67058824",
    "ANSIYellowColor": "1.00000000 0.86274510 0.62745098",
    "ANSIBlueColor": "0.69411765 0.84705882 0.96470588",
    "ANSIMagentaColor": "0.98431373 0.85490196 1.00000000",
    "ANSICyanColor": "0.10196078 0.69803922 0.65882353",
    "ANSIWhiteColor": "0.87058824 0.87058824 0.87058824",
    "ANSIBrightBlackColor": "0.77254902 0.77254902 0.77254902",
    "ANSIBrightRedColor": "1.00000000 0.63137255 0.63137255",
    "ANSIBrightGreenColor": "0.74117647 0.87058824 0.67058824",
    "ANSIBrightYellowColor": "1.00000000 0.86274510 0.62745098",
    "ANSIBrightBlueColor": "0.69411765 0.84705882 0.96470588",
    "ANSIBrightMagentaColor": "0.98431373 0.85490196 1.00000000",
    "ANSIBrightCyanColor": "0.10196078 0.69803922 0.65882353",
    "ANSIBrightWhiteColor": "1.00000000 1.00000000 1.00000000",
    "BackgroundColor": "0.07058824 0.07058824 0.07058824",
    "TextColor": "0.83529412 0.83529412 0.83529412",
    "TextBoldColor": "0.83529412 0.83529412 0.83529412",
    "CursorColor": "0.83529412 0.83529412 0.83529412",
    "SelectionColor": "0.74117647 0.74117647 0.74117647"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Jellybeans"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Jellybeans.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
