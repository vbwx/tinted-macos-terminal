#!/usr/bin/python3
# Earthsong for macOS Terminal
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
    "ANSIBlackColor": "0.06666667 0.07843137 0.09019608",
    "ANSIRedColor": "0.78431373 0.25490196 0.20392157",
    "ANSIGreenColor": "0.51764706 0.76862745 0.29411765",
    "ANSIYellowColor": "0.36862745 0.85098039 1.00000000",
    "ANSIBlueColor": "0.07450980 0.59215686 0.72549020",
    "ANSIMagentaColor": "0.81568627 0.38431373 0.23529412",
    "ANSICyanColor": "0.30980392 0.58039216 0.32156863",
    "ANSIWhiteColor": "0.89803922 0.77254902 0.66274510",
    "ANSIBrightBlackColor": "0.52156863 0.46666667 0.41176471",
    "ANSIBrightRedColor": "1.00000000 0.39215686 0.34901961",
    "ANSIBrightGreenColor": "0.59215686 0.87843137 0.20784314",
    "ANSIBrightYellowColor": "0.87450980 0.83529412 0.38039216",
    "ANSIBrightBlueColor": "0.36862745 0.85098039 1.00000000",
    "ANSIBrightMagentaColor": "1.00000000 0.56862745 0.40784314",
    "ANSIBrightCyanColor": "0.51372549 0.93725490 0.53333333",
    "ANSIBrightWhiteColor": "0.96470588 0.96470588 0.92549020",
    "BackgroundColor": "0.15686275 0.14117647 0.12549020",
    "TextColor": "0.77254902 0.67058824 0.57647059",
    "TextBoldColor": "0.77254902 0.67058824 0.57647059",
    "CursorColor": "0.77254902 0.67058824 0.57647059",
    "SelectionColor": "0.40000000 0.36862745 0.32941176"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Earthsong"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Earthsong.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
