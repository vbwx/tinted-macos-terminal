#!/usr/bin/python3
# Github Dark Dimmed for macOS Terminal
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
    "ANSIRedColor": "0.95686281 0.43921572 0.40392160",
    "ANSIGreenColor": "0.34117648 0.67058825 0.35294119",
    "ANSIYellowColor": "0.77647066 0.56470591 0.14901961",
    "ANSIBlueColor": "0.32549021 0.60784316 0.96078438",
    "ANSIMagentaColor": "0.69019610 0.51372552 0.94117653",
    "ANSICyanColor": "0.22352943 0.77254909 0.81176478",
    "ANSIWhiteColor": "0.94117653 0.96470594 0.98823535",
    "ANSIBrightBlackColor": "0.39607847 0.42352945 0.46274513",
    "ANSIBrightRedColor": "1.00000000 0.57647061 0.54117650",
    "ANSIBrightGreenColor": "0.41960788 0.76862752 0.42745101",
    "ANSIBrightYellowColor": "0.85490203 0.66666669 0.24705884",
    "ANSIBrightBlueColor": "0.42352945 0.71372551 1.00000000",
    "ANSIBrightMagentaColor": "0.86274517 0.74117649 0.98431379",
    "ANSIBrightCyanColor": "0.33725491 0.83137262 0.86666673",
    "ANSIBrightWhiteColor": "0.80392164 0.85098046 0.89803928",
    "BackgroundColor": "  ",
    "TextColor": "  ",
    "TextBoldColor": "  ",
    "CursorColor": "0.12941177 0.15686275 0.18823531",
    "SelectionColor": "0.39607847 0.42352945 0.46274513"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Github Dark Dimmed"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Github Dark Dimmed.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
