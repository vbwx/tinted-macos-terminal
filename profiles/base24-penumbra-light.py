#!/usr/bin/python3
# Penumbra Light for macOS Terminal
# License: MIT
# Scheme author: Neal McKee (https://github.com/nealmckee/penumbra)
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
    "ANSIBlackColor": "0.87450980 0.85098039 0.81568627",
    "ANSIRedColor": "0.73333333 0.38431373 0.41960784",
    "ANSIGreenColor": "0.31372549 0.57254902 0.34901961",
    "ANSIYellowColor": "0.58431373 0.54117647 0.10980392",
    "ANSIBlueColor": "0.00000000 0.50980392 0.70980392",
    "ANSIMagentaColor": "0.44313725 0.46666667 0.69019608",
    "ANSICyanColor": "0.00000000 0.54117647 0.52941176",
    "ANSIWhiteColor": "0.36862745 0.37647059 0.38823529",
    "ANSIBrightBlackColor": "0.70588235 0.69411765 0.67843137",
    "ANSIBrightRedColor": "0.73333333 0.38431373 0.41960784",
    "ANSIBrightGreenColor": "0.31372549 0.57254902 0.34901961",
    "ANSIBrightYellowColor": "0.58431373 0.54117647 0.10980392",
    "ANSIBrightBlueColor": "0.00000000 0.50980392 0.70980392",
    "ANSIBrightMagentaColor": "0.61568627 0.40784314 0.63529412",
    "ANSIBrightCyanColor": "0.00000000 0.54117647 0.52941176",
    "ANSIBrightWhiteColor": "0.17254902 0.18039216 0.19215686",
    "BackgroundColor": "0.93725490 0.90980392 0.86666667",
    "TextColor": "0.54509804 0.54509804 0.54509804",
    "TextBoldColor": "0.54509804 0.54509804 0.54509804",
    "CursorColor": "0.54509804 0.54509804 0.54509804",
    "SelectionColor": "0.81960784 0.80000000 0.77254902"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Penumbra Light"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Penumbra Light.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
