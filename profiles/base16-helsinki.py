#!/usr/bin/python3
# Helsinki for macOS Terminal
# License: MIT
# Scheme author: xscriptor (https://github.com/xscriptor)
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
    "ANSIBlackColor": "0.92941176 0.93333333 0.94509804",
    "ANSIRedColor": "0.12156863 0.66666667 0.61960784",
    "ANSIGreenColor": "0.45098039 0.23921569 0.60392157",
    "ANSIYellowColor": "0.18039216 0.43921569 0.67843137",
    "ANSIBlueColor": "0.70980392 0.35294118 0.05882353",
    "ANSIMagentaColor": "0.24313725 0.61568627 0.12941176",
    "ANSICyanColor": "0.74117647 0.29803922 0.23921569",
    "ANSIWhiteColor": "0.23137255 0.21176471 0.17647059",
    "ANSIBrightBlackColor": "0.69019608 0.66274510 0.60000000",
    "ANSIBrightRedColor": "0.12156863 0.66666667 0.61960784",
    "ANSIBrightGreenColor": "0.45098039 0.23921569 0.60392157",
    "ANSIBrightYellowColor": "0.18039216 0.43921569 0.67843137",
    "ANSIBrightBlueColor": "0.70980392 0.35294118 0.05882353",
    "ANSIBrightMagentaColor": "0.24313725 0.61568627 0.12941176",
    "ANSIBrightCyanColor": "0.74117647 0.29803922 0.23921569",
    "ANSIBrightWhiteColor": "0.00000000 0.00000000 0.00000000",
    "BackgroundColor": "0.97254902 0.98039216 0.99607843",
    "TextColor": "0.32941176 0.30196078 0.25098039",
    "TextBoldColor": "0.32941176 0.30196078 0.25098039",
    "CursorColor": "0.32941176 0.30196078 0.25098039",
    "SelectionColor": "0.89411765 0.89803922 0.90588235"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Helsinki"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Helsinki.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
