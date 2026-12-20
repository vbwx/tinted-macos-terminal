#!/usr/bin/python3
# Gruber for macOS Terminal
# License: MIT
# Scheme author: Patel, Nimai &lt;nimai.m.patel@gmail.com&gt;, colors from www.github.com/rexim/gruber-darker-theme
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
    "ANSIBlackColor": "0.27058824 0.23921569 0.25490196",
    "ANSIRedColor": "0.95686275 0.21960784 0.25490196",
    "ANSIGreenColor": "0.45098039 0.78823529 0.21176471",
    "ANSIYellowColor": "1.00000000 0.86666667 0.20000000",
    "ANSIBlueColor": "0.58823529 0.65098039 0.78431373",
    "ANSIMagentaColor": "0.61960784 0.58431373 0.78039216",
    "ANSICyanColor": "0.58431373 0.66274510 0.62352941",
    "ANSIWhiteColor": "0.96078431 0.96078431 0.96078431",
    "ANSIBrightBlackColor": "0.32156863 0.28627451 0.30588235",
    "ANSIBrightRedColor": "0.95686275 0.21960784 0.25490196",
    "ANSIBrightGreenColor": "0.45098039 0.78823529 0.21176471",
    "ANSIBrightYellowColor": "1.00000000 0.86666667 0.20000000",
    "ANSIBrightBlueColor": "0.58823529 0.65098039 0.78431373",
    "ANSIBrightMagentaColor": "0.61960784 0.58431373 0.78039216",
    "ANSIBrightCyanColor": "0.58431373 0.66274510 0.62352941",
    "ANSIBrightWhiteColor": "0.89411765 0.89411765 0.93725490",
    "BackgroundColor": "0.09411765 0.09411765 0.09411765",
    "TextColor": "0.95686275 0.95686275 1.00000000",
    "TextBoldColor": "0.95686275 0.95686275 1.00000000",
    "CursorColor": "0.95686275 0.95686275 1.00000000",
    "SelectionColor": "0.28235294 0.28235294 0.28235294"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Gruber"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Gruber.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
