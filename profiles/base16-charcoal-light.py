#!/usr/bin/python3
# Charcoal Light for macOS Terminal
# License: MIT
# Scheme author: Mubin Muhammad (https://github.com/mubin6th)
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
    "ANSIBlackColor": "0.73725490 0.67843137 0.54901961",
    "ANSIRedColor": "0.21960784 0.18039216 0.10588235",
    "ANSIGreenColor": "0.06666667 0.05490196 0.02352941",
    "ANSIYellowColor": "0.06666667 0.05490196 0.02352941",
    "ANSIBlueColor": "0.14509804 0.11764706 0.05882353",
    "ANSIMagentaColor": "0.21960784 0.18039216 0.10588235",
    "ANSICyanColor": "0.06666667 0.05490196 0.02352941",
    "ANSIWhiteColor": "0.29411765 0.24313725 0.14901961",
    "ANSIBrightBlackColor": "0.39215686 0.33333333 0.21960784",
    "ANSIBrightRedColor": "0.21960784 0.18039216 0.10588235",
    "ANSIBrightGreenColor": "0.06666667 0.05490196 0.02352941",
    "ANSIBrightYellowColor": "0.06666667 0.05490196 0.02352941",
    "ANSIBrightBlueColor": "0.14509804 0.11764706 0.05882353",
    "ANSIBrightMagentaColor": "0.21960784 0.18039216 0.10588235",
    "ANSIBrightCyanColor": "0.06666667 0.05490196 0.02352941",
    "ANSIBrightWhiteColor": "0.73725490 0.67843137 0.54901961",
    "BackgroundColor": "0.79215686 0.74117647 0.62745098",
    "TextColor": "0.21960784 0.18039216 0.10588235",
    "TextBoldColor": "0.21960784 0.18039216 0.10588235",
    "CursorColor": "0.21960784 0.18039216 0.10588235",
    "SelectionColor": "0.68627451 0.62352941 0.49019608"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Charcoal Light"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Charcoal Light.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
