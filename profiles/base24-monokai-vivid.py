#!/usr/bin/python3
# Monokai Vivid for macOS Terminal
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
    "ANSIBlackColor": "0.19607843 0.19607843 0.19607843",
    "ANSIRedColor": "0.98039216 0.15686275 0.20392157",
    "ANSIGreenColor": "0.59215686 0.88235294 0.13725490",
    "ANSIYellowColor": "0.99607843 0.94901961 0.03921569",
    "ANSIBlueColor": "0.01568627 0.25882353 0.99607843",
    "ANSIMagentaColor": "0.97254902 0.00000000 0.97254902",
    "ANSICyanColor": "0.00392157 0.71372549 0.92941176",
    "ANSIWhiteColor": "0.94509804 0.94509804 0.94509804",
    "ANSIBrightBlackColor": "0.32156863 0.32156863 0.32156863",
    "ANSIBrightRedColor": "0.96078431 0.40000000 0.61176471",
    "ANSIBrightGreenColor": "0.69019608 0.87843137 0.36862745",
    "ANSIBrightYellowColor": "0.99607843 0.94901961 0.42352941",
    "ANSIBrightBlueColor": "0.01568627 0.25882353 0.99607843",
    "ANSIBrightMagentaColor": "0.94901961 0.00000000 0.96078431",
    "ANSIBrightCyanColor": "0.31372549 0.80392157 0.99607843",
    "ANSIBrightWhiteColor": "1.00000000 1.00000000 1.00000000",
    "BackgroundColor": "0.07058824 0.07058824 0.07058824",
    "TextColor": "0.87450980 0.87450980 0.87450980",
    "TextBoldColor": "0.87450980 0.87450980 0.87450980",
    "CursorColor": "0.87450980 0.87450980 0.87450980",
    "SelectionColor": "0.25882353 0.25882353 0.25882353"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Monokai Vivid"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Monokai Vivid.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
