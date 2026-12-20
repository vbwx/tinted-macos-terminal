#!/usr/bin/python3
# Monokai for macOS Terminal
# License: MIT
# Scheme author: Wimer Hazenberg (http://www.monokai.nl)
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
    "ANSIBlackColor": "0.21960784 0.21960784 0.18823529",
    "ANSIRedColor": "0.97647059 0.14901961 0.44705882",
    "ANSIGreenColor": "0.65098039 0.88627451 0.18039216",
    "ANSIYellowColor": "0.95686275 0.74901961 0.45882353",
    "ANSIBlueColor": "0.40000000 0.85098039 0.93725490",
    "ANSIMagentaColor": "0.68235294 0.50588235 1.00000000",
    "ANSICyanColor": "0.63137255 0.93725490 0.89411765",
    "ANSIWhiteColor": "0.96078431 0.95686275 0.94509804",
    "ANSIBrightBlackColor": "0.45882353 0.44313725 0.36862745",
    "ANSIBrightRedColor": "0.97647059 0.14901961 0.44705882",
    "ANSIBrightGreenColor": "0.65098039 0.88627451 0.18039216",
    "ANSIBrightYellowColor": "0.95686275 0.74901961 0.45882353",
    "ANSIBrightBlueColor": "0.40000000 0.85098039 0.93725490",
    "ANSIBrightMagentaColor": "0.68235294 0.50588235 1.00000000",
    "ANSIBrightCyanColor": "0.63137255 0.93725490 0.89411765",
    "ANSIBrightWhiteColor": "0.97647059 0.97254902 0.96078431",
    "BackgroundColor": "0.15294118 0.15686275 0.13333333",
    "TextColor": "0.97254902 0.97254902 0.94901961",
    "TextBoldColor": "0.97254902 0.97254902 0.94901961",
    "CursorColor": "0.97254902 0.97254902 0.94901961",
    "SelectionColor": "0.28627451 0.28235294 0.24313725"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Monokai"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Monokai.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
