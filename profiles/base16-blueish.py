#!/usr/bin/python3
# Blueish for macOS Terminal
# License: MIT
# Scheme author: Ben Mayoras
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
    "ANSIBlackColor": "0.14117647 0.23529412 0.32941176",
    "ANSIRedColor": "0.29803922 0.89803922 0.52941176",
    "ANSIGreenColor": "0.76470588 0.90980392 0.55294118",
    "ANSIYellowColor": "0.96470588 0.80392157 0.36078431",
    "ANSIBlueColor": "0.50980392 0.66666667 1.00000000",
    "ANSIMagentaColor": "1.00000000 0.51764706 0.86666667",
    "ANSICyanColor": "0.37254902 0.81960784 1.00000000",
    "ANSIWhiteColor": "0.86666667 0.91764706 0.96470588",
    "ANSIBrightBlackColor": "0.38039216 0.42745098 0.47058824",
    "ANSIBrightRedColor": "0.29803922 0.89803922 0.52941176",
    "ANSIBrightGreenColor": "0.76470588 0.90980392 0.55294118",
    "ANSIBrightYellowColor": "0.96470588 0.80392157 0.36078431",
    "ANSIBrightBlueColor": "0.50980392 0.66666667 1.00000000",
    "ANSIBrightMagentaColor": "1.00000000 0.51764706 0.86666667",
    "ANSIBrightCyanColor": "0.37254902 0.81960784 1.00000000",
    "ANSIBrightWhiteColor": "0.56078431 0.59607843 0.62745098",
    "BackgroundColor": "0.09411765 0.14117647 0.18823529",
    "TextColor": "0.78431373 0.88235294 0.97254902",
    "TextBoldColor": "0.78431373 0.88235294 0.97254902",
    "CursorColor": "0.78431373 0.88235294 0.97254902",
    "SelectionColor": "0.27450980 0.16078431 0.03921569"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Blueish"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Blueish.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
