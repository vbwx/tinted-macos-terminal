#!/usr/bin/python3
# Lumina Lagoon Dark for macOS Terminal
# License: MIT
# Scheme author: Razik Ikhlef (https://github.com/RazikSF)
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
    "ANSIBlackColor": "0.01568627 0.18039216 0.21176471",
    "ANSIRedColor": "0.82745098 0.44705882 0.41568627",
    "ANSIGreenColor": "0.62352941 0.83137255 0.66274510",
    "ANSIYellowColor": "0.90588235 0.81176471 0.58039216",
    "ANSIBlueColor": "0.55686275 0.76470588 0.97647059",
    "ANSIMagentaColor": "0.78431373 0.72941176 0.96470588",
    "ANSICyanColor": "0.35294118 0.82745098 0.83921569",
    "ANSIWhiteColor": "0.61568627 0.71372549 0.73725490",
    "ANSIBrightBlackColor": "0.10980392 0.26274510 0.29411765",
    "ANSIBrightRedColor": "0.87843137 0.57647059 0.54901961",
    "ANSIBrightGreenColor": "0.72156863 0.93725490 0.76078431",
    "ANSIBrightYellowColor": "1.00000000 0.90196078 0.65490196",
    "ANSIBrightBlueColor": "0.72941176 0.86274510 1.00000000",
    "ANSIBrightMagentaColor": "1.00000000 0.79215686 0.97647059",
    "ANSIBrightCyanColor": "0.62352941 0.90196078 0.90980392",
    "ANSIBrightWhiteColor": "0.84313725 0.90196078 0.90588235",
    "BackgroundColor": "0.01568627 0.16078431 0.18823529",
    "TextColor": "0.84313725 0.90196078 0.90588235",
    "TextBoldColor": "0.84313725 0.90196078 0.90588235",
    "CursorColor": "0.84313725 0.90196078 0.90588235",
    "SelectionColor": "0.06274510 0.22352941 0.25490196"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Lumina Lagoon Dark"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Lumina Lagoon Dark.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
