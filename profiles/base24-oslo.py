#!/usr/bin/python3
# Oslo for macOS Terminal
# License: MIT
# Scheme author: xscriptor (https://github.com/xscriptor)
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
    "ANSIBlackColor": "0.27843137 0.29803922 0.34901961",
    "ANSIRedColor": "0.87843137 0.33333333 0.38039216",
    "ANSIGreenColor": "0.54901961 0.76078431 0.39607843",
    "ANSIYellowColor": "0.81960784 0.56078431 0.32156863",
    "ANSIBlueColor": "0.29019608 0.64705882 0.94117647",
    "ANSIMagentaColor": "0.75686275 0.38431373 0.87058824",
    "ANSICyanColor": "0.25882353 0.70196078 0.76078431",
    "ANSIWhiteColor": "0.73725490 0.75686275 0.80000000",
    "ANSIBrightBlackColor": "0.42352941 0.44705882 0.49803922",
    "ANSIBrightRedColor": "1.00000000 0.38039216 0.43137255",
    "ANSIBrightGreenColor": "0.64705882 0.87843137 0.45882353",
    "ANSIBrightYellowColor": "0.94117647 0.64313725 0.36470588",
    "ANSIBrightBlueColor": "0.30196078 0.76862745 1.00000000",
    "ANSIBrightMagentaColor": "0.87058824 0.45098039 1.00000000",
    "ANSIBrightCyanColor": "0.29803922 0.81960784 0.87843137",
    "ANSIBrightWhiteColor": "1.00000000 1.00000000 1.00000000",
    "BackgroundColor": "0.24705882 0.26666667 0.31764706",
    "TextColor": "0.67058824 0.69803922 0.74901961",
    "TextBoldColor": "0.67058824 0.69803922 0.74901961",
    "CursorColor": "0.67058824 0.69803922 0.74901961",
    "SelectionColor": "0.29803922 0.31764706 0.36862745"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Oslo"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Oslo.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
