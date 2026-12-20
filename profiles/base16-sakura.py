#!/usr/bin/python3
# Sakura for macOS Terminal
# License: MIT
# Scheme author: Misterio77 (http://github.com/Misterio77)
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
    "ANSIBlackColor": "0.97254902 0.88627451 0.90588235",
    "ANSIRedColor": "0.87450980 0.17647059 0.32156863",
    "ANSIGreenColor": "0.18039216 0.56862745 0.42745098",
    "ANSIYellowColor": "0.76078431 0.58039216 0.38039216",
    "ANSIBlueColor": "0.00000000 0.43137255 0.57647059",
    "ANSIMagentaColor": "0.36862745 0.12941176 0.50196078",
    "ANSICyanColor": "0.11372549 0.53725490 0.56862745",
    "ANSIWhiteColor": "0.25882353 0.21960784 0.22745098",
    "ANSIBrightBlackColor": "0.45882353 0.37254902 0.39215686",
    "ANSIBrightRedColor": "0.87450980 0.17647059 0.32156863",
    "ANSIBrightGreenColor": "0.18039216 0.56862745 0.42745098",
    "ANSIBrightYellowColor": "0.76078431 0.58039216 0.38039216",
    "ANSIBrightBlueColor": "0.00000000 0.43137255 0.57647059",
    "ANSIBrightMagentaColor": "0.36862745 0.12941176 0.50196078",
    "ANSIBrightCyanColor": "0.11372549 0.53725490 0.56862745",
    "ANSIBrightWhiteColor": "0.20000000 0.16078431 0.16862745",
    "BackgroundColor": "0.99607843 0.92941176 0.95294118",
    "TextColor": "0.33725490 0.26666667 0.28235294",
    "TextBoldColor": "0.33725490 0.26666667 0.28235294",
    "CursorColor": "0.33725490 0.26666667 0.28235294",
    "SelectionColor": "0.87843137 0.80000000 0.81960784"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Sakura"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Sakura.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
