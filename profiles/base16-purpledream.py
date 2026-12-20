#!/usr/bin/python3
# Purpledream for macOS Terminal
# License: MIT
# Scheme author: malet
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
    "ANSIBlackColor": "0.18823529 0.12549020 0.18823529",
    "ANSIRedColor": "1.00000000 0.11372549 0.05098039",
    "ANSIGreenColor": "0.07843137 0.80000000 0.39215686",
    "ANSIYellowColor": "0.94117647 0.00000000 0.62745098",
    "ANSIBlueColor": "0.00000000 0.62745098 0.94117647",
    "ANSIMagentaColor": "0.69019608 0.00000000 0.81568627",
    "ANSICyanColor": "0.00000000 0.45882353 0.69019608",
    "ANSIWhiteColor": "0.93333333 0.87843137 0.93333333",
    "ANSIBrightBlackColor": "0.37647059 0.31372549 0.37647059",
    "ANSIBrightRedColor": "1.00000000 0.11372549 0.05098039",
    "ANSIBrightGreenColor": "0.07843137 0.80000000 0.39215686",
    "ANSIBrightYellowColor": "0.94117647 0.00000000 0.62745098",
    "ANSIBrightBlueColor": "0.00000000 0.62745098 0.94117647",
    "ANSIBrightMagentaColor": "0.69019608 0.00000000 0.81568627",
    "ANSIBrightCyanColor": "0.00000000 0.45882353 0.69019608",
    "ANSIBrightWhiteColor": "1.00000000 0.94117647 1.00000000",
    "BackgroundColor": "0.06274510 0.01960784 0.06274510",
    "TextColor": "0.86666667 0.81568627 0.86666667",
    "TextBoldColor": "0.86666667 0.81568627 0.86666667",
    "CursorColor": "0.86666667 0.81568627 0.86666667",
    "SelectionColor": "0.25098039 0.18823529 0.25098039"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Purpledream"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Purpledream.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
