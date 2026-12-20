#!/usr/bin/python3
# Hybrid for macOS Terminal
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
    "ANSIBlackColor": "0.16470588 0.18039216 0.20000000",
    "ANSIRedColor": "0.71764706 0.30196078 0.31372549",
    "ANSIGreenColor": "0.70196078 0.74509804 0.35294118",
    "ANSIYellowColor": "0.29411765 0.41960784 0.53333333",
    "ANSIBlueColor": "0.42745098 0.56470588 0.69019608",
    "ANSIMagentaColor": "0.62745098 0.49411765 0.67058824",
    "ANSICyanColor": "0.49803922 0.74509804 0.70196078",
    "ANSIWhiteColor": "0.70980392 0.72156863 0.71372549",
    "ANSIBrightBlackColor": "0.26274510 0.26666667 0.27450980",
    "ANSIBrightRedColor": "0.54901961 0.17647059 0.19607843",
    "ANSIBrightGreenColor": "0.47058824 0.51372549 0.19215686",
    "ANSIBrightYellowColor": "0.89803922 0.53725490 0.30980392",
    "ANSIBrightBlueColor": "0.29411765 0.41960784 0.53333333",
    "ANSIBrightMagentaColor": "0.43137255 0.30980392 0.47450980",
    "ANSIBrightCyanColor": "0.30196078 0.48235294 0.45098039",
    "ANSIBrightWhiteColor": "0.35294118 0.38039216 0.41176471",
    "BackgroundColor": "0.08627451 0.09019608 0.09411765",
    "TextColor": "0.56078431 0.56862745 0.56470588",
    "TextBoldColor": "0.56078431 0.56862745 0.56470588",
    "CursorColor": "0.56078431 0.56862745 0.56470588",
    "SelectionColor": "0.11372549 0.11764706 0.12941176"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Hybrid"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Hybrid.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
