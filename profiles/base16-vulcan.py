#!/usr/bin/python3
# vulcan for macOS Terminal
# License: MIT
# Scheme author: Andrey Varfolomeev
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
    "ANSIBlackColor": "0.07058824 0.13725490 0.22352941",
    "ANSIRedColor": "0.50588235 0.52156863 0.56862745",
    "ANSIGreenColor": "0.59215686 0.49019608 0.48627451",
    "ANSIYellowColor": "0.67843137 0.70588235 0.72549020",
    "ANSIBlueColor": "0.59215686 0.49019608 0.48627451",
    "ANSIMagentaColor": "0.56862745 0.59607843 0.63921569",
    "ANSICyanColor": "0.59215686 0.49019608 0.48627451",
    "ANSIWhiteColor": "0.20000000 0.19607843 0.21960784",
    "ANSIBrightBlackColor": "0.47843137 0.34117647 0.34901961",
    "ANSIBrightRedColor": "0.50588235 0.52156863 0.56862745",
    "ANSIBrightGreenColor": "0.59215686 0.49019608 0.48627451",
    "ANSIBrightYellowColor": "0.67843137 0.70588235 0.72549020",
    "ANSIBrightBlueColor": "0.59215686 0.49019608 0.48627451",
    "ANSIBrightMagentaColor": "0.56862745 0.59607843 0.63921569",
    "ANSIBrightCyanColor": "0.59215686 0.49019608 0.48627451",
    "ANSIBrightWhiteColor": "0.12941176 0.30196078 0.40784314",
    "BackgroundColor": "0.01568627 0.08235294 0.13725490",
    "TextColor": "0.35686275 0.46666667 0.54901961",
    "TextBoldColor": "0.35686275 0.46666667 0.54901961",
    "CursorColor": "0.35686275 0.46666667 0.54901961",
    "SelectionColor": "0.00000000 0.20784314 0.32156863"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "vulcan"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "vulcan.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
