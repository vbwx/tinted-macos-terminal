#!/usr/bin/python3
# CLRS for macOS Terminal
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
    "ANSIRedColor": "0.96862745 0.15294118 0.16078431",
    "ANSIGreenColor": "0.19607843 0.53725490 0.36078431",
    "ANSIYellowColor": "0.08235294 0.43529412 0.99607843",
    "ANSIBlueColor": "0.07058824 0.36078431 0.81176471",
    "ANSIMagentaColor": "0.62352941 0.00000000 0.73725490",
    "ANSICyanColor": "0.19607843 0.76078431 0.75294118",
    "ANSIWhiteColor": "0.69803922 0.69803922 0.69803922",
    "ANSIBrightBlackColor": "0.41960784 0.42745098 0.41568627",
    "ANSIBrightRedColor": "0.98431373 0.01568627 0.08627451",
    "ANSIBrightGreenColor": "0.17254902 0.77647059 0.19215686",
    "ANSIBrightYellowColor": "0.98823529 0.83921569 0.15294118",
    "ANSIBrightBlueColor": "0.08235294 0.43529412 0.99607843",
    "ANSIBrightMagentaColor": "0.90980392 0.00000000 0.69019608",
    "ANSIBrightCyanColor": "0.22352941 0.83529412 0.80784314",
    "ANSIBrightWhiteColor": "0.92941176 0.92941176 0.92549020",
    "BackgroundColor": "1.00000000 1.00000000 1.00000000",
    "TextColor": "0.60392157 0.60784314 0.60392157",
    "TextBoldColor": "0.60392157 0.60784314 0.60392157",
    "CursorColor": "0.60392157 0.60784314 0.60392157",
    "SelectionColor": "0.32941176 0.34117647 0.32549020"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "CLRS"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "CLRS.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
