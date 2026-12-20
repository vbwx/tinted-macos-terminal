#!/usr/bin/python3
# Lumina Ember Dark for macOS Terminal
# License: MIT
# Scheme author: Razik Ikhlef (https://github.com/RazikSF)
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
    "ANSIBlackColor": "0.10980392 0.10196078 0.08235294",
    "ANSIRedColor": "0.79607843 0.47058824 0.43921569",
    "ANSIGreenColor": "0.66274510 0.80000000 0.59215686",
    "ANSIYellowColor": "0.89803922 0.80000000 0.53333333",
    "ANSIBlueColor": "0.58039216 0.74509804 0.86274510",
    "ANSIMagentaColor": "0.73333333 0.70980392 0.89019608",
    "ANSICyanColor": "0.56862745 0.78039216 0.80392157",
    "ANSIWhiteColor": "0.70196078 0.69411765 0.67843137",
    "ANSIBrightBlackColor": "0.18431373 0.17647059 0.15686275",
    "ANSIBrightRedColor": "0.85490196 0.59607843 0.56470588",
    "ANSIBrightGreenColor": "0.77254902 0.89803922 0.70980392",
    "ANSIBrightYellowColor": "1.00000000 0.90196078 0.63529412",
    "ANSIBrightBlueColor": "0.69019608 0.84313725 0.95686275",
    "ANSIBrightMagentaColor": "0.94117647 0.73725490 0.87450980",
    "ANSIBrightCyanColor": "0.66666667 0.88235294 0.90588235",
    "ANSIBrightWhiteColor": "0.89411765 0.86666667 0.81568627",
    "BackgroundColor": "0.09019608 0.08235294 0.06666667",
    "TextColor": "0.89411765 0.86666667 0.81568627",
    "TextBoldColor": "0.89411765 0.86666667 0.81568627",
    "CursorColor": "0.89411765 0.86666667 0.81568627",
    "SelectionColor": "0.14509804 0.13725490 0.11764706"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Lumina Ember Dark"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Lumina Ember Dark.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
