#!/usr/bin/python3
# Lumina Espresso Dark for macOS Terminal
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
    "ANSIBlackColor": "0.13725490 0.09803922 0.06666667",
    "ANSIRedColor": "0.80392157 0.46274510 0.43137255",
    "ANSIGreenColor": "0.58431373 0.82745098 0.69411765",
    "ANSIYellowColor": "0.93725490 0.79215686 0.52549020",
    "ANSIBlueColor": "0.58823529 0.74901961 0.91372549",
    "ANSIMagentaColor": "0.78039216 0.67843137 0.90588235",
    "ANSICyanColor": "0.56470588 0.79215686 0.81960784",
    "ANSIWhiteColor": "0.72156863 0.68627451 0.66274510",
    "ANSIBrightBlackColor": "0.21960784 0.17647059 0.14117647",
    "ANSIBrightRedColor": "0.85882353 0.58823529 0.56078431",
    "ANSIBrightGreenColor": "0.70980392 0.92156863 0.80392157",
    "ANSIBrightYellowColor": "1.00000000 0.89411765 0.70588235",
    "ANSIBrightBlueColor": "0.70980392 0.84705882 0.99215686",
    "ANSIBrightMagentaColor": "0.96470588 0.77647059 0.94509804",
    "ANSIBrightCyanColor": "0.66274510 0.89411765 0.92549020",
    "ANSIBrightWhiteColor": "0.89803922 0.87450980 0.83921569",
    "BackgroundColor": "0.11764706 0.08235294 0.05490196",
    "TextColor": "0.89803922 0.87450980 0.83921569",
    "TextBoldColor": "0.89803922 0.87450980 0.83921569",
    "CursorColor": "0.89803922 0.87450980 0.83921569",
    "SelectionColor": "0.17647059 0.13725490 0.10588235"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Lumina Espresso Dark"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Lumina Espresso Dark.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
