#!/usr/bin/python3
# Precious Light Warm for macOS Terminal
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
    "ANSIBlackColor": "0.92549020 0.89411765 0.83921569",
    "ANSIRedColor": "0.69411765 0.27843137 0.27058824",
    "ANSIGreenColor": "0.33333333 0.45098039 0.00000000",
    "ANSIYellowColor": "0.52941176 0.39607843 0.00000000",
    "ANSIBlueColor": "0.14117647 0.42745098 0.64705882",
    "ANSIMagentaColor": "0.47843137 0.31372549 0.77647059",
    "ANSICyanColor": "0.05490196 0.46666667 0.40392157",
    "ANSIWhiteColor": "0.30588235 0.32549020 0.34901961",
    "ANSIBrightBlackColor": "0.49803922 0.50196078 0.50196078",
    "ANSIBrightRedColor": "0.69411765 0.27843137 0.27058824",
    "ANSIBrightGreenColor": "0.33333333 0.45098039 0.00000000",
    "ANSIBrightYellowColor": "0.52941176 0.39607843 0.00000000",
    "ANSIBrightBlueColor": "0.14117647 0.42745098 0.64705882",
    "ANSIBrightMagentaColor": "0.47843137 0.31372549 0.77647059",
    "ANSIBrightCyanColor": "0.05490196 0.46666667 0.40392157",
    "ANSIBrightWhiteColor": "0.30588235 0.32549020 0.34901961",
    "BackgroundColor": "1.00000000 0.96078431 0.89803922",
    "TextColor": "0.30588235 0.32549020 0.34901961",
    "TextBoldColor": "0.30588235 0.32549020 0.34901961",
    "CursorColor": "0.30588235 0.32549020 0.34901961",
    "SelectionColor": "0.85098039 0.82745098 0.78431373"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Precious Light Warm"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Precious Light Warm.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
