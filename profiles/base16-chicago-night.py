#!/usr/bin/python3
# Chicago Night for macOS Terminal
# License: MIT
# Scheme author: Wendell, Ryan &lt;ryanjwendell@gmail.com&gt;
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
    "ANSIBlackColor": "0.16470588 0.23137255 0.19607843",
    "ANSIRedColor": "0.77647059 0.04705882 0.18823529",
    "ANSIGreenColor": "0.00000000 0.60784314 0.22745098",
    "ANSIYellowColor": "0.97647059 0.89019608 0.00000000",
    "ANSIBlueColor": "0.32156863 0.13725490 0.59607843",
    "ANSIMagentaColor": "0.88627451 0.49411765 0.65098039",
    "ANSICyanColor": "0.00000000 0.63137255 0.87058824",
    "ANSIWhiteColor": "0.75686275 0.80392157 0.78039216",
    "ANSIBrightBlackColor": "0.37254902 0.45098039 0.40784314",
    "ANSIBrightRedColor": "0.77647059 0.04705882 0.18823529",
    "ANSIBrightGreenColor": "0.00000000 0.60784314 0.22745098",
    "ANSIBrightYellowColor": "0.97647059 0.89019608 0.00000000",
    "ANSIBrightBlueColor": "0.32156863 0.13725490 0.59607843",
    "ANSIBrightMagentaColor": "0.88627451 0.49411765 0.65098039",
    "ANSIBrightCyanColor": "0.00000000 0.63137255 0.87058824",
    "ANSIBrightWhiteColor": "0.85882353 0.89019608 0.87058824",
    "BackgroundColor": "0.11764706 0.16470588 0.14117647",
    "TextColor": "0.65490196 0.72156863 0.68627451",
    "TextBoldColor": "0.65490196 0.72156863 0.68627451",
    "CursorColor": "0.65490196 0.72156863 0.68627451",
    "SelectionColor": "0.21176471 0.29803922 0.25098039"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Chicago Night"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Chicago Night.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
