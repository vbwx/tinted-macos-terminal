#!/usr/bin/python3
# Brush Trees Dark for macOS Terminal
# License: MIT
# Scheme author: Abraham White &lt;abelincoln.white@gmail.com&gt;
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
    "ANSIBlackColor": "0.35294118 0.42745098 0.47843137",
    "ANSIRedColor": "0.70196078 0.52549020 0.52549020",
    "ANSIGreenColor": "0.52941176 0.70196078 0.52549020",
    "ANSIYellowColor": "0.66666667 0.70196078 0.52549020",
    "ANSIBlueColor": "0.52549020 0.54901961 0.70196078",
    "ANSIMagentaColor": "0.70196078 0.52549020 0.69803922",
    "ANSICyanColor": "0.52549020 0.70196078 0.70196078",
    "ANSIWhiteColor": "0.78823529 0.85882353 0.86274510",
    "ANSIBrightBlackColor": "0.50980392 0.60000000 0.63137255",
    "ANSIBrightRedColor": "0.70196078 0.52549020 0.52549020",
    "ANSIBrightGreenColor": "0.52941176 0.70196078 0.52549020",
    "ANSIBrightYellowColor": "0.66666667 0.70196078 0.52549020",
    "ANSIBrightBlueColor": "0.52549020 0.54901961 0.70196078",
    "ANSIBrightMagentaColor": "0.70196078 0.52549020 0.69803922",
    "ANSIBrightCyanColor": "0.52549020 0.70196078 0.70196078",
    "ANSIBrightWhiteColor": "0.89019608 0.93725490 0.93725490",
    "BackgroundColor": "0.28235294 0.34509804 0.40392157",
    "TextColor": "0.69019608 0.77254902 0.78431373",
    "TextBoldColor": "0.69019608 0.77254902 0.78431373",
    "CursorColor": "0.69019608 0.77254902 0.78431373",
    "SelectionColor": "0.42745098 0.50980392 0.55686275"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Brush Trees Dark"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Brush Trees Dark.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
