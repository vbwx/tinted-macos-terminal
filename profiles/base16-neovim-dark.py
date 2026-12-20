#!/usr/bin/python3
# Neovim Dark for macOS Terminal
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
    "ANSIBlackColor": "0.02745098 0.03137255 0.05098039",
    "ANSIRedColor": "1.00000000 0.75294118 0.72549020",
    "ANSIGreenColor": "0.70196078 0.96470588 0.75294118",
    "ANSIYellowColor": "0.98823529 0.87843137 0.58039216",
    "ANSIBlueColor": "0.65098039 0.85882353 1.00000000",
    "ANSIMagentaColor": "1.00000000 0.79215686 1.00000000",
    "ANSICyanColor": "0.54901961 0.97254902 0.96862745",
    "ANSIWhiteColor": "0.93333333 0.94509804 0.97254902",
    "ANSIBrightBlackColor": "0.60784314 0.61960784 0.64313725",
    "ANSIBrightRedColor": "1.00000000 0.75294118 0.72549020",
    "ANSIBrightGreenColor": "0.70196078 0.96470588 0.75294118",
    "ANSIBrightYellowColor": "0.98823529 0.87843137 0.58039216",
    "ANSIBrightBlueColor": "0.65098039 0.85882353 1.00000000",
    "ANSIBrightMagentaColor": "1.00000000 0.79215686 1.00000000",
    "ANSIBrightCyanColor": "0.54901961 0.97254902 0.96862745",
    "ANSIBrightWhiteColor": "0.93333333 0.94509804 0.97254902",
    "BackgroundColor": "0.07843137 0.08627451 0.10588235",
    "TextColor": "0.87843137 0.88627451 0.91764706",
    "TextBoldColor": "0.87843137 0.88627451 0.91764706",
    "CursorColor": "0.87843137 0.88627451 0.91764706",
    "SelectionColor": "0.30980392 0.32156863 0.34509804"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Neovim Dark"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Neovim Dark.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
