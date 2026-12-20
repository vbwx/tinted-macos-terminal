#!/usr/bin/python3
# Stranger Theme Starcourt for macOS Terminal
# License: MIT
# Scheme author: Stranger Theme (https://github.com/stranger-theme/stranger-theme)
# Scheme system: base24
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
profile_path = os.path.normpath(path + ("/../custom_profiles" if len(sys.argv) > 1 else "") + "/base24")
os.makedirs(profile_path, exist_ok=True)

colors = {
    "ANSIBlackColor": "0.18039216 0.18039216 0.25882353",
    "ANSIRedColor": "1.00000000 0.41960784 0.41960784",
    "ANSIGreenColor": "0.00000000 0.98039216 0.60392157",
    "ANSIYellowColor": "1.00000000 0.84313725 0.00000000",
    "ANSIBlueColor": "0.72941176 0.33333333 0.82745098",
    "ANSIMagentaColor": "1.00000000 0.07843137 0.57647059",
    "ANSICyanColor": "0.00000000 0.80784314 0.81960784",
    "ANSIWhiteColor": "0.96470588 0.96470588 0.96470588",
    "ANSIBrightBlackColor": "0.54901961 0.46666667 0.76470588",
    "ANSIBrightRedColor": "1.00000000 0.53725490 0.53725490",
    "ANSIBrightGreenColor": "0.11764706 1.00000000 0.72156863",
    "ANSIBrightYellowColor": "1.00000000 0.96078431 0.11764706",
    "ANSIBrightBlueColor": "0.84705882 0.45098039 0.94509804",
    "ANSIBrightMagentaColor": "1.00000000 0.19607843 0.69411765",
    "ANSIBrightCyanColor": "0.11764706 0.92549020 0.93725490",
    "ANSIBrightWhiteColor": "1.00000000 1.00000000 1.00000000",
    "BackgroundColor": "0.10196078 0.10196078 0.18039216",
    "TextColor": "0.91764706 0.91764706 0.91764706",
    "TextBoldColor": "0.91764706 0.91764706 0.91764706",
    "CursorColor": "0.91764706 0.91764706 0.91764706",
    "SelectionColor": "0.23921569 0.23921569 0.40000000"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Stranger Theme Starcourt"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Stranger Theme Starcourt.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
