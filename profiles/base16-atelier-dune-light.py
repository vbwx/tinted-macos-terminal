#!/usr/bin/python3
# Atelier Dune Light for macOS Terminal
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
    "ANSIBlackColor": "0.90980392 0.89411765 0.81176471",
    "ANSIRedColor": "0.84313725 0.21568627 0.21568627",
    "ANSIGreenColor": "0.37647059 0.67450980 0.22352941",
    "ANSIYellowColor": "0.68235294 0.58431373 0.07450980",
    "ANSIBlueColor": "0.40000000 0.51764706 0.88235294",
    "ANSIMagentaColor": "0.72156863 0.32941176 0.83137255",
    "ANSICyanColor": "0.12156863 0.67843137 0.51372549",
    "ANSIWhiteColor": "0.16078431 0.15686275 0.14117647",
    "ANSIBrightBlackColor": "0.60000000 0.58431373 0.50196078",
    "ANSIBrightRedColor": "0.84313725 0.21568627 0.21568627",
    "ANSIBrightGreenColor": "0.37647059 0.67450980 0.22352941",
    "ANSIBrightYellowColor": "0.68235294 0.58431373 0.07450980",
    "ANSIBrightBlueColor": "0.40000000 0.51764706 0.88235294",
    "ANSIBrightMagentaColor": "0.72156863 0.32941176 0.83137255",
    "ANSIBrightCyanColor": "0.12156863 0.67843137 0.51372549",
    "ANSIBrightWhiteColor": "0.12549020 0.12549020 0.11372549",
    "BackgroundColor": "0.99607843 0.98431373 0.92549020",
    "TextColor": "0.43137255 0.41960784 0.36862745",
    "TextBoldColor": "0.43137255 0.41960784 0.36862745",
    "CursorColor": "0.43137255 0.41960784 0.36862745",
    "SelectionColor": "0.65098039 0.63529412 0.54901961"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Atelier Dune Light"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Atelier Dune Light.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
