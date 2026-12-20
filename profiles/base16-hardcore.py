#!/usr/bin/python3
# Hardcore for macOS Terminal
# License: MIT
# Scheme author: Chris Caller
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
    "ANSIBlackColor": "0.18823529 0.18823529 0.18823529",
    "ANSIRedColor": "0.97647059 0.14901961 0.44705882",
    "ANSIGreenColor": "0.65098039 0.88627451 0.18039216",
    "ANSIYellowColor": "0.90196078 0.85882353 0.45490196",
    "ANSIBlueColor": "0.40000000 0.85098039 0.93725490",
    "ANSIMagentaColor": "0.61960784 0.43529412 0.99607843",
    "ANSICyanColor": "0.43921569 0.51372549 0.52941176",
    "ANSIWhiteColor": "0.89803922 0.89803922 0.89803922",
    "ANSIBrightBlackColor": "0.29019608 0.29019608 0.29019608",
    "ANSIBrightRedColor": "0.97647059 0.14901961 0.44705882",
    "ANSIBrightGreenColor": "0.65098039 0.88627451 0.18039216",
    "ANSIBrightYellowColor": "0.90196078 0.85882353 0.45490196",
    "ANSIBrightBlueColor": "0.40000000 0.85098039 0.93725490",
    "ANSIBrightMagentaColor": "0.61960784 0.43529412 0.99607843",
    "ANSIBrightCyanColor": "0.43921569 0.51372549 0.52941176",
    "ANSIBrightWhiteColor": "1.00000000 1.00000000 1.00000000",
    "BackgroundColor": "0.12941176 0.12941176 0.12941176",
    "TextColor": "0.80392157 0.80392157 0.80392157",
    "TextBoldColor": "0.80392157 0.80392157 0.80392157",
    "CursorColor": "0.80392157 0.80392157 0.80392157",
    "SelectionColor": "0.20784314 0.20784314 0.20784314"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Hardcore"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Hardcore.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
