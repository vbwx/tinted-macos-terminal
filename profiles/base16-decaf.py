#!/usr/bin/python3
# Decaf for macOS Terminal
# License: MIT
# Scheme author: Alex Mirrington (https://github.com/alexmirrington)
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
    "ANSIBlackColor": "0.22352941 0.22352941 0.22352941",
    "ANSIRedColor": "1.00000000 0.49803922 0.48235294",
    "ANSIGreenColor": "0.74509804 0.85490196 0.47058824",
    "ANSIYellowColor": "1.00000000 0.83921569 0.48627451",
    "ANSIBlueColor": "0.56470588 0.74509804 0.88235294",
    "ANSIMagentaColor": "0.93725490 0.70196078 0.96862745",
    "ANSICyanColor": "0.74509804 0.83921569 1.00000000",
    "ANSIWhiteColor": "0.87843137 0.87843137 0.87843137",
    "ANSIBrightBlackColor": "0.46666667 0.46666667 0.46666667",
    "ANSIBrightRedColor": "1.00000000 0.49803922 0.48235294",
    "ANSIBrightGreenColor": "0.74509804 0.85490196 0.47058824",
    "ANSIBrightYellowColor": "1.00000000 0.83921569 0.48627451",
    "ANSIBrightBlueColor": "0.56470588 0.74509804 0.88235294",
    "ANSIBrightMagentaColor": "0.93725490 0.70196078 0.96862745",
    "ANSIBrightCyanColor": "0.74509804 0.83921569 1.00000000",
    "ANSIBrightWhiteColor": "1.00000000 1.00000000 1.00000000",
    "BackgroundColor": "0.17647059 0.17647059 0.17647059",
    "TextColor": "0.80000000 0.80000000 0.80000000",
    "TextBoldColor": "0.80000000 0.80000000 0.80000000",
    "CursorColor": "0.80000000 0.80000000 0.80000000",
    "SelectionColor": "0.31764706 0.31764706 0.31764706"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Decaf"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Decaf.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
