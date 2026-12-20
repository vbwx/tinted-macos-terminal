#!/usr/bin/python3
# Space Gray Eighties Dull for macOS Terminal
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
    "ANSIBlackColor": "0.08235294 0.09019608 0.10980392",
    "ANSIRedColor": "0.69411765 0.28627451 0.33725490",
    "ANSIGreenColor": "0.56862745 0.70196078 0.46666667",
    "ANSIYellowColor": "0.32941176 0.52156863 0.75294118",
    "ANSIBlueColor": "0.48235294 0.56078431 0.64313725",
    "ANSIMagentaColor": "0.64705882 0.46666667 0.61960784",
    "ANSICyanColor": "0.49803922 0.80000000 0.79607843",
    "ANSIWhiteColor": "0.69803922 0.72156863 0.76078431",
    "ANSIBrightBlackColor": "0.42352941 0.42745098 0.43921569",
    "ANSIBrightRedColor": "0.92549020 0.37254902 0.40392157",
    "ANSIBrightGreenColor": "0.53333333 0.91372549 0.52156863",
    "ANSIBrightYellowColor": "0.99215686 0.76078431 0.32549020",
    "ANSIBrightBlueColor": "0.32941176 0.52156863 0.75294118",
    "ANSIBrightMagentaColor": "0.74901961 0.51372549 0.75294118",
    "ANSIBrightCyanColor": "0.34509804 0.76078431 0.75294118",
    "ANSIBrightWhiteColor": "1.00000000 1.00000000 1.00000000",
    "BackgroundColor": "0.12941176 0.12941176 0.12941176",
    "TextColor": "0.60392157 0.62352941 0.65098039",
    "TextBoldColor": "0.60392157 0.62352941 0.65098039",
    "CursorColor": "0.60392157 0.62352941 0.65098039",
    "SelectionColor": "0.33333333 0.33333333 0.33333333"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Space Gray Eighties Dull"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Space Gray Eighties Dull.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
