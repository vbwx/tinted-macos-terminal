#!/usr/bin/python3
# Atelier Estuary Light for macOS Terminal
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
    "ANSIBlackColor": "0.90588235 0.90196078 0.87450980",
    "ANSIRedColor": "0.72941176 0.38431373 0.21176471",
    "ANSIGreenColor": "0.49019608 0.59215686 0.14901961",
    "ANSIYellowColor": "0.64705882 0.59607843 0.05098039",
    "ANSIBlueColor": "0.21176471 0.63137255 0.40000000",
    "ANSIMagentaColor": "0.37254902 0.56862745 0.50980392",
    "ANSICyanColor": "0.35686275 0.61568627 0.28235294",
    "ANSIWhiteColor": "0.18823529 0.18431373 0.15294118",
    "ANSIBrightBlackColor": "0.52941176 0.52156863 0.45098039",
    "ANSIBrightRedColor": "0.72941176 0.38431373 0.21176471",
    "ANSIBrightGreenColor": "0.49019608 0.59215686 0.14901961",
    "ANSIBrightYellowColor": "0.64705882 0.59607843 0.05098039",
    "ANSIBrightBlueColor": "0.21176471 0.63137255 0.40000000",
    "ANSIBrightMagentaColor": "0.37254902 0.56862745 0.50980392",
    "ANSIBrightCyanColor": "0.35686275 0.61568627 0.28235294",
    "ANSIBrightWhiteColor": "0.13333333 0.13333333 0.10588235",
    "BackgroundColor": "0.95686275 0.95294118 0.92549020",
    "TextColor": "0.37254902 0.36862745 0.30588235",
    "TextBoldColor": "0.37254902 0.36862745 0.30588235",
    "CursorColor": "0.37254902 0.36862745 0.30588235",
    "SelectionColor": "0.57254902 0.56862745 0.50588235"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Atelier Estuary Light"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Atelier Estuary Light.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
