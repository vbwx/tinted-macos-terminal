#!/usr/bin/python3
# Neovim Light for macOS Terminal
# License: MIT
# Scheme author: https://github.com/neovim/neovim/blob/master/src/nvim/highlight_group.c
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
    "ANSIBlackColor": "0.93333333 0.94509804 0.97254902",
    "ANSIRedColor": "0.34901961 0.00000000 0.03137255",
    "ANSIGreenColor": "0.00000000 0.33333333 0.13725490",
    "ANSIYellowColor": "0.41960784 0.32549020 0.00000000",
    "ANSIBlueColor": "0.00000000 0.29803922 0.45098039",
    "ANSIMagentaColor": "0.27843137 0.00000000 0.27058824",
    "ANSICyanColor": "0.00000000 0.45098039 0.45098039",
    "ANSIWhiteColor": "0.02745098 0.03137255 0.05098039",
    "ANSIBrightBlackColor": "0.30980392 0.32156863 0.34509804",
    "ANSIBrightRedColor": "0.34901961 0.00000000 0.03137255",
    "ANSIBrightGreenColor": "0.00000000 0.33333333 0.13725490",
    "ANSIBrightYellowColor": "0.41960784 0.32549020 0.00000000",
    "ANSIBrightBlueColor": "0.00000000 0.29803922 0.45098039",
    "ANSIBrightMagentaColor": "0.27843137 0.00000000 0.27058824",
    "ANSIBrightCyanColor": "0.00000000 0.45098039 0.45098039",
    "ANSIBrightWhiteColor": "0.02745098 0.03137255 0.05098039",
    "BackgroundColor": "0.87843137 0.88627451 0.91764706",
    "TextColor": "0.07843137 0.08627451 0.10588235",
    "TextBoldColor": "0.07843137 0.08627451 0.10588235",
    "CursorColor": "0.07843137 0.08627451 0.10588235",
    "SelectionColor": "0.60784314 0.61960784 0.64313725"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Neovim Light"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Neovim Light.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
