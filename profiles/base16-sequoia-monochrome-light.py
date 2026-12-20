#!/usr/bin/python3
# Sequoia Monochrome Light for macOS Terminal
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
    "ANSIRedColor": "0.32156863 0.33725490 0.40000000",
    "ANSIGreenColor": "0.18039216 0.18823529 0.21960784",
    "ANSIYellowColor": "0.31372549 0.32549020 0.36862745",
    "ANSIBlueColor": "0.37254902 0.38823529 0.43921569",
    "ANSIMagentaColor": "0.31372549 0.32549020 0.36862745",
    "ANSICyanColor": "0.27058824 0.27843137 0.32156863",
    "ANSIWhiteColor": "0.15686275 0.16078431 0.18823529",
    "ANSIBrightBlackColor": "0.61568627 0.63529412 0.67843137",
    "ANSIBrightRedColor": "0.32156863 0.33725490 0.40000000",
    "ANSIBrightGreenColor": "0.18039216 0.18823529 0.21960784",
    "ANSIBrightYellowColor": "0.31372549 0.32549020 0.36862745",
    "ANSIBrightBlueColor": "0.37254902 0.38823529 0.43921569",
    "ANSIBrightMagentaColor": "0.31372549 0.32549020 0.36862745",
    "ANSIBrightCyanColor": "0.27058824 0.27843137 0.32156863",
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

profile["name"] = "Sequoia Monochrome Light"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Sequoia Monochrome Light.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
