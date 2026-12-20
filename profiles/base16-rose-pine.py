#!/usr/bin/python3
# Rosé Pine for macOS Terminal
# License: MIT
# Scheme author: Emilia Dunfelt &lt;edun@dunfelt.se&gt;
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
    "ANSIBlackColor": "0.12156863 0.11372549 0.18039216",
    "ANSIRedColor": "0.92156863 0.43529412 0.57254902",
    "ANSIGreenColor": "0.19215686 0.45490196 0.56078431",
    "ANSIYellowColor": "0.92156863 0.73725490 0.72941176",
    "ANSIBlueColor": "0.76862745 0.65490196 0.90588235",
    "ANSIMagentaColor": "0.96470588 0.75686275 0.46666667",
    "ANSICyanColor": "0.61176471 0.81176471 0.84705882",
    "ANSIWhiteColor": "0.87843137 0.87058824 0.95686275",
    "ANSIBrightBlackColor": "0.43137255 0.41568627 0.52549020",
    "ANSIBrightRedColor": "0.92156863 0.43529412 0.57254902",
    "ANSIBrightGreenColor": "0.19215686 0.45490196 0.56078431",
    "ANSIBrightYellowColor": "0.92156863 0.73725490 0.72941176",
    "ANSIBrightBlueColor": "0.76862745 0.65490196 0.90588235",
    "ANSIBrightMagentaColor": "0.96470588 0.75686275 0.46666667",
    "ANSIBrightCyanColor": "0.61176471 0.81176471 0.84705882",
    "ANSIBrightWhiteColor": "0.32156863 0.30980392 0.40392157",
    "BackgroundColor": "0.09803922 0.09019608 0.14117647",
    "TextColor": "0.87843137 0.87058824 0.95686275",
    "TextBoldColor": "0.87843137 0.87058824 0.95686275",
    "CursorColor": "0.87843137 0.87058824 0.95686275",
    "SelectionColor": "0.14901961 0.13725490 0.22745098"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Rosé Pine"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Rosé Pine.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
