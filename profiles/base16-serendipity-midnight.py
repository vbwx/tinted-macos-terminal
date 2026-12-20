#!/usr/bin/python3
# Serendipity Midnight for macOS Terminal
# License: MIT
# Scheme author: Micheal Andreuzza (https://michaelandreuzza.com/)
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
    "ANSIBlackColor": "0.10980392 0.11764706 0.17647059",
    "ANSIRedColor": "0.93333333 0.52549020 0.47450980",
    "ANSIGreenColor": "0.35686275 0.63529412 0.81568627",
    "ANSIYellowColor": "0.65490196 0.54509804 0.98039216",
    "ANSIBlueColor": "0.58039216 0.72156863 1.00000000",
    "ANSIMagentaColor": "0.65490196 0.54509804 0.98039216",
    "ANSICyanColor": "0.97254902 0.82352941 0.78823529",
    "ANSIWhiteColor": "0.87058824 0.87843137 0.93725490",
    "ANSIBrightBlackColor": "0.41960784 0.42745098 0.48627451",
    "ANSIBrightRedColor": "0.93333333 0.52549020 0.47450980",
    "ANSIBrightGreenColor": "0.35686275 0.63529412 0.81568627",
    "ANSIBrightYellowColor": "0.65490196 0.54509804 0.98039216",
    "ANSIBrightBlueColor": "0.58039216 0.72156863 1.00000000",
    "ANSIBrightMagentaColor": "0.65490196 0.54509804 0.98039216",
    "ANSIBrightCyanColor": "0.97254902 0.82352941 0.78823529",
    "ANSIBrightWhiteColor": "0.08235294 0.09019608 0.14901961",
    "BackgroundColor": "0.08235294 0.09019608 0.14901961",
    "TextColor": "0.87058824 0.87843137 0.93725490",
    "TextBoldColor": "0.87058824 0.87843137 0.93725490",
    "CursorColor": "0.87058824 0.87843137 0.93725490",
    "SelectionColor": "0.10980392 0.11764706 0.17647059"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Serendipity Midnight"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Serendipity Midnight.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
