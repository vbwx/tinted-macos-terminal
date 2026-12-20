#!/usr/bin/python3
# Blue Berry Pie for macOS Terminal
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
    "ANSIBlackColor": "0.03921569 0.29411765 0.38039216",
    "ANSIRedColor": "0.60000000 0.13725490 0.42745098",
    "ANSIGreenColor": "0.35686275 0.69019608 0.69803922",
    "ANSIYellowColor": "0.21960784 0.08627451 0.23921569",
    "ANSIBlueColor": "0.56470588 0.64705882 0.73725490",
    "ANSIMagentaColor": "0.61568627 0.32549020 0.65490196",
    "ANSICyanColor": "0.49411765 0.50980392 0.80000000",
    "ANSIWhiteColor": "0.94117647 0.90588235 0.83529412",
    "ANSIBrightBlackColor": "0.32549020 0.29019608 0.36862745",
    "ANSIBrightRedColor": "0.78039216 0.44313725 0.44313725",
    "ANSIBrightGreenColor": "0.03921569 0.41960784 0.49411765",
    "ANSIBrightYellowColor": "0.47450980 0.19215686 0.53333333",
    "ANSIBrightBlueColor": "0.21960784 0.08627451 0.23921569",
    "ANSIBrightMagentaColor": "0.73725490 0.57647059 0.71372549",
    "ANSIBrightCyanColor": "0.36470588 0.37254902 0.44313725",
    "ANSIBrightWhiteColor": "0.94117647 0.90588235 0.83529412",
    "BackgroundColor": "0.10980392 0.04313725 0.15686275",
    "TextColor": "0.73333333 0.69803922 0.67843137",
    "TextBoldColor": "0.73333333 0.69803922 0.67843137",
    "CursorColor": "0.73333333 0.69803922 0.67843137",
    "SelectionColor": "0.12156863 0.08627451 0.21568627"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Blue Berry Pie"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Blue Berry Pie.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
