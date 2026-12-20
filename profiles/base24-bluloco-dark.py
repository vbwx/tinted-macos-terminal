#!/usr/bin/python3
# Bluloco Dark for macOS Terminal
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
    "ANSIBlackColor": "0.28627451 0.30980392 0.36078431",
    "ANSIRedColor": "0.96862745 0.06274510 0.25490196",
    "ANSIGreenColor": "0.13725490 0.59215686 0.29019608",
    "ANSIYellowColor": "0.09411765 0.62352941 0.99215686",
    "ANSIBlueColor": "0.15686275 0.35294118 0.99607843",
    "ANSIMagentaColor": "0.54901961 0.38431373 0.99215686",
    "ANSICyanColor": "0.21176471 0.43529412 0.60000000",
    "ANSIWhiteColor": "0.80000000 0.83529412 0.89411765",
    "ANSIBrightBlackColor": "0.48235294 0.51764706 0.58039216",
    "ANSIBrightRedColor": "0.98431373 0.28627451 0.42745098",
    "ANSIBrightGreenColor": "0.21568627 0.73725490 0.34509804",
    "ANSIBrightYellowColor": "0.96470588 0.74117647 0.27843137",
    "ANSIBrightBlueColor": "0.09411765 0.62352941 0.99215686",
    "ANSIBrightMagentaColor": "0.98431373 0.34117647 0.96470588",
    "ANSIBrightCyanColor": "0.30980392 0.67058824 0.67843137",
    "ANSIBrightWhiteColor": "0.99607843 0.99607843 0.99607843",
    "BackgroundColor": "0.11764706 0.12549020 0.15294118",
    "TextColor": "0.69411765 0.72941176 0.78823529",
    "TextBoldColor": "0.69411765 0.72941176 0.78823529",
    "CursorColor": "0.69411765 0.72941176 0.78823529",
    "SelectionColor": "0.37647059 0.41176471 0.47843137"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Bluloco Dark"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Bluloco Dark.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
