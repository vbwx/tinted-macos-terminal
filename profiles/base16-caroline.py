#!/usr/bin/python3
# caroline for macOS Terminal
# License: MIT
# Scheme author: ed (https://codeberg.org/ed)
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
    "ANSIBlackColor": "0.22745098 0.14117647 0.14509804",
    "ANSIRedColor": "0.76078431 0.30980392 0.34117647",
    "ANSIGreenColor": "0.50196078 0.42352941 0.38039216",
    "ANSIYellowColor": "0.94901961 0.50588235 0.44313725",
    "ANSIBlueColor": "0.40784314 0.29803922 0.34901961",
    "ANSIMagentaColor": "0.65098039 0.21176471 0.31372549",
    "ANSICyanColor": "0.41960784 0.39607843 0.40000000",
    "ANSIWhiteColor": "0.77254902 0.55294118 0.48235294",
    "ANSIBrightBlackColor": "0.42745098 0.27843137 0.27058824",
    "ANSIBrightRedColor": "0.76078431 0.30980392 0.34117647",
    "ANSIBrightGreenColor": "0.50196078 0.42352941 0.38039216",
    "ANSIBrightYellowColor": "0.94901961 0.50588235 0.44313725",
    "ANSIBrightBlueColor": "0.40784314 0.29803922 0.34901961",
    "ANSIBrightMagentaColor": "0.65098039 0.21176471 0.31372549",
    "ANSIBrightCyanColor": "0.41960784 0.39607843 0.40000000",
    "ANSIBrightWhiteColor": "0.89019608 0.65098039 0.54901961",
    "BackgroundColor": "0.10980392 0.07058824 0.07450980",
    "TextColor": "0.65882353 0.45882353 0.41176471",
    "TextBoldColor": "0.65882353 0.45882353 0.41176471",
    "CursorColor": "0.65882353 0.45882353 0.41176471",
    "SelectionColor": "0.33725490 0.21960784 0.21568627"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "caroline"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "caroline.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
