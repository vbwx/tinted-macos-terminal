#!/usr/bin/python3
# Github Dark Colorblind for macOS Terminal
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
    "ANSIRedColor": "0.94117653 0.53333336 0.24313727",
    "ANSIGreenColor": "0.34509805 0.65098041 1.00000000",
    "ANSIYellowColor": "0.82352948 0.60000002 0.13333334",
    "ANSIBlueColor": "0.34509805 0.65098041 1.00000000",
    "ANSIMagentaColor": "0.74509805 0.56078434 1.00000000",
    "ANSICyanColor": "0.22352943 0.77254909 0.81176478",
    "ANSIWhiteColor": "0.94117653 0.96470594 0.98823535",
    "ANSIBrightBlackColor": "0.39607847 0.42352945 0.46274513",
    "ANSIBrightRedColor": "1.00000000 0.65098041 0.34117648",
    "ANSIBrightGreenColor": "0.47450984 0.75294125 1.00000000",
    "ANSIBrightYellowColor": "0.89019614 0.70196080 0.25490198",
    "ANSIBrightBlueColor": "0.47450984 0.75294125 1.00000000",
    "ANSIBrightMagentaColor": "0.82352948 0.65882355 1.00000000",
    "ANSIBrightCyanColor": "0.33725491 0.83137262 0.86666673",
    "ANSIBrightWhiteColor": "1.00000000 1.00000000 1.00000000",
    "BackgroundColor": "  ",
    "TextColor": "  ",
    "TextBoldColor": "  ",
    "CursorColor": "0.05098040 0.06666667 0.09019608",
    "SelectionColor": "0.39607847 0.42352945 0.46274513"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Github Dark Colorblind"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Github Dark Colorblind.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
