#!/usr/bin/python3
# Unikitty for macOS Terminal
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
    "ANSIBlackColor": "0.04705882 0.04705882 0.04705882",
    "ANSIRedColor": "0.65882353 0.05882353 0.12549020",
    "ANSIGreenColor": "0.72941176 0.98823529 0.54509804",
    "ANSIYellowColor": "0.93333333 0.87450980 0.29411765",
    "ANSIBlueColor": "0.07843137 0.37254902 0.80392157",
    "ANSIMagentaColor": "1.00000000 0.21176471 0.63529412",
    "ANSICyanColor": "0.41960784 0.81568627 0.73725490",
    "ANSIWhiteColor": "0.88235294 0.83921569 0.87843137",
    "ANSIBrightBlackColor": "0.41176471 0.40392157 0.41176471",
    "ANSIBrightRedColor": "0.84705882 0.07450980 0.16078431",
    "ANSIBrightGreenColor": "0.82352941 1.00000000 0.68627451",
    "ANSIBrightYellowColor": "1.00000000 0.93333333 0.31372549",
    "ANSIBrightBlueColor": "0.00000000 0.45490196 0.91764706",
    "ANSIBrightMagentaColor": "0.99215686 0.83529412 0.89803922",
    "ANSIBrightCyanColor": "0.47450980 0.92156863 0.83529412",
    "ANSIBrightWhiteColor": "1.00000000 0.94901961 0.99215686",
    "BackgroundColor": "1.00000000 0.47843137 0.82745098",
    "TextColor": "0.72549020 0.69411765 0.72156863",
    "TextBoldColor": "0.72549020 0.69411765 0.72156863",
    "CursorColor": "0.72549020 0.69411765 0.72156863",
    "SelectionColor": "0.25882353 0.25882353 0.25882353"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Unikitty"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Unikitty.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
