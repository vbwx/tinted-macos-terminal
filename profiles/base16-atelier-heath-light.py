#!/usr/bin/python3
# Atelier Heath Light for macOS Terminal
# License: MIT
# Scheme author: Bram de Haan (http://atelierbramdehaan.nl)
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
    "ANSIBlackColor": "0.84705882 0.79215686 0.84705882",
    "ANSIRedColor": "0.79215686 0.25098039 0.16862745",
    "ANSIGreenColor": "0.56862745 0.54509804 0.23137255",
    "ANSIYellowColor": "0.73333333 0.54117647 0.20784314",
    "ANSIBlueColor": "0.31764706 0.41568627 0.92549020",
    "ANSIMagentaColor": "0.48235294 0.34901961 0.75294118",
    "ANSICyanColor": "0.08235294 0.57647059 0.57647059",
    "ANSIWhiteColor": "0.16078431 0.13725490 0.16078431",
    "ANSIBrightBlackColor": "0.61960784 0.56078431 0.61960784",
    "ANSIBrightRedColor": "0.79215686 0.25098039 0.16862745",
    "ANSIBrightGreenColor": "0.56862745 0.54509804 0.23137255",
    "ANSIBrightYellowColor": "0.73333333 0.54117647 0.20784314",
    "ANSIBrightBlueColor": "0.31764706 0.41568627 0.92549020",
    "ANSIBrightMagentaColor": "0.48235294 0.34901961 0.75294118",
    "ANSIBrightCyanColor": "0.08235294 0.57647059 0.57647059",
    "ANSIBrightWhiteColor": "0.10588235 0.09411765 0.10588235",
    "BackgroundColor": "0.96862745 0.95294118 0.96862745",
    "TextColor": "0.41176471 0.36470588 0.41176471",
    "TextBoldColor": "0.41176471 0.36470588 0.41176471",
    "CursorColor": "0.41176471 0.36470588 0.41176471",
    "SelectionColor": "0.67058824 0.60784314 0.67058824"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Atelier Heath Light"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Atelier Heath Light.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
