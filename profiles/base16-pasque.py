#!/usr/bin/python3
# Pasque for macOS Terminal
# License: MIT
# Scheme author: Gabriel Fontes (https://github.com/Misterio77)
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
    "ANSIBlackColor": "0.06274510 0.01176471 0.13725490",
    "ANSIRedColor": "0.66274510 0.13333333 0.34509804",
    "ANSIGreenColor": "0.77647059 0.56862745 0.29411765",
    "ANSIYellowColor": "0.50196078 0.30588235 0.67843137",
    "ANSIBlueColor": "0.55686275 0.49019608 0.77647059",
    "ANSIMagentaColor": "0.58431373 0.23137255 0.61568627",
    "ANSICyanColor": "0.44705882 0.38823529 0.66666667",
    "ANSIWhiteColor": "0.92941176 0.91764706 0.93725490",
    "ANSIBrightBlackColor": "0.36470588 0.34117647 0.40000000",
    "ANSIBrightRedColor": "0.66274510 0.13333333 0.34509804",
    "ANSIBrightGreenColor": "0.77647059 0.56862745 0.29411765",
    "ANSIBrightYellowColor": "0.50196078 0.30588235 0.67843137",
    "ANSIBrightBlueColor": "0.55686275 0.49019608 0.77647059",
    "ANSIBrightMagentaColor": "0.58431373 0.23137255 0.61568627",
    "ANSIBrightCyanColor": "0.44705882 0.38823529 0.66666667",
    "ANSIBrightWhiteColor": "0.73333333 0.66666667 0.86666667",
    "BackgroundColor": "0.15294118 0.10980392 0.22745098",
    "TextColor": "0.87058824 0.86274510 0.87450980",
    "TextBoldColor": "0.87058824 0.86274510 0.87450980",
    "CursorColor": "0.87058824 0.86274510 0.87450980",
    "SelectionColor": "0.24313725 0.17647059 0.36078431"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Pasque"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Pasque.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
