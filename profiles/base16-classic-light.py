#!/usr/bin/python3
# Classic Light for macOS Terminal
# License: MIT
# Scheme author: Jason Heeris (http://heeris.id.au)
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
    "ANSIBlackColor": "0.87843137 0.87843137 0.87843137",
    "ANSIRedColor": "0.67450980 0.25490196 0.25882353",
    "ANSIGreenColor": "0.56470588 0.66274510 0.34901961",
    "ANSIYellowColor": "0.95686275 0.74901961 0.45882353",
    "ANSIBlueColor": "0.41568627 0.62352941 0.70980392",
    "ANSIMagentaColor": "0.66666667 0.45882353 0.62352941",
    "ANSICyanColor": "0.45882353 0.70980392 0.66666667",
    "ANSIWhiteColor": "0.12549020 0.12549020 0.12549020",
    "ANSIBrightBlackColor": "0.69019608 0.69019608 0.69019608",
    "ANSIBrightRedColor": "0.67450980 0.25490196 0.25882353",
    "ANSIBrightGreenColor": "0.56470588 0.66274510 0.34901961",
    "ANSIBrightYellowColor": "0.95686275 0.74901961 0.45882353",
    "ANSIBrightBlueColor": "0.41568627 0.62352941 0.70980392",
    "ANSIBrightMagentaColor": "0.66666667 0.45882353 0.62352941",
    "ANSIBrightCyanColor": "0.45882353 0.70980392 0.66666667",
    "ANSIBrightWhiteColor": "0.08235294 0.08235294 0.08235294",
    "BackgroundColor": "0.96078431 0.96078431 0.96078431",
    "TextColor": "0.18823529 0.18823529 0.18823529",
    "TextBoldColor": "0.18823529 0.18823529 0.18823529",
    "CursorColor": "0.18823529 0.18823529 0.18823529",
    "SelectionColor": "0.81568627 0.81568627 0.81568627"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Classic Light"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Classic Light.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
