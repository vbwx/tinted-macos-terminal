#!/usr/bin/python3
# Yesterday for macOS Terminal
# License: MIT
# Scheme author: FroZnShiva (https://github.com/FroZnShiva)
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
    "ANSIBlackColor": "0.15686275 0.16470588 0.18039216",
    "ANSIRedColor": "0.78431373 0.15686275 0.16078431",
    "ANSIGreenColor": "0.44313725 0.54901961 0.00000000",
    "ANSIYellowColor": "0.91764706 0.71764706 0.00000000",
    "ANSIBlueColor": "0.25882353 0.44313725 0.68235294",
    "ANSIMagentaColor": "0.53725490 0.34901961 0.65882353",
    "ANSICyanColor": "0.24313725 0.60000000 0.62352941",
    "ANSIWhiteColor": "0.93725490 0.93725490 0.93725490",
    "ANSIBrightBlackColor": "0.58823529 0.59607843 0.58823529",
    "ANSIBrightRedColor": "0.78431373 0.15686275 0.16078431",
    "ANSIBrightGreenColor": "0.44313725 0.54901961 0.00000000",
    "ANSIBrightYellowColor": "0.91764706 0.71764706 0.00000000",
    "ANSIBrightBlueColor": "0.25882353 0.44313725 0.68235294",
    "ANSIBrightMagentaColor": "0.53725490 0.34901961 0.65882353",
    "ANSIBrightCyanColor": "0.24313725 0.60000000 0.62352941",
    "ANSIBrightWhiteColor": "1.00000000 1.00000000 1.00000000",
    "BackgroundColor": "0.11372549 0.12156863 0.12941176",
    "TextColor": "0.83921569 0.83921569 0.83921569",
    "TextBoldColor": "0.83921569 0.83921569 0.83921569",
    "CursorColor": "0.83921569 0.83921569 0.83921569",
    "SelectionColor": "0.30196078 0.30196078 0.29803922"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Yesterday"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Yesterday.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
