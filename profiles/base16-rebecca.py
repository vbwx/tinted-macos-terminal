#!/usr/bin/python3
# Rebecca for macOS Terminal
# License: MIT
# Scheme author: Victor Borja (http://github.com/vic) based on Rebecca Theme (http://github.com/vic/rebecca-theme)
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
    "ANSIBlackColor": "0.40000000 0.20000000 0.60000000",
    "ANSIRedColor": "0.62745098 0.62745098 0.77254902",
    "ANSIGreenColor": "0.42745098 0.99607843 0.87450980",
    "ANSIYellowColor": "0.68235294 0.50588235 1.00000000",
    "ANSIBlueColor": "0.17647059 0.87843137 0.65490196",
    "ANSIMagentaColor": "0.47843137 0.64705882 1.00000000",
    "ANSICyanColor": "0.55686275 0.68235294 0.87843137",
    "ANSIWhiteColor": "0.80000000 0.80000000 1.00000000",
    "ANSIBrightBlackColor": "0.40000000 0.40000000 0.60000000",
    "ANSIBrightRedColor": "0.62745098 0.62745098 0.77254902",
    "ANSIBrightGreenColor": "0.42745098 0.99607843 0.87450980",
    "ANSIBrightYellowColor": "0.68235294 0.50588235 1.00000000",
    "ANSIBrightBlueColor": "0.17647059 0.87843137 0.65490196",
    "ANSIBrightMagentaColor": "0.47843137 0.64705882 1.00000000",
    "ANSIBrightCyanColor": "0.55686275 0.68235294 0.87843137",
    "ANSIBrightWhiteColor": "0.32549020 0.28627451 0.36470588",
    "BackgroundColor": "0.16078431 0.16470588 0.26666667",
    "TextColor": "0.94509804 0.93725490 0.97254902",
    "TextBoldColor": "0.94509804 0.93725490 0.97254902",
    "CursorColor": "0.94509804 0.93725490 0.97254902",
    "SelectionColor": "0.21960784 0.22745098 0.38431373"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Rebecca"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Rebecca.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
