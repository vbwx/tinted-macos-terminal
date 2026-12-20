#!/usr/bin/python3
# Cacao for macOS Terminal
# License: MIT
# Scheme author: Teshre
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
    "ANSIBlackColor": "0.14117647 0.09803922 0.07450980",
    "ANSIRedColor": "0.87843137 0.43921569 0.36078431",
    "ANSIGreenColor": "0.60392157 0.78823529 0.47843137",
    "ANSIYellowColor": "0.90980392 0.65882353 0.29019608",
    "ANSIBlueColor": "0.65882353 0.60392157 0.81568627",
    "ANSIMagentaColor": "0.80784314 0.54117647 0.69019608",
    "ANSICyanColor": "0.45490196 0.78431373 0.69019608",
    "ANSIWhiteColor": "0.93333333 0.87058824 0.80392157",
    "ANSIBrightBlackColor": "0.46274510 0.37647059 0.32156863",
    "ANSIBrightRedColor": "0.87843137 0.43921569 0.36078431",
    "ANSIBrightGreenColor": "0.60392157 0.78823529 0.47843137",
    "ANSIBrightYellowColor": "0.90980392 0.65882353 0.29019608",
    "ANSIBrightBlueColor": "0.65882353 0.60392157 0.81568627",
    "ANSIBrightMagentaColor": "0.80784314 0.54117647 0.69019608",
    "ANSIBrightCyanColor": "0.45490196 0.78431373 0.69019608",
    "ANSIBrightWhiteColor": "0.95686275 0.90196078 0.83921569",
    "BackgroundColor": "0.08627451 0.05882353 0.04705882",
    "TextColor": "0.90980392 0.83921569 0.76862745",
    "TextBoldColor": "0.90980392 0.83921569 0.76862745",
    "CursorColor": "0.90980392 0.83921569 0.76862745",
    "SelectionColor": "0.22745098 0.15686275 0.11764706"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Cacao"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Cacao.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
