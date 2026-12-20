#!/usr/bin/python3
# Sequoia Retro Light for macOS Terminal
# License: MIT
# Scheme author: Micheal Andreuzza (https://michaelandreuzza.com/)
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
    "ANSIBlackColor": "0.88627451 0.89019608 0.90980392",
    "ANSIRedColor": "0.37254902 0.47450980 0.50980392",
    "ANSIGreenColor": "0.29019608 0.43921569 0.30588235",
    "ANSIYellowColor": "0.74901961 0.32156863 0.21960784",
    "ANSIBlueColor": "0.27058824 0.41568627 0.50980392",
    "ANSIMagentaColor": "0.74901961 0.32156863 0.21960784",
    "ANSICyanColor": "0.54117647 0.39607843 0.22352941",
    "ANSIWhiteColor": "0.15686275 0.16078431 0.18823529",
    "ANSIBrightBlackColor": "0.33725490 0.34117647 0.37647059",
    "ANSIBrightRedColor": "0.37254902 0.47450980 0.50980392",
    "ANSIBrightGreenColor": "0.29019608 0.43921569 0.30588235",
    "ANSIBrightYellowColor": "0.74901961 0.32156863 0.21960784",
    "ANSIBrightBlueColor": "0.27058824 0.41568627 0.50980392",
    "ANSIBrightMagentaColor": "0.74901961 0.32156863 0.21960784",
    "ANSIBrightCyanColor": "0.54117647 0.39607843 0.22352941",
    "ANSIBrightWhiteColor": "0.05882353 0.06274510 0.07843137",
    "BackgroundColor": "0.92941176 0.93333333 0.94901961",
    "TextColor": "0.15686275 0.16078431 0.18823529",
    "TextBoldColor": "0.15686275 0.16078431 0.18823529",
    "CursorColor": "0.15686275 0.16078431 0.18823529",
    "SelectionColor": "0.88627451 0.89019608 0.90980392"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Sequoia Retro Light"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Sequoia Retro Light.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
