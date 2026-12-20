#!/usr/bin/python3
# Terracotta Dark for macOS Terminal
# License: MIT
# Scheme author: Alexander Rossell Hayes (https://github.com/rossellhayes)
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
    "ANSIBlackColor": "0.21176471 0.16862745 0.15294118",
    "ANSIRedColor": "0.96470588 0.60000000 0.56078431",
    "ANSIGreenColor": "0.71372549 0.77647059 0.54117647",
    "ANSIYellowColor": "1.00000000 0.76470588 0.47843137",
    "ANSIBlueColor": "0.69019608 0.64313725 0.76470588",
    "ANSIMagentaColor": "0.84705882 0.63529412 0.69019608",
    "ANSICyanColor": "0.75294118 0.73725490 0.85882353",
    "ANSIWhiteColor": "0.79215686 0.73333333 0.70980392",
    "ANSIBrightBlackColor": "0.34901961 0.27843137 0.25098039",
    "ANSIBrightRedColor": "0.96470588 0.60000000 0.56078431",
    "ANSIBrightGreenColor": "0.71372549 0.77647059 0.54117647",
    "ANSIBrightYellowColor": "1.00000000 0.76470588 0.47843137",
    "ANSIBrightBlueColor": "0.69019608 0.64313725 0.76470588",
    "ANSIBrightMagentaColor": "0.84705882 0.63529412 0.69019608",
    "ANSIBrightCyanColor": "0.75294118 0.73725490 0.85882353",
    "ANSIBrightWhiteColor": "0.86274510 0.82352941 0.80784314",
    "BackgroundColor": "0.14117647 0.11372549 0.10196078",
    "TextColor": "0.72156863 0.64705882 0.61568627",
    "TextBoldColor": "0.72156863 0.64705882 0.61568627",
    "CursorColor": "0.72156863 0.64705882 0.61568627",
    "SelectionColor": "0.27843137 0.22352941 0.20000000"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Terracotta Dark"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Terracotta Dark.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
