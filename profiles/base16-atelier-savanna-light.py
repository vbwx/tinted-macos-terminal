#!/usr/bin/python3
# Atelier Savanna Light for macOS Terminal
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
    "ANSIBlackColor": "0.87450980 0.90588235 0.88627451",
    "ANSIRedColor": "0.69411765 0.38039216 0.22352941",
    "ANSIGreenColor": "0.28235294 0.60000000 0.38823529",
    "ANSIYellowColor": "0.62745098 0.49411765 0.23137255",
    "ANSIBlueColor": "0.27843137 0.54901961 0.56470588",
    "ANSIMagentaColor": "0.33333333 0.52156863 0.60784314",
    "ANSICyanColor": "0.10980392 0.60392157 0.62745098",
    "ANSIWhiteColor": "0.13725490 0.16470588 0.14509804",
    "ANSIBrightBlackColor": "0.47058824 0.52941176 0.49019608",
    "ANSIBrightRedColor": "0.69411765 0.38039216 0.22352941",
    "ANSIBrightGreenColor": "0.28235294 0.60000000 0.38823529",
    "ANSIBrightYellowColor": "0.62745098 0.49411765 0.23137255",
    "ANSIBrightBlueColor": "0.27843137 0.54901961 0.56470588",
    "ANSIBrightMagentaColor": "0.33333333 0.52156863 0.60784314",
    "ANSIBrightCyanColor": "0.10980392 0.60392157 0.62745098",
    "ANSIBrightWhiteColor": "0.09019608 0.10980392 0.09803922",
    "BackgroundColor": "0.92549020 0.95686275 0.93333333",
    "TextColor": "0.32156863 0.37647059 0.34117647",
    "TextBoldColor": "0.32156863 0.37647059 0.34117647",
    "CursorColor": "0.32156863 0.37647059 0.34117647",
    "SelectionColor": "0.52941176 0.57254902 0.54117647"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Atelier Savanna Light"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Atelier Savanna Light.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
