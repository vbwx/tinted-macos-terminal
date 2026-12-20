#!/usr/bin/python3
# Apprentice for macOS Terminal
# License: MIT
# Scheme author: Romain Lafourcade (https://github.com/romainl)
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
    "ANSIBlackColor": "0.18823529 0.18823529 0.18823529",
    "ANSIRedColor": "0.68627451 0.37254902 0.37254902",
    "ANSIGreenColor": "0.37254902 0.52941176 0.37254902",
    "ANSIYellowColor": "0.52941176 0.52941176 0.37254902",
    "ANSIBlueColor": "0.37254902 0.52941176 0.68627451",
    "ANSIMagentaColor": "0.37254902 0.37254902 0.52941176",
    "ANSICyanColor": "0.37254902 0.52941176 0.52941176",
    "ANSIWhiteColor": "0.87450980 0.87450980 0.87450980",
    "ANSIBrightBlackColor": "0.26666667 0.26666667 0.26666667",
    "ANSIBrightRedColor": "1.00000000 0.52941176 0.00000000",
    "ANSIBrightGreenColor": "0.52941176 0.68627451 0.52941176",
    "ANSIBrightYellowColor": "1.00000000 1.00000000 0.68627451",
    "ANSIBrightBlueColor": "0.52941176 0.68627451 0.84313725",
    "ANSIBrightMagentaColor": "0.52941176 0.52941176 0.68627451",
    "ANSIBrightCyanColor": "0.37254902 0.68627451 0.68627451",
    "ANSIBrightWhiteColor": "1.00000000 1.00000000 1.00000000",
    "BackgroundColor": "0.14901961 0.14901961 0.14901961",
    "TextColor": "0.73725490 0.73725490 0.73725490",
    "TextBoldColor": "0.73725490 0.73725490 0.73725490",
    "CursorColor": "0.73725490 0.73725490 0.73725490",
    "SelectionColor": "0.22745098 0.22745098 0.22745098"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Apprentice"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Apprentice.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
