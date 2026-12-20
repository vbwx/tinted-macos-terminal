#!/usr/bin/python3
# Precious Light White for macOS Terminal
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
    "ANSIBlackColor": "0.92941176 0.92941176 0.92941176",
    "ANSIRedColor": "0.68627451 0.28627451 0.27843137",
    "ANSIGreenColor": "0.33333333 0.45098039 0.00392157",
    "ANSIYellowColor": "0.52941176 0.39607843 0.00000000",
    "ANSIBlueColor": "0.09411765 0.42745098 0.66666667",
    "ANSIMagentaColor": "0.48235294 0.30588235 0.79607843",
    "ANSICyanColor": "0.03137255 0.46666667 0.40392157",
    "ANSIWhiteColor": "0.33333333 0.33333333 0.33333333",
    "ANSIBrightBlackColor": "0.51764706 0.51764706 0.51764706",
    "ANSIBrightRedColor": "0.68627451 0.28627451 0.27843137",
    "ANSIBrightGreenColor": "0.33333333 0.45098039 0.00392157",
    "ANSIBrightYellowColor": "0.52941176 0.39607843 0.00000000",
    "ANSIBrightBlueColor": "0.09411765 0.42745098 0.66666667",
    "ANSIBrightMagentaColor": "0.48235294 0.30588235 0.79607843",
    "ANSIBrightCyanColor": "0.03137255 0.46666667 0.40392157",
    "ANSIBrightWhiteColor": "0.33333333 0.33333333 0.33333333",
    "BackgroundColor": "1.00000000 1.00000000 1.00000000",
    "TextColor": "0.33333333 0.33333333 0.33333333",
    "TextBoldColor": "0.33333333 0.33333333 0.33333333",
    "CursorColor": "0.33333333 0.33333333 0.33333333",
    "SelectionColor": "0.85882353 0.85882353 0.85882353"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Precious Light White"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Precious Light White.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
