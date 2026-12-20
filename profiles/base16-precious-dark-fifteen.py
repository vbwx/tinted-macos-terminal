#!/usr/bin/python3
# Precious Dark Fifteen for macOS Terminal
# License: MIT
# Scheme author: 4lex4 &lt;4lex49@zoho.com&gt;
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
    "ANSIBlackColor": "0.18823529 0.20000000 0.21568627",
    "ANSIRedColor": "1.00000000 0.52941176 0.50980392",
    "ANSIGreenColor": "0.58431373 0.71372549 0.34901961",
    "ANSIYellowColor": "0.81176471 0.64705882 0.27450980",
    "ANSIBlueColor": "0.40000000 0.69019608 0.93725490",
    "ANSIMagentaColor": "0.71764706 0.60000000 1.00000000",
    "ANSICyanColor": "0.25882353 0.74117647 0.65490196",
    "ANSIWhiteColor": "0.72941176 0.72549020 0.71372549",
    "ANSIBrightBlackColor": "0.53725490 0.53725490 0.53725490",
    "ANSIBrightRedColor": "1.00000000 0.52941176 0.50980392",
    "ANSIBrightGreenColor": "0.58431373 0.71372549 0.34901961",
    "ANSIBrightYellowColor": "0.81176471 0.64705882 0.27450980",
    "ANSIBrightBlueColor": "0.40000000 0.69019608 0.93725490",
    "ANSIBrightMagentaColor": "0.71764706 0.60000000 1.00000000",
    "ANSIBrightCyanColor": "0.25882353 0.74117647 0.65490196",
    "ANSIBrightWhiteColor": "0.72941176 0.72549020 0.71372549",
    "BackgroundColor": "0.13725490 0.14901961 0.16862745",
    "TextColor": "0.72941176 0.72549020 0.71372549",
    "TextBoldColor": "0.72941176 0.72549020 0.71372549",
    "CursorColor": "0.72941176 0.72549020 0.71372549",
    "SelectionColor": "0.24313725 0.25098039 0.26666667"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Precious Dark Fifteen"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Precious Dark Fifteen.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
