#!/usr/bin/python3
# Atelier Lakeside Light for macOS Terminal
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
    "ANSIBlackColor": "0.75686275 0.89411765 0.96470588",
    "ANSIRedColor": "0.82352941 0.17647059 0.44705882",
    "ANSIGreenColor": "0.33725490 0.54901961 0.23137255",
    "ANSIYellowColor": "0.54117647 0.54117647 0.05882353",
    "ANSIBlueColor": "0.14509804 0.49803922 0.67843137",
    "ANSIMagentaColor": "0.41960784 0.41960784 0.72156863",
    "ANSICyanColor": "0.17647059 0.56078431 0.43529412",
    "ANSIWhiteColor": "0.12156863 0.16078431 0.18039216",
    "ANSIBrightBlackColor": "0.44313725 0.58431373 0.65882353",
    "ANSIBrightRedColor": "0.82352941 0.17647059 0.44705882",
    "ANSIBrightGreenColor": "0.33725490 0.54901961 0.23137255",
    "ANSIBrightYellowColor": "0.54117647 0.54117647 0.05882353",
    "ANSIBrightBlueColor": "0.14509804 0.49803922 0.67843137",
    "ANSIBrightMagentaColor": "0.41960784 0.41960784 0.72156863",
    "ANSIBrightCyanColor": "0.17647059 0.56078431 0.43529412",
    "ANSIBrightWhiteColor": "0.08627451 0.10588235 0.11372549",
    "BackgroundColor": "0.92156863 0.97254902 1.00000000",
    "TextColor": "0.31764706 0.42745098 0.48235294",
    "TextBoldColor": "0.31764706 0.42745098 0.48235294",
    "CursorColor": "0.31764706 0.42745098 0.48235294",
    "SelectionColor": "0.49411765 0.63529412 0.70588235"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Atelier Lakeside Light"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Atelier Lakeside Light.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
