#!/usr/bin/python3
# Spaceduck for macOS Terminal
# License: MIT
# Scheme author: Guillermo Rodriguez (https://github.com/pineapplegiant), packaged by Gabriel Fontes (https://github.com/Misterio77)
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
    "ANSIBlackColor": "0.10588235 0.10980392 0.21176471",
    "ANSIRedColor": "0.89019608 0.20392157 0.00000000",
    "ANSIGreenColor": "0.36078431 0.80000000 0.58823529",
    "ANSIYellowColor": "0.94901961 0.80784314 0.00000000",
    "ANSIBlueColor": "0.47843137 0.36078431 0.80000000",
    "ANSIMagentaColor": "0.70196078 0.63137255 0.90196078",
    "ANSICyanColor": "0.00000000 0.63921569 0.80000000",
    "ANSIWhiteColor": "0.75686275 0.76470588 0.80000000",
    "ANSIBrightBlackColor": "0.40784314 0.43529412 0.60392157",
    "ANSIBrightRedColor": "0.89019608 0.20392157 0.00000000",
    "ANSIBrightGreenColor": "0.36078431 0.80000000 0.58823529",
    "ANSIBrightYellowColor": "0.94901961 0.80784314 0.00000000",
    "ANSIBrightBlueColor": "0.47843137 0.36078431 0.80000000",
    "ANSIBrightMagentaColor": "0.70196078 0.63137255 0.90196078",
    "ANSIBrightCyanColor": "0.00000000 0.63921569 0.80000000",
    "ANSIBrightWhiteColor": "1.00000000 1.00000000 1.00000000",
    "BackgroundColor": "0.08627451 0.09019608 0.17647059",
    "TextColor": "0.92549020 0.94117647 0.75686275",
    "TextBoldColor": "0.92549020 0.94117647 0.75686275",
    "CursorColor": "0.92549020 0.94117647 0.75686275",
    "SelectionColor": "0.18823529 0.21176471 0.37254902"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Spaceduck"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Spaceduck.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
