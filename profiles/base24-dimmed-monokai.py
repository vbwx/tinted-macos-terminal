#!/usr/bin/python3
# Dimmed Monokai for macOS Terminal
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
    "ANSIBlackColor": "0.22745098 0.23529412 0.26274510",
    "ANSIRedColor": "0.74509804 0.24313725 0.28235294",
    "ANSIGreenColor": "0.52549020 0.60392157 0.22745098",
    "ANSIYellowColor": "0.09019608 0.42352941 0.89019608",
    "ANSIBlueColor": "0.30588235 0.46274510 0.63137255",
    "ANSIMagentaColor": "0.52156863 0.35686275 0.55294118",
    "ANSICyanColor": "0.33725490 0.55686275 0.63921569",
    "ANSIWhiteColor": "0.72156863 0.73725490 0.72549020",
    "ANSIBrightBlackColor": "0.58039216 0.58431373 0.57647059",
    "ANSIBrightRedColor": "0.98431373 0.00000000 0.11764706",
    "ANSIBrightGreenColor": "0.05490196 0.44313725 0.18039216",
    "ANSIBrightYellowColor": "0.76470588 0.43921569 0.20000000",
    "ANSIBrightBlueColor": "0.09019608 0.42352941 0.89019608",
    "ANSIBrightMagentaColor": "0.98431373 0.00000000 0.40392157",
    "ANSIBrightCyanColor": "0.17647059 0.43529412 0.42352941",
    "ANSIBrightWhiteColor": "0.98823529 1.00000000 0.72156863",
    "BackgroundColor": "0.11764706 0.11764706 0.11764706",
    "TextColor": "0.67450980 0.68627451 0.67450980",
    "TextBoldColor": "0.67450980 0.68627451 0.67450980",
    "CursorColor": "0.67450980 0.68627451 0.67450980",
    "SelectionColor": "0.53333333 0.53725490 0.52941176"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Dimmed Monokai"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Dimmed Monokai.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
