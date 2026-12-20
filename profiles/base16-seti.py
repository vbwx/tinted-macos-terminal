#!/usr/bin/python3
# Seti UI for macOS Terminal
# License: MIT
# Scheme author: 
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
    "ANSIBlackColor": "0.15686275 0.16470588 0.16862745",
    "ANSIRedColor": "0.80392157 0.24705882 0.27058824",
    "ANSIGreenColor": "0.62352941 0.79215686 0.33725490",
    "ANSIYellowColor": "0.90196078 0.80392157 0.41176471",
    "ANSIBlueColor": "0.33333333 0.70980392 0.85882353",
    "ANSIMagentaColor": "0.62745098 0.45490196 0.76862745",
    "ANSICyanColor": "0.33333333 0.85882353 0.74509804",
    "ANSIWhiteColor": "0.93333333 0.93333333 0.93333333",
    "ANSIBrightBlackColor": "0.25490196 0.32549020 0.35686275",
    "ANSIBrightRedColor": "0.80392157 0.24705882 0.27058824",
    "ANSIBrightGreenColor": "0.62352941 0.79215686 0.33725490",
    "ANSIBrightYellowColor": "0.90196078 0.80392157 0.41176471",
    "ANSIBrightBlueColor": "0.33333333 0.70980392 0.85882353",
    "ANSIBrightMagentaColor": "0.62745098 0.45490196 0.76862745",
    "ANSIBrightCyanColor": "0.33333333 0.85882353 0.74509804",
    "ANSIBrightWhiteColor": "1.00000000 1.00000000 1.00000000",
    "BackgroundColor": "0.08235294 0.09019608 0.09411765",
    "TextColor": "0.83921569 0.83921569 0.83921569",
    "TextBoldColor": "0.83921569 0.83921569 0.83921569",
    "CursorColor": "0.83921569 0.83921569 0.83921569",
    "SelectionColor": "0.23137255 0.45882353 0.54901961"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Seti UI"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Seti UI.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
