#!/usr/bin/python3
# Icy Dark for macOS Terminal
# License: MIT
# Scheme author: icyphox (https://icyphox.ga)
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
    "ANSIBlackColor": "0.01176471 0.08627451 0.09803922",
    "ANSIRedColor": "0.08627451 0.75686275 0.85098039",
    "ANSIGreenColor": "0.30196078 0.81568627 0.88235294",
    "ANSIYellowColor": "0.50196078 0.87058824 0.91764706",
    "ANSIBlueColor": "0.00000000 0.73725490 0.83137255",
    "ANSIMagentaColor": "0.00000000 0.67450980 0.75686275",
    "ANSICyanColor": "0.14901961 0.77647059 0.85490196",
    "ANSIWhiteColor": "0.04705882 0.48627451 0.54901961",
    "ANSIBrightBlackColor": "0.01960784 0.18039216 0.20392157",
    "ANSIBrightRedColor": "0.08627451 0.75686275 0.85098039",
    "ANSIBrightGreenColor": "0.30196078 0.81568627 0.88235294",
    "ANSIBrightYellowColor": "0.50196078 0.87058824 0.91764706",
    "ANSIBrightBlueColor": "0.00000000 0.73725490 0.83137255",
    "ANSIBrightMagentaColor": "0.00000000 0.67450980 0.75686275",
    "ANSIBrightCyanColor": "0.14901961 0.77647059 0.85490196",
    "ANSIBrightWhiteColor": "0.06274510 0.61176471 0.69019608",
    "BackgroundColor": "0.00784314 0.06274510 0.07058824",
    "TextColor": "0.03529412 0.35686275 0.40392157",
    "TextBoldColor": "0.03529412 0.35686275 0.40392157",
    "CursorColor": "0.03529412 0.35686275 0.40392157",
    "SelectionColor": "0.01568627 0.12156863 0.13725490"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Icy Dark"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Icy Dark.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
