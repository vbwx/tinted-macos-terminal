#!/usr/bin/python3
# Penumbra Dark for macOS Terminal
# License: MIT
# Scheme author: Neal McKee (https://github.com/nealmckee/penumbra)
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
    "ANSIBlackColor": "0.21960784 0.22745098 0.23921569",
    "ANSIRedColor": "0.72941176 0.38039216 0.41568627",
    "ANSIGreenColor": "0.30980392 0.56862745 0.34509804",
    "ANSIYellowColor": "0.58039216 0.54117647 0.11372549",
    "ANSIBlueColor": "0.00000000 0.50588235 0.70588235",
    "ANSIMagentaColor": "0.44313725 0.46274510 0.68235294",
    "ANSICyanColor": "0.00000000 0.53725490 0.52549020",
    "ANSIWhiteColor": "0.70588235 0.69411765 0.67843137",
    "ANSIBrightBlackColor": "0.36862745 0.37647059 0.38823529",
    "ANSIBrightRedColor": "0.72941176 0.38039216 0.41568627",
    "ANSIBrightGreenColor": "0.30980392 0.56862745 0.34509804",
    "ANSIBrightYellowColor": "0.58039216 0.54117647 0.11372549",
    "ANSIBrightBlueColor": "0.00000000 0.50588235 0.70588235",
    "ANSIBrightMagentaColor": "0.61176471 0.40392157 0.63137255",
    "ANSIBrightCyanColor": "0.00000000 0.53725490 0.52549020",
    "ANSIBrightWhiteColor": "0.93725490 0.90980392 0.86666667",
    "BackgroundColor": "0.17254902 0.18039216 0.19215686",
    "TextColor": "0.54509804 0.54509804 0.54509804",
    "TextBoldColor": "0.54509804 0.54509804 0.54509804",
    "CursorColor": "0.54509804 0.54509804 0.54509804",
    "SelectionColor": "0.28235294 0.29019608 0.30196078"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Penumbra Dark"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Penumbra Dark.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
