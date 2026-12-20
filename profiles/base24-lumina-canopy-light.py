#!/usr/bin/python3
# Lumina Canopy Light for macOS Terminal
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
    "ANSIBlackColor": "0.91372549 0.95294118 0.90196078",
    "ANSIRedColor": "0.52549020 0.04705882 0.17254902",
    "ANSIGreenColor": "0.20000000 0.45882353 0.27058824",
    "ANSIYellowColor": "0.56470588 0.34117647 0.01960784",
    "ANSIBlueColor": "0.01568627 0.41568627 0.65490196",
    "ANSIMagentaColor": "0.39607843 0.34901961 0.61960784",
    "ANSICyanColor": "0.00000000 0.44313725 0.51764706",
    "ANSIWhiteColor": "0.25882353 0.29411765 0.24705882",
    "ANSIBrightBlackColor": "0.80392157 0.84313725 0.79607843",
    "ANSIBrightRedColor": "0.35686275 0.11372549 0.14901961",
    "ANSIBrightGreenColor": "0.12549020 0.37647059 0.20000000",
    "ANSIBrightYellowColor": "0.46274510 0.27450980 0.00000000",
    "ANSIBrightBlueColor": "0.05490196 0.33725490 0.52549020",
    "ANSIBrightMagentaColor": "0.43921569 0.22352941 0.42352941",
    "ANSIBrightCyanColor": "0.00000000 0.35686275 0.41960784",
    "ANSIBrightWhiteColor": "0.11764706 0.20000000 0.13725490",
    "BackgroundColor": "0.94509804 0.97647059 0.93725490",
    "TextColor": "0.11764706 0.20000000 0.13725490",
    "TextBoldColor": "0.11764706 0.20000000 0.13725490",
    "CursorColor": "0.11764706 0.20000000 0.13725490",
    "SelectionColor": "0.86666667 0.90980392 0.85882353"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Lumina Canopy Light"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Lumina Canopy Light.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
