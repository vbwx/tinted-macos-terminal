#!/usr/bin/python3
# Lumina Vitrail Dark for macOS Terminal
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
    "ANSIBlackColor": "0.03921569 0.05098039 0.09019608",
    "ANSIRedColor": "1.00000000 0.46274510 0.23137255",
    "ANSIGreenColor": "0.46274510 0.85098039 0.51372549",
    "ANSIYellowColor": "0.98431373 0.79215686 0.24705882",
    "ANSIBlueColor": "0.44705882 0.60000000 1.00000000",
    "ANSIMagentaColor": "0.72156863 0.67450980 1.00000000",
    "ANSICyanColor": "0.30196078 0.87843137 0.96862745",
    "ANSIWhiteColor": "0.68235294 0.69411765 0.72941176",
    "ANSIBrightBlackColor": "0.10980392 0.12156863 0.16862745",
    "ANSIBrightRedColor": "1.00000000 0.63921569 0.49803922",
    "ANSIBrightGreenColor": "0.57647059 0.95294118 0.62352941",
    "ANSIBrightYellowColor": "1.00000000 0.90196078 0.65490196",
    "ANSIBrightBlueColor": "0.59215686 0.71372549 1.00000000",
    "ANSIBrightMagentaColor": "0.93725490 0.69803922 1.00000000",
    "ANSIBrightCyanColor": "0.67058824 0.94901961 1.00000000",
    "ANSIBrightWhiteColor": "0.94509804 0.93333333 0.90196078",
    "BackgroundColor": "0.02745098 0.03529412 0.07058824",
    "TextColor": "0.94509804 0.93333333 0.90196078",
    "TextBoldColor": "0.94509804 0.93333333 0.90196078",
    "CursorColor": "0.94509804 0.93333333 0.90196078",
    "SelectionColor": "0.07450980 0.08627451 0.12941176"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Lumina Vitrail Dark"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Lumina Vitrail Dark.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
