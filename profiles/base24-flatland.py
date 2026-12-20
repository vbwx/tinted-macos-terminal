#!/usr/bin/python3
# Flatland for macOS Terminal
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
    "ANSIBlackColor": "0.10980392 0.11372549 0.09803922",
    "ANSIRedColor": "0.94509804 0.50980392 0.21960784",
    "ANSIGreenColor": "0.61960784 0.82352941 0.39215686",
    "ANSIYellowColor": "0.38039216 0.72156863 0.81568627",
    "ANSIBlueColor": "0.30980392 0.58823529 0.74509804",
    "ANSIMagentaColor": "0.41176471 0.35294118 0.73333333",
    "ANSICyanColor": "0.83529412 0.21960784 0.39215686",
    "ANSIWhiteColor": "0.99607843 1.00000000 0.99607843",
    "ANSIBrightBlackColor": "0.32941176 0.33333333 0.32156863",
    "ANSIBrightRedColor": "0.81960784 0.16470588 0.14117647",
    "ANSIBrightGreenColor": "0.65490196 0.82745098 0.17254902",
    "ANSIBrightYellowColor": "1.00000000 0.53725490 0.28235294",
    "ANSIBrightBlueColor": "0.38039216 0.72156863 0.81568627",
    "ANSIBrightMagentaColor": "0.41176471 0.35294118 0.73333333",
    "ANSIBrightCyanColor": "0.83529412 0.21960784 0.39215686",
    "ANSIBrightWhiteColor": "0.99607843 1.00000000 0.99607843",
    "BackgroundColor": "0.10980392 0.11764706 0.12549020",
    "TextColor": "0.77254902 0.77647059 0.76862745",
    "TextBoldColor": "0.77254902 0.77647059 0.76862745",
    "CursorColor": "0.77254902 0.77647059 0.76862745",
    "SelectionColor": "0.10980392 0.11372549 0.09803922"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Flatland"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Flatland.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
