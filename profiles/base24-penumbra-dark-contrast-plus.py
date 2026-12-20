#!/usr/bin/python3
# Penumbra Dark Contrast Plus for macOS Terminal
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
    "ANSIBlackColor": "0.16078431 0.16862745 0.18823529",
    "ANSIRedColor": "0.80392157 0.41960784 0.46274510",
    "ANSIGreenColor": "0.34509804 0.62745098 0.38039216",
    "ANSIYellowColor": "0.63921569 0.59215686 0.12549020",
    "ANSIBlueColor": "0.00000000 0.56078431 0.77647059",
    "ANSIMagentaColor": "0.49019608 0.50980392 0.75294118",
    "ANSICyanColor": "0.00000000 0.59607843 0.58039216",
    "ANSIWhiteColor": "0.72941176 0.72156863 0.70588235",
    "ANSIBrightBlackColor": "0.35686275 0.36470588 0.38431373",
    "ANSIBrightRedColor": "0.80392157 0.41960784 0.46274510",
    "ANSIBrightGreenColor": "0.34509804 0.62745098 0.38039216",
    "ANSIBrightYellowColor": "0.63921569 0.59215686 0.12549020",
    "ANSIBrightBlueColor": "0.00000000 0.56078431 0.77647059",
    "ANSIBrightMagentaColor": "0.67450980 0.44705882 0.69803922",
    "ANSIBrightCyanColor": "0.00000000 0.59607843 0.58039216",
    "ANSIBrightWhiteColor": "0.93725490 0.90980392 0.86666667",
    "BackgroundColor": "0.11372549 0.12549020 0.14117647",
    "TextColor": "0.60000000 0.60000000 0.60000000",
    "TextBoldColor": "0.60000000 0.60000000 0.60000000",
    "CursorColor": "0.60000000 0.60000000 0.60000000",
    "SelectionColor": "0.25098039 0.25882353 0.27450980"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Penumbra Dark Contrast Plus"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Penumbra Dark Contrast Plus.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
