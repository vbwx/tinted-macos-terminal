#!/usr/bin/python3
# selenized-dark for macOS Terminal
# License: MIT
# Scheme author: Jan Warchol (https://github.com/jan-warchol/selenized) / adapted to base16 by ali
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
    "ANSIBlackColor": "0.09411765 0.28627451 0.33725490",
    "ANSIRedColor": "0.98039216 0.34117647 0.31372549",
    "ANSIGreenColor": "0.45882353 0.72549020 0.21960784",
    "ANSIYellowColor": "0.85882353 0.70196078 0.17647059",
    "ANSIBlueColor": "0.27450980 0.58431373 0.96862745",
    "ANSIMagentaColor": "0.68627451 0.53333333 0.92156863",
    "ANSICyanColor": "0.25490196 0.78039216 0.72549020",
    "ANSIWhiteColor": "0.79215686 0.84705882 0.85098039",
    "ANSIBrightBlackColor": "0.44705882 0.53725490 0.56078431",
    "ANSIBrightRedColor": "0.98039216 0.34117647 0.31372549",
    "ANSIBrightGreenColor": "0.45882353 0.72549020 0.21960784",
    "ANSIBrightYellowColor": "0.85882353 0.70196078 0.17647059",
    "ANSIBrightBlueColor": "0.27450980 0.58431373 0.96862745",
    "ANSIBrightMagentaColor": "0.68627451 0.53333333 0.92156863",
    "ANSIBrightCyanColor": "0.25490196 0.78039216 0.72549020",
    "ANSIBrightWhiteColor": "0.79215686 0.84705882 0.85098039",
    "BackgroundColor": "0.06274510 0.23529412 0.28235294",
    "TextColor": "0.67843137 0.73725490 0.73725490",
    "TextBoldColor": "0.67843137 0.73725490 0.73725490",
    "CursorColor": "0.67843137 0.73725490 0.73725490",
    "SelectionColor": "0.17647059 0.35686275 0.41176471"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "selenized-dark"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "selenized-dark.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
