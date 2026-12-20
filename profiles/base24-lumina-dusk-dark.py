#!/usr/bin/python3
# Lumina Dusk Dark for macOS Terminal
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
    "ANSIBlackColor": "0.12156863 0.10980392 0.16862745",
    "ANSIRedColor": "0.81568627 0.45490196 0.42352941",
    "ANSIGreenColor": "0.62745098 0.81960784 0.66274510",
    "ANSIYellowColor": "0.93725490 0.79607843 0.48235294",
    "ANSIBlueColor": "0.60784314 0.74509804 0.94901961",
    "ANSIMagentaColor": "0.75686275 0.73333333 0.94117647",
    "ANSICyanColor": "0.56470588 0.81176471 0.84313725",
    "ANSIWhiteColor": "0.69411765 0.68627451 0.73725490",
    "ANSIBrightBlackColor": "0.19607843 0.18823529 0.25098039",
    "ANSIBrightRedColor": "0.87058824 0.58431373 0.55294118",
    "ANSIBrightGreenColor": "0.72549020 0.92549020 0.76078431",
    "ANSIBrightYellowColor": "1.00000000 0.89803922 0.67843137",
    "ANSIBrightBlueColor": "0.74117647 0.84705882 1.00000000",
    "ANSIBrightMagentaColor": "0.98823529 0.78823529 0.96862745",
    "ANSIBrightCyanColor": "0.66274510 0.91372549 0.94901961",
    "ANSIBrightWhiteColor": "0.87843137 0.86274510 0.91764706",
    "BackgroundColor": "0.10196078 0.09411765 0.14509804",
    "TextColor": "0.87843137 0.86274510 0.91764706",
    "TextBoldColor": "0.87843137 0.86274510 0.91764706",
    "CursorColor": "0.87843137 0.86274510 0.91764706",
    "SelectionColor": "0.15686275 0.14901961 0.20784314"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Lumina Dusk Dark"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Lumina Dusk Dark.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
