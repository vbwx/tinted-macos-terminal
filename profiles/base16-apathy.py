#!/usr/bin/python3
# Apathy for macOS Terminal
# License: MIT
# Scheme author: Jannik Siebert (https://github.com/janniks)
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
    "ANSIBlackColor": "0.04313725 0.20392157 0.17647059",
    "ANSIRedColor": "0.24313725 0.58823529 0.53333333",
    "ANSIGreenColor": "0.53333333 0.24313725 0.58823529",
    "ANSIYellowColor": "0.24313725 0.29803922 0.58823529",
    "ANSIBlueColor": "0.58823529 0.53333333 0.24313725",
    "ANSIMagentaColor": "0.29803922 0.58823529 0.24313725",
    "ANSICyanColor": "0.58823529 0.24313725 0.29803922",
    "ANSIWhiteColor": "0.65490196 0.80784314 0.78431373",
    "ANSIBrightBlackColor": "0.16862745 0.40784314 0.36862745",
    "ANSIBrightRedColor": "0.24313725 0.58823529 0.53333333",
    "ANSIBrightGreenColor": "0.53333333 0.24313725 0.58823529",
    "ANSIBrightYellowColor": "0.24313725 0.29803922 0.58823529",
    "ANSIBrightBlueColor": "0.58823529 0.53333333 0.24313725",
    "ANSIBrightMagentaColor": "0.29803922 0.58823529 0.24313725",
    "ANSIBrightCyanColor": "0.58823529 0.24313725 0.29803922",
    "ANSIBrightWhiteColor": "0.82352941 0.90588235 0.89411765",
    "BackgroundColor": "0.01176471 0.10196078 0.08627451",
    "TextColor": "0.50588235 0.70980392 0.67450980",
    "TextBoldColor": "0.50588235 0.70980392 0.67450980",
    "CursorColor": "0.50588235 0.70980392 0.67450980",
    "SelectionColor": "0.09411765 0.30588235 0.27058824"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Apathy"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Apathy.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
