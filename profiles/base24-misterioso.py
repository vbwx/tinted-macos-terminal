#!/usr/bin/python3
# Misterioso for macOS Terminal
# License: MIT
# Scheme author: FredHappyface (https://github.com/fredHappyface)
# Scheme system: base24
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
profile_path = os.path.normpath(path + ("/../custom_profiles" if len(sys.argv) > 1 else "") + "/base24")
os.makedirs(profile_path, exist_ok=True)

colors = {
    "ANSIBlackColor": "0.00000000 0.00000000 0.00000000",
    "ANSIRedColor": "1.00000000 0.25882353 0.25882353",
    "ANSIGreenColor": "0.45490196 0.68627451 0.40784314",
    "ANSIYellowColor": "0.13725490 0.84313725 0.84313725",
    "ANSIBlueColor": "0.20000000 0.56078431 0.52549020",
    "ANSIMagentaColor": "0.58039216 0.07450980 0.89803922",
    "ANSICyanColor": "0.13725490 0.84313725 0.84313725",
    "ANSIWhiteColor": "0.88235294 0.88235294 0.87843137",
    "ANSIBrightBlackColor": "0.47058824 0.47058824 0.46666667",
    "ANSIBrightRedColor": "1.00000000 0.19607843 0.25882353",
    "ANSIBrightGreenColor": "0.45490196 0.80392157 0.40784314",
    "ANSIBrightYellowColor": "1.00000000 0.72549020 0.16078431",
    "ANSIBrightBlueColor": "0.13725490 0.84313725 0.84313725",
    "ANSIBrightMagentaColor": "1.00000000 0.21568627 1.00000000",
    "ANSIBrightCyanColor": "0.00000000 0.92941176 0.88235294",
    "ANSIBrightWhiteColor": "1.00000000 1.00000000 1.00000000",
    "BackgroundColor": "0.17647059 0.21568627 0.26274510",
    "TextColor": "0.74509804 0.74509804 0.74117647",
    "TextBoldColor": "0.74509804 0.74509804 0.74117647",
    "CursorColor": "0.74509804 0.74509804 0.74117647",
    "SelectionColor": "0.33333333 0.33333333 0.33333333"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Misterioso"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Misterioso.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
