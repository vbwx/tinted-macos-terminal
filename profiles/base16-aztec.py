#!/usr/bin/python3
# Aztec for macOS Terminal
# License: MIT
# Scheme author: TheNeverMan (github.com/TheNeverMan)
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
    "ANSIBlackColor": "0.10196078 0.11764706 0.00392157",
    "ANSIRedColor": "0.93333333 0.18039216 0.00000000",
    "ANSIGreenColor": "0.38823529 0.85098039 0.19607843",
    "ANSIYellowColor": "0.93333333 0.73333333 0.00000000",
    "ANSIBlueColor": "0.35686275 0.29019608 0.62352941",
    "ANSIMagentaColor": "0.53333333 0.24313725 0.62352941",
    "ANSICyanColor": "0.23921569 0.58039216 0.64705882",
    "ANSIWhiteColor": "1.00000000 0.88235294 0.47058824",
    "ANSIBrightBlackColor": "0.18039216 0.18039216 0.01960784",
    "ANSIBrightRedColor": "0.93333333 0.18039216 0.00000000",
    "ANSIBrightGreenColor": "0.38823529 0.85098039 0.19607843",
    "ANSIBrightYellowColor": "0.93333333 0.73333333 0.00000000",
    "ANSIBrightBlueColor": "0.35686275 0.29019608 0.62352941",
    "ANSIBrightMagentaColor": "0.53333333 0.24313725 0.62352941",
    "ANSIBrightCyanColor": "0.23921569 0.58039216 0.64705882",
    "ANSIBrightWhiteColor": "1.00000000 0.92156863 0.62745098",
    "BackgroundColor": "0.06274510 0.08627451 0.00000000",
    "TextColor": "1.00000000 0.85490196 0.31764706",
    "TextBoldColor": "1.00000000 0.85490196 0.31764706",
    "CursorColor": "1.00000000 0.85490196 0.31764706",
    "SelectionColor": "0.14117647 0.14901961 0.01568627"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Aztec"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Aztec.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
