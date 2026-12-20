#!/usr/bin/python3
# Catppuccin Mocha for macOS Terminal
# License: MIT
# Scheme author: https://github.com/catppuccin/catppuccin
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
    "ANSIBlackColor": "0.11764707 0.11764707 0.18039216",
    "ANSIRedColor": "0.95294124 0.54509807 0.65882355",
    "ANSIGreenColor": "0.65098041 0.89019614 0.63137257",
    "ANSIYellowColor": "0.97647065 0.88627458 0.68627453",
    "ANSIBlueColor": "0.53725493 0.70588237 0.98039222",
    "ANSIMagentaColor": "0.79607850 0.65098041 0.96862751",
    "ANSICyanColor": "0.58039218 0.88627458 0.83529419",
    "ANSIWhiteColor": "0.80392164 0.83921576 0.95686281",
    "ANSIBrightBlackColor": "0.20784315 0.20784315 0.32941177",
    "ANSIBrightRedColor": "0.97647065 0.76078439 0.82352948",
    "ANSIBrightGreenColor": "0.82745105 0.94509810 0.81568635",
    "ANSIBrightYellowColor": "0.98823535 0.96470594 0.91372555",
    "ANSIBrightBlueColor": "0.76862752 0.85098046 0.98823535",
    "ANSIBrightMagentaColor": "0.92549026 0.87843144 0.98431379",
    "ANSIBrightCyanColor": "0.76862752 0.93725497 0.90980399",
    "ANSIBrightWhiteColor": "1.00000000 1.00000000 1.00000000",
    "BackgroundColor": "  ",
    "TextColor": "  ",
    "TextBoldColor": "  ",
    "CursorColor": "0.11764707 0.11764707 0.18039216",
    "SelectionColor": "0.20784315 0.20784315 0.32941177"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Catppuccin Mocha"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Catppuccin Mocha.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
