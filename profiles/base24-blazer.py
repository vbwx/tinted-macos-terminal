#!/usr/bin/python3
# Blazer for macOS Terminal
# License: MIT
# Scheme author: FredHappyface (https://github.com/fredHappyface)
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
    "ANSIBlackColor": "0.00000000 0.00000000 0.00000000",
    "ANSIRedColor": "0.72156863 0.47843137 0.47843137",
    "ANSIGreenColor": "0.47843137 0.72156863 0.47843137",
    "ANSIYellowColor": "0.74117647 0.74117647 0.85882353",
    "ANSIBlueColor": "0.47843137 0.47843137 0.72156863",
    "ANSIMagentaColor": "0.72156863 0.47843137 0.72156863",
    "ANSICyanColor": "0.47843137 0.72156863 0.72156863",
    "ANSIWhiteColor": "0.85098039 0.85098039 0.85098039",
    "ANSIBrightBlackColor": "0.32156863 0.32156863 0.32156863",
    "ANSIBrightRedColor": "0.85882353 0.74117647 0.74117647",
    "ANSIBrightGreenColor": "0.74117647 0.85882353 0.74117647",
    "ANSIBrightYellowColor": "0.85882353 0.85882353 0.74117647",
    "ANSIBrightBlueColor": "0.74117647 0.74117647 0.85882353",
    "ANSIBrightMagentaColor": "0.85882353 0.74117647 0.85882353",
    "ANSIBrightCyanColor": "0.74117647 0.85882353 0.85882353",
    "ANSIBrightWhiteColor": "1.00000000 1.00000000 1.00000000",
    "BackgroundColor": "0.05098039 0.09803922 0.14901961",
    "TextColor": "0.67450980 0.67450980 0.67450980",
    "TextBoldColor": "0.67450980 0.67450980 0.67450980",
    "CursorColor": "0.67450980 0.67450980 0.67450980",
    "SelectionColor": "0.14901961 0.14901961 0.14901961"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Blazer"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Blazer.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
