#!/usr/bin/python3
# Lumina Ember Light for macOS Terminal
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
    "ANSIBlackColor": "0.95686275 0.92941176 0.87450980",
    "ANSIRedColor": "0.50588235 0.11372549 0.11372549",
    "ANSIGreenColor": "0.26274510 0.45098039 0.16078431",
    "ANSIYellowColor": "0.62745098 0.38039216 0.08627451",
    "ANSIBlueColor": "0.14509804 0.41960784 0.60000000",
    "ANSIMagentaColor": "0.39607843 0.34901961 0.63137255",
    "ANSICyanColor": "0.00000000 0.44705882 0.52156863",
    "ANSIWhiteColor": "0.30196078 0.27843137 0.23529412",
    "ANSIBrightBlackColor": "0.84705882 0.81960784 0.76862745",
    "ANSIBrightRedColor": "0.36078431 0.11372549 0.10588235",
    "ANSIBrightGreenColor": "0.20784314 0.36470588 0.12549020",
    "ANSIBrightYellowColor": "0.52941176 0.30588235 0.00392157",
    "ANSIBrightBlueColor": "0.00000000 0.34117647 0.52156863",
    "ANSIBrightMagentaColor": "0.47058824 0.21568627 0.38823529",
    "ANSIBrightCyanColor": "0.00000000 0.36078431 0.42352941",
    "ANSIBrightWhiteColor": "0.21568627 0.16862745 0.11764706",
    "BackgroundColor": "0.97647059 0.95686275 0.91764706",
    "TextColor": "0.21568627 0.16862745 0.11764706",
    "TextBoldColor": "0.21568627 0.16862745 0.11764706",
    "CursorColor": "0.21568627 0.16862745 0.11764706",
    "SelectionColor": "0.91372549 0.88627451 0.83137255"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Lumina Ember Light"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Lumina Ember Light.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
