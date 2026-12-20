#!/usr/bin/python3
# Rosé Pine Dawn for macOS Terminal
# License: MIT
# Scheme author: Emilia Dunfelt &lt;edun@dunfelt.se&gt;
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
    "ANSIBlackColor": "1.00000000 0.98039216 0.95294118",
    "ANSIRedColor": "0.70588235 0.38823529 0.47843137",
    "ANSIGreenColor": "0.15686275 0.41176471 0.51372549",
    "ANSIYellowColor": "0.84313725 0.50980392 0.49411765",
    "ANSIBlueColor": "0.56470588 0.47843137 0.66274510",
    "ANSIMagentaColor": "0.91764706 0.61568627 0.20392157",
    "ANSICyanColor": "0.33725490 0.58039216 0.62352941",
    "ANSIWhiteColor": "0.34117647 0.32156863 0.47450980",
    "ANSIBrightBlackColor": "0.59607843 0.57647059 0.64705882",
    "ANSIBrightRedColor": "0.70588235 0.38823529 0.47843137",
    "ANSIBrightGreenColor": "0.15686275 0.41176471 0.51372549",
    "ANSIBrightYellowColor": "0.84313725 0.50980392 0.49411765",
    "ANSIBrightBlueColor": "0.56470588 0.47843137 0.66274510",
    "ANSIBrightMagentaColor": "0.91764706 0.61568627 0.20392157",
    "ANSIBrightCyanColor": "0.33725490 0.58039216 0.62352941",
    "ANSIBrightWhiteColor": "0.80784314 0.79215686 0.80392157",
    "BackgroundColor": "0.98039216 0.95686275 0.92941176",
    "TextColor": "0.34117647 0.32156863 0.47450980",
    "TextBoldColor": "0.34117647 0.32156863 0.47450980",
    "CursorColor": "0.34117647 0.32156863 0.47450980",
    "SelectionColor": "0.94901961 0.91372549 0.87058824"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Rosé Pine Dawn"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Rosé Pine Dawn.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
