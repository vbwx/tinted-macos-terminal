#!/usr/bin/python3
# Lumina Cherenkov Light for macOS Terminal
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
    "ANSIBlackColor": "0.92941176 0.94509804 0.98431373",
    "ANSIRedColor": "0.63921569 0.13333333 0.14117647",
    "ANSIGreenColor": "0.13333333 0.47843137 0.24313725",
    "ANSIYellowColor": "0.63921569 0.37254902 0.00000000",
    "ANSIBlueColor": "0.03921569 0.30980392 0.80000000",
    "ANSIMagentaColor": "0.47058824 0.28627451 0.75686275",
    "ANSICyanColor": "0.03137255 0.44313725 0.50588235",
    "ANSIWhiteColor": "0.26666667 0.28235294 0.30980392",
    "ANSIBrightBlackColor": "0.81960784 0.83529412 0.87450980",
    "ANSIBrightRedColor": "0.47450980 0.15686275 0.14509804",
    "ANSIBrightGreenColor": "0.02745098 0.39607843 0.17254902",
    "ANSIBrightYellowColor": "0.52941176 0.30588235 0.00000000",
    "ANSIBrightBlueColor": "0.11372549 0.26666667 0.56078431",
    "ANSIBrightMagentaColor": "0.47450980 0.20392157 0.45490196",
    "ANSIBrightCyanColor": "0.00000000 0.36078431 0.41176471",
    "ANSIBrightWhiteColor": "0.12156863 0.18039216 0.32549020",
    "BackgroundColor": "0.96078431 0.97254902 1.00000000",
    "TextColor": "0.12156863 0.18039216 0.32549020",
    "TextBoldColor": "0.12156863 0.18039216 0.32549020",
    "CursorColor": "0.12156863 0.18039216 0.32549020",
    "SelectionColor": "0.88627451 0.90196078 0.93725490"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Lumina Cherenkov Light"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Lumina Cherenkov Light.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
