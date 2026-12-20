#!/usr/bin/python3
# Gruvbox dark, pale for macOS Terminal
# License: MIT
# Scheme author: Dawid Kurek (dawikur@gmail.com), morhetz (https://github.com/morhetz/gruvbox)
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
    "ANSIBlackColor": "0.22745098 0.22745098 0.22745098",
    "ANSIRedColor": "0.84313725 0.37254902 0.37254902",
    "ANSIGreenColor": "0.68627451 0.68627451 0.00000000",
    "ANSIYellowColor": "1.00000000 0.68627451 0.00000000",
    "ANSIBlueColor": "0.51372549 0.67843137 0.67843137",
    "ANSIMagentaColor": "0.83137255 0.52156863 0.67843137",
    "ANSICyanColor": "0.52156863 0.67843137 0.52156863",
    "ANSIWhiteColor": "0.83529412 0.76862745 0.63137255",
    "ANSIBrightBlackColor": "0.54117647 0.54117647 0.54117647",
    "ANSIBrightRedColor": "0.84313725 0.37254902 0.37254902",
    "ANSIBrightGreenColor": "0.68627451 0.68627451 0.00000000",
    "ANSIBrightYellowColor": "1.00000000 0.68627451 0.00000000",
    "ANSIBrightBlueColor": "0.51372549 0.67843137 0.67843137",
    "ANSIBrightMagentaColor": "0.83137255 0.52156863 0.67843137",
    "ANSIBrightCyanColor": "0.52156863 0.67843137 0.52156863",
    "ANSIBrightWhiteColor": "0.92156863 0.85882353 0.69803922",
    "BackgroundColor": "0.14901961 0.14901961 0.14901961",
    "TextColor": "0.85490196 0.72549020 0.59215686",
    "TextBoldColor": "0.85490196 0.72549020 0.59215686",
    "CursorColor": "0.85490196 0.72549020 0.59215686",
    "SelectionColor": "0.30588235 0.30588235 0.30588235"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Gruvbox dark, pale"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Gruvbox dark, pale.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
