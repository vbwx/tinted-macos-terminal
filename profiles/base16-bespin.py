#!/usr/bin/python3
# Bespin for macOS Terminal
# License: MIT
# Scheme author: Jan T. Sott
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
    "ANSIBlackColor": "0.21176471 0.19215686 0.18039216",
    "ANSIRedColor": "0.81176471 0.41568627 0.29803922",
    "ANSIGreenColor": "0.32941176 0.74509804 0.05098039",
    "ANSIYellowColor": "0.97647059 0.93333333 0.59607843",
    "ANSIBlueColor": "0.36862745 0.65098039 0.91764706",
    "ANSIMagentaColor": "0.60784314 0.52156863 0.61568627",
    "ANSICyanColor": "0.68627451 0.76862745 0.85882353",
    "ANSIWhiteColor": "0.61568627 0.60784314 0.59215686",
    "ANSIBrightBlackColor": "0.40000000 0.40000000 0.40000000",
    "ANSIBrightRedColor": "0.81176471 0.41568627 0.29803922",
    "ANSIBrightGreenColor": "0.32941176 0.74509804 0.05098039",
    "ANSIBrightYellowColor": "0.97647059 0.93333333 0.59607843",
    "ANSIBrightBlueColor": "0.36862745 0.65098039 0.91764706",
    "ANSIBrightMagentaColor": "0.60784314 0.52156863 0.61568627",
    "ANSIBrightCyanColor": "0.68627451 0.76862745 0.85882353",
    "ANSIBrightWhiteColor": "0.72941176 0.68235294 0.61960784",
    "BackgroundColor": "0.15686275 0.12941176 0.10980392",
    "TextColor": "0.54117647 0.53725490 0.52549020",
    "TextBoldColor": "0.54117647 0.53725490 0.52549020",
    "CursorColor": "0.54117647 0.53725490 0.52549020",
    "SelectionColor": "0.36862745 0.36470588 0.36078431"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Bespin"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Bespin.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
