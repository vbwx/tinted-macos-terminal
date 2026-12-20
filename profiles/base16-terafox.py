#!/usr/bin/python3
# terafox for macOS Terminal
# License: MIT
# Scheme author: EdenEast (https://github.com/EdenEast)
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
    "ANSIBlackColor": "0.11372549 0.20000000 0.21568627",
    "ANSIRedColor": "0.90980392 0.36078431 0.31764706",
    "ANSIGreenColor": "0.47843137 0.64313725 0.63137255",
    "ANSIYellowColor": "0.99215686 0.64313725 0.49803922",
    "ANSIBlueColor": "0.35294118 0.57647059 0.66666667",
    "ANSIMagentaColor": "0.67843137 0.36078431 0.48627451",
    "ANSICyanColor": "0.63137255 0.80392157 0.84705882",
    "ANSIWhiteColor": "0.79607843 0.85098039 0.84705882",
    "ANSIBrightBlackColor": "0.30588235 0.31764706 0.34117647",
    "ANSIBrightRedColor": "0.90980392 0.36078431 0.31764706",
    "ANSIBrightGreenColor": "0.47843137 0.64313725 0.63137255",
    "ANSIBrightYellowColor": "0.99215686 0.64313725 0.49803922",
    "ANSIBrightBlueColor": "0.35294118 0.57647059 0.66666667",
    "ANSIBrightMagentaColor": "0.67843137 0.36078431 0.48627451",
    "ANSIBrightCyanColor": "0.63137255 0.80392157 0.84705882",
    "ANSIBrightWhiteColor": "0.93333333 0.93333333 0.93333333",
    "BackgroundColor": "0.08235294 0.14509804 0.15686275",
    "TextColor": "0.90196078 0.91764706 0.91764706",
    "TextBoldColor": "0.90196078 0.91764706 0.91764706",
    "CursorColor": "0.90196078 0.91764706 0.91764706",
    "SelectionColor": "0.14509804 0.25490196 0.27843137"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "terafox"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "terafox.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
