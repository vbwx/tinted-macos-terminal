#!/usr/bin/python3
# Lumina Rayleigh Light for macOS Terminal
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
    "ANSIBlackColor": "0.89019608 0.94901961 0.98431373",
    "ANSIRedColor": "0.58039216 0.09019608 0.10588235",
    "ANSIGreenColor": "0.11764706 0.46666667 0.23137255",
    "ANSIYellowColor": "0.63921569 0.37254902 0.00000000",
    "ANSIBlueColor": "0.00392157 0.37647059 0.65490196",
    "ANSIMagentaColor": "0.44705882 0.26666667 0.66274510",
    "ANSICyanColor": "0.01960784 0.38431373 0.44313725",
    "ANSIWhiteColor": "0.23921569 0.29019608 0.32156863",
    "ANSIBrightBlackColor": "0.78431373 0.83921569 0.87450980",
    "ANSIBrightRedColor": "0.42352941 0.12156863 0.11372549",
    "ANSIBrightGreenColor": "0.00392157 0.38431373 0.16470588",
    "ANSIBrightYellowColor": "0.52941176 0.30588235 0.00000000",
    "ANSIBrightBlueColor": "0.00000000 0.29803922 0.52941176",
    "ANSIBrightMagentaColor": "0.46274510 0.19215686 0.44313725",
    "ANSIBrightCyanColor": "0.00000000 0.30196078 0.34901961",
    "ANSIBrightWhiteColor": "0.11372549 0.18431373 0.27843137",
    "BackgroundColor": "0.92941176 0.97254902 1.00000000",
    "TextColor": "0.11372549 0.18431373 0.27843137",
    "TextBoldColor": "0.11372549 0.18431373 0.27843137",
    "CursorColor": "0.11372549 0.18431373 0.27843137",
    "SelectionColor": "0.84705882 0.90196078 0.94117647"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Lumina Rayleigh Light"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Lumina Rayleigh Light.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
