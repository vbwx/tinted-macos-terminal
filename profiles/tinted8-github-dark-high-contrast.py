#!/usr/bin/python3
# Github Dark High Contrast for macOS Terminal
# License: MIT
# Scheme author: Tinted Theming (https://github.com/tinted-theming)
# Scheme system: tinted8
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
profile_path = os.path.normpath(path + ("/../custom_profiles" if len(sys.argv) > 1 else "") + "/tinted8")
os.makedirs(profile_path, exist_ok=True)

colors = {
    "ANSIBlackColor": "0.18431373 0.21568629 0.25882354",
    "ANSIRedColor": "1.00000000 0.58039218 0.57254905",
    "ANSIGreenColor": "0.15686275 0.84313732 0.31764707",
    "ANSIYellowColor": "0.94117653 0.71764708 0.18431373",
    "ANSIBlueColor": "0.44313729 0.71764708 1.00000000",
    "ANSIMagentaColor": "0.79607850 0.61960787 1.00000000",
    "ANSICyanColor": "0.22352943 0.77254909 0.81176478",
    "ANSIWhiteColor": "0.94117653 0.96470594 0.98823535",
    "ANSIBrightBlackColor": "0.39607847 0.42352945 0.46274513",
    "ANSIBrightRedColor": "1.00000000 0.69411767 0.68627453",
    "ANSIBrightGreenColor": "0.29019609 0.88235301 0.40784317",
    "ANSIBrightYellowColor": "0.96862751 0.78431380 0.26274511",
    "ANSIBrightBlueColor": "0.56862748 0.79607850 1.00000000",
    "ANSIBrightMagentaColor": "0.85882360 0.71764708 1.00000000",
    "ANSIBrightCyanColor": "0.33725491 0.83137262 0.86666673",
    "ANSIBrightWhiteColor": "1.00000000 1.00000000 1.00000000",
    "BackgroundColor": "  ",
    "TextColor": "  ",
    "TextBoldColor": "  ",
    "CursorColor": "0.00392157 0.01568628 0.03529412",
    "SelectionColor": "0.39607847 0.42352945 0.46274513"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Github Dark High Contrast"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Github Dark High Contrast.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
