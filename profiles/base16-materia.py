#!/usr/bin/python3
# Materia for macOS Terminal
# License: MIT
# Scheme author: Defman21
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
    "ANSIBlackColor": "0.17254902 0.22352941 0.24705882",
    "ANSIRedColor": "0.92549020 0.37254902 0.40392157",
    "ANSIGreenColor": "0.54509804 0.83921569 0.28627451",
    "ANSIYellowColor": "1.00000000 0.80000000 0.00000000",
    "ANSIBlueColor": "0.53725490 0.86666667 1.00000000",
    "ANSIMagentaColor": "0.50980392 0.66666667 1.00000000",
    "ANSICyanColor": "0.50196078 0.79607843 0.76862745",
    "ANSIWhiteColor": "0.83529412 0.85882353 0.89803922",
    "ANSIBrightBlackColor": "0.43921569 0.47058824 0.50196078",
    "ANSIBrightRedColor": "0.92549020 0.37254902 0.40392157",
    "ANSIBrightGreenColor": "0.54509804 0.83921569 0.28627451",
    "ANSIBrightYellowColor": "1.00000000 0.80000000 0.00000000",
    "ANSIBrightBlueColor": "0.53725490 0.86666667 1.00000000",
    "ANSIBrightMagentaColor": "0.50980392 0.66666667 1.00000000",
    "ANSIBrightCyanColor": "0.50196078 0.79607843 0.76862745",
    "ANSIBrightWhiteColor": "1.00000000 1.00000000 1.00000000",
    "BackgroundColor": "0.14901961 0.19607843 0.21960784",
    "TextColor": "0.80392157 0.82745098 0.87058824",
    "TextBoldColor": "0.80392157 0.82745098 0.87058824",
    "CursorColor": "0.80392157 0.82745098 0.87058824",
    "SelectionColor": "0.21568627 0.27843137 0.30980392"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Materia"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Materia.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
