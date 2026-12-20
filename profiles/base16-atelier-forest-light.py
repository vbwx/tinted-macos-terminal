#!/usr/bin/python3
# Atelier Forest Light for macOS Terminal
# License: MIT
# Scheme author: Bram de Haan (http://atelierbramdehaan.nl)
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
    "ANSIBlackColor": "0.90196078 0.88627451 0.87843137",
    "ANSIRedColor": "0.94901961 0.17254902 0.25098039",
    "ANSIGreenColor": "0.48235294 0.59215686 0.14901961",
    "ANSIYellowColor": "0.76470588 0.51764706 0.09411765",
    "ANSIBlueColor": "0.25098039 0.49411765 0.90588235",
    "ANSIMagentaColor": "0.40000000 0.40000000 0.91764706",
    "ANSICyanColor": "0.23921569 0.59215686 0.72156863",
    "ANSIWhiteColor": "0.17254902 0.14117647 0.12941176",
    "ANSIBrightBlackColor": "0.61176471 0.58039216 0.56862745",
    "ANSIBrightRedColor": "0.94901961 0.17254902 0.25098039",
    "ANSIBrightGreenColor": "0.48235294 0.59215686 0.14901961",
    "ANSIBrightYellowColor": "0.76470588 0.51764706 0.09411765",
    "ANSIBrightBlueColor": "0.25098039 0.49411765 0.90588235",
    "ANSIBrightMagentaColor": "0.40000000 0.40000000 0.91764706",
    "ANSIBrightCyanColor": "0.23921569 0.59215686 0.72156863",
    "ANSIBrightWhiteColor": "0.10588235 0.09803922 0.09411765",
    "BackgroundColor": "0.94509804 0.93725490 0.93333333",
    "TextColor": "0.40784314 0.38039216 0.36862745",
    "TextBoldColor": "0.40784314 0.38039216 0.36862745",
    "CursorColor": "0.40784314 0.38039216 0.36862745",
    "SelectionColor": "0.65882353 0.63137255 0.62352941"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Atelier Forest Light"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Atelier Forest Light.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
