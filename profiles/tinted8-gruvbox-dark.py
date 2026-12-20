#!/usr/bin/python3
# Gruvbox Dark for macOS Terminal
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
    "ANSIBlackColor": "0.15686275 0.15686275 0.15686275",
    "ANSIRedColor": "0.80000007 0.14117648 0.11372550",
    "ANSIGreenColor": "0.59607846 0.59215689 0.10196079",
    "ANSIYellowColor": "0.84313732 0.60000002 0.12941177",
    "ANSIBlueColor": "0.27058825 0.52156866 0.53333336",
    "ANSIMagentaColor": "0.69411767 0.38431376 0.52549022",
    "ANSICyanColor": "0.40784317 0.61568630 0.41568631",
    "ANSIWhiteColor": "0.92156869 0.85882360 0.69803923",
    "ANSIBrightBlackColor": "0.23529413 0.21960786 0.21176472",
    "ANSIBrightRedColor": "0.98431379 0.28627452 0.20392159",
    "ANSIBrightGreenColor": "0.72156864 0.73333335 0.14901961",
    "ANSIBrightYellowColor": "0.98039222 0.74117649 0.18431373",
    "ANSIBrightBlueColor": "0.51372552 0.64705884 0.59607846",
    "ANSIBrightMagentaColor": "0.82745105 0.52549022 0.60784316",
    "ANSIBrightCyanColor": "0.55686277 0.75294125 0.48627454",
    "ANSIBrightWhiteColor": "0.98431379 0.94509810 0.78039223",
    "BackgroundColor": "  ",
    "TextColor": "  ",
    "TextBoldColor": "  ",
    "CursorColor": "0.15686275 0.15686275 0.15686275",
    "SelectionColor": "0.23529413 0.21960786 0.21176472"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Gruvbox Dark"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Gruvbox Dark.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
