#!/usr/bin/python3
# Gruvbox Dark Medium (Forest) for macOS Terminal
# License: MIT
# Scheme author: Muhammad Talha (muhammadtalha.quant@gmail.com), morhetz (https://github.com/morhetz/gruvbox)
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
    "ANSIBlackColor": "0.23529412 0.21960784 0.21176471",
    "ANSIRedColor": "0.98431373 0.28627451 0.20392157",
    "ANSIGreenColor": "0.72156863 0.73333333 0.14901961",
    "ANSIYellowColor": "0.98039216 0.74117647 0.18431373",
    "ANSIBlueColor": "0.72156863 0.73333333 0.14901961",
    "ANSIMagentaColor": "0.58823529 0.74117647 0.63529412",
    "ANSICyanColor": "0.37254902 0.42352941 0.12156863",
    "ANSIWhiteColor": "0.92156863 0.85882353 0.69803922",
    "ANSIBrightBlackColor": "0.40000000 0.36078431 0.31372549",
    "ANSIBrightRedColor": "0.98431373 0.28627451 0.20392157",
    "ANSIBrightGreenColor": "0.72156863 0.73333333 0.14901961",
    "ANSIBrightYellowColor": "0.98039216 0.74117647 0.18431373",
    "ANSIBrightBlueColor": "0.72156863 0.73333333 0.14901961",
    "ANSIBrightMagentaColor": "0.58823529 0.74117647 0.63529412",
    "ANSIBrightCyanColor": "0.37254902 0.42352941 0.12156863",
    "ANSIBrightWhiteColor": "0.98431373 0.94509804 0.78039216",
    "BackgroundColor": "0.15686275 0.15686275 0.15686275",
    "TextColor": "0.83529412 0.76862745 0.63137255",
    "TextBoldColor": "0.83529412 0.76862745 0.63137255",
    "CursorColor": "0.83529412 0.76862745 0.63137255",
    "SelectionColor": "0.31372549 0.28627451 0.27058824"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Gruvbox Dark Medium (Forest)"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Gruvbox Dark Medium (Forest).terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
