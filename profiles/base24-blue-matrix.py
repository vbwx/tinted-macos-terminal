#!/usr/bin/python3
# Blue Matrix for macOS Terminal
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
    "ANSIBlackColor": "0.06274510 0.06666667 0.08627451",
    "ANSIRedColor": "1.00000000 0.33725490 0.49803922",
    "ANSIGreenColor": "0.00000000 1.00000000 0.60784314",
    "ANSIYellowColor": "0.40784314 0.44313725 1.00000000",
    "ANSIBlueColor": "0.00000000 0.69019608 0.99607843",
    "ANSIMagentaColor": "0.83137255 0.48235294 0.99607843",
    "ANSICyanColor": "0.45882353 0.75686275 0.99607843",
    "ANSIWhiteColor": "0.78039216 0.78039216 0.78039216",
    "ANSIBrightBlackColor": "0.49803922 0.49803922 0.49803922",
    "ANSIBrightRedColor": "1.00000000 0.42745098 0.40392157",
    "ANSIBrightGreenColor": "0.37254902 0.97647059 0.40392157",
    "ANSIBrightYellowColor": "0.99607843 0.98431373 0.40392157",
    "ANSIBrightBlueColor": "0.40784314 0.44313725 1.00000000",
    "ANSIBrightMagentaColor": "0.83529412 0.50980392 0.92156863",
    "ANSIBrightCyanColor": "0.37254902 0.99215686 1.00000000",
    "ANSIBrightWhiteColor": "0.99607843 1.00000000 1.00000000",
    "BackgroundColor": "0.05882353 0.06666667 0.08235294",
    "TextColor": "0.68627451 0.68627451 0.68627451",
    "TextBoldColor": "0.68627451 0.68627451 0.68627451",
    "CursorColor": "0.68627451 0.68627451 0.68627451",
    "SelectionColor": "0.40392157 0.40392157 0.40392157"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Blue Matrix"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Blue Matrix.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
