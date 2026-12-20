#!/usr/bin/python3
# Atelier Cave Light for macOS Terminal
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
    "ANSIBlackColor": "0.88627451 0.87450980 0.90588235",
    "ANSIRedColor": "0.74509804 0.27450980 0.47058824",
    "ANSIGreenColor": "0.16470588 0.57254902 0.57254902",
    "ANSIYellowColor": "0.62745098 0.43137255 0.23137255",
    "ANSIBlueColor": "0.34117647 0.42745098 0.85882353",
    "ANSIMagentaColor": "0.58431373 0.35294118 0.90588235",
    "ANSICyanColor": "0.22352941 0.54509804 0.77647059",
    "ANSIWhiteColor": "0.14901961 0.13725490 0.16470588",
    "ANSIBrightBlackColor": "0.49411765 0.47058824 0.52941176",
    "ANSIBrightRedColor": "0.74509804 0.27450980 0.47058824",
    "ANSIBrightGreenColor": "0.16470588 0.57254902 0.57254902",
    "ANSIBrightYellowColor": "0.62745098 0.43137255 0.23137255",
    "ANSIBrightBlueColor": "0.34117647 0.42745098 0.85882353",
    "ANSIBrightMagentaColor": "0.58431373 0.35294118 0.90588235",
    "ANSIBrightCyanColor": "0.22352941 0.54509804 0.77647059",
    "ANSIBrightWhiteColor": "0.09803922 0.09019608 0.10980392",
    "BackgroundColor": "0.93725490 0.92549020 0.95686275",
    "TextColor": "0.34509804 0.32156863 0.37647059",
    "TextBoldColor": "0.34509804 0.32156863 0.37647059",
    "CursorColor": "0.34509804 0.32156863 0.37647059",
    "SelectionColor": "0.54509804 0.52941176 0.57254902"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Atelier Cave Light"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Atelier Cave Light.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
