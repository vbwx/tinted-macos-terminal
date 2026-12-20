#!/usr/bin/python3
# Oxocarbon Dark for macOS Terminal
# License: MIT
# Scheme author: shaunsingh/IBM, Tinted Theming (https://github.com/tinted-theming)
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
    "ANSIBlackColor": "0.14901961 0.14901961 0.14901961",
    "ANSIRedColor": "0.93333333 0.32549020 0.58823529",
    "ANSIGreenColor": "0.25882353 0.74509804 0.39607843",
    "ANSIYellowColor": "1.00000000 0.43529412 0.00000000",
    "ANSIBlueColor": "0.20000000 0.69411765 1.00000000",
    "ANSIMagentaColor": "0.74509804 0.58431373 1.00000000",
    "ANSICyanColor": "0.23921569 0.85882353 0.85098039",
    "ANSIWhiteColor": "1.00000000 1.00000000 1.00000000",
    "ANSIBrightBlackColor": "0.32156863 0.32156863 0.32156863",
    "ANSIBrightRedColor": "0.93333333 0.32549020 0.58823529",
    "ANSIBrightGreenColor": "0.25882353 0.74509804 0.39607843",
    "ANSIBrightYellowColor": "1.00000000 0.43529412 0.00000000",
    "ANSIBrightBlueColor": "0.20000000 0.69411765 1.00000000",
    "ANSIBrightMagentaColor": "0.74509804 0.58431373 1.00000000",
    "ANSIBrightCyanColor": "0.23921569 0.85882353 0.85098039",
    "ANSIBrightWhiteColor": "0.03137255 0.74117647 0.72941176",
    "BackgroundColor": "0.08627451 0.08627451 0.08627451",
    "TextColor": "0.94901961 0.95686275 0.97254902",
    "TextBoldColor": "0.94901961 0.95686275 0.97254902",
    "CursorColor": "0.94901961 0.95686275 0.97254902",
    "SelectionColor": "0.22352941 0.22352941 0.22352941"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Oxocarbon Dark"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Oxocarbon Dark.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
