#!/usr/bin/python3
# Laser for macOS Terminal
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
    "ANSIBlackColor": "0.38039216 0.38039216 0.38039216",
    "ANSIRedColor": "1.00000000 0.50980392 0.44705882",
    "ANSIGreenColor": "0.70588235 0.98039216 0.44705882",
    "ANSIYellowColor": "0.97647059 0.15686275 0.51372549",
    "ANSIBlueColor": "0.99607843 0.82745098 0.00000000",
    "ANSIMagentaColor": "1.00000000 0.56078431 0.99215686",
    "ANSICyanColor": "0.81568627 0.81960784 0.99607843",
    "ANSIWhiteColor": "0.94509804 0.94509804 0.94509804",
    "ANSIBrightBlackColor": "0.65098039 0.65098039 0.65098039",
    "ANSIBrightRedColor": "1.00000000 0.76862745 0.74117647",
    "ANSIBrightGreenColor": "0.83921569 0.98823529 0.72549020",
    "ANSIBrightYellowColor": "0.99607843 0.99215686 0.83529412",
    "ANSIBrightBlueColor": "0.97647059 0.15686275 0.51372549",
    "ANSIBrightMagentaColor": "1.00000000 0.69411765 0.99607843",
    "ANSIBrightCyanColor": "0.89803922 0.90196078 0.99607843",
    "ANSIBrightWhiteColor": "0.99607843 1.00000000 1.00000000",
    "BackgroundColor": "0.01176471 0.05098039 0.09411765",
    "TextColor": "0.84705882 0.84705882 0.84705882",
    "TextBoldColor": "0.84705882 0.84705882 0.84705882",
    "CursorColor": "0.84705882 0.84705882 0.84705882",
    "SelectionColor": "0.55686275 0.55686275 0.55686275"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Laser"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Laser.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
