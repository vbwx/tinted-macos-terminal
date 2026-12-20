#!/usr/bin/python3
# Solar Flare Light for macOS Terminal
# License: MIT
# Scheme author: Chuck Harmston (https://chuck.harmston.ch)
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
    "ANSIBlackColor": "0.90980392 0.91372549 0.92941176",
    "ANSIRedColor": "0.93725490 0.32156863 0.32549020",
    "ANSIGreenColor": "0.48627451 0.78431373 0.26666667",
    "ANSIYellowColor": "0.89411765 0.70980392 0.10980392",
    "ANSIBlueColor": "0.20000000 0.70980392 0.88235294",
    "ANSIMagentaColor": "0.63921569 0.38823529 0.83529412",
    "ANSICyanColor": "0.32156863 0.79607843 0.69019608",
    "ANSIWhiteColor": "0.13333333 0.18039216 0.21960784",
    "ANSIBrightBlackColor": "0.52156863 0.57647059 0.61960784",
    "ANSIBrightRedColor": "0.93725490 0.32156863 0.32549020",
    "ANSIBrightGreenColor": "0.48627451 0.78431373 0.26666667",
    "ANSIBrightYellowColor": "0.89411765 0.70980392 0.10980392",
    "ANSIBrightBlueColor": "0.20000000 0.70980392 0.88235294",
    "ANSIBrightMagentaColor": "0.63921569 0.38823529 0.83529412",
    "ANSIBrightCyanColor": "0.32156863 0.79607843 0.69019608",
    "ANSIBrightWhiteColor": "0.09411765 0.14901961 0.18431373",
    "BackgroundColor": "0.96078431 0.96862745 0.98039216",
    "TextColor": "0.34509804 0.40784314 0.45882353",
    "TextBoldColor": "0.34509804 0.40784314 0.45882353",
    "CursorColor": "0.34509804 0.40784314 0.45882353",
    "SelectionColor": "0.65098039 0.68627451 0.72156863"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Solar Flare Light"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Solar Flare Light.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
