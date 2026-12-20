#!/usr/bin/python3
# Stranger Theme Upside Down for macOS Terminal
# License: MIT
# Scheme author: Stranger Theme (https://github.com/stranger-theme/stranger-theme)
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
    "ANSIBlackColor": "0.12941176 0.14509804 0.16862745",
    "ANSIRedColor": "0.87843137 0.42352941 0.45882353",
    "ANSIGreenColor": "0.59607843 0.76470588 0.47450980",
    "ANSIYellowColor": "0.89803922 0.75294118 0.48235294",
    "ANSIBlueColor": "0.38039216 0.68627451 0.93725490",
    "ANSIMagentaColor": "0.77647059 0.47058824 0.86666667",
    "ANSICyanColor": "0.33725490 0.71372549 0.76078431",
    "ANSIWhiteColor": "1.00000000 1.00000000 0.99607843",
    "ANSIBrightBlackColor": "0.47843137 0.51764706 0.58431373",
    "ANSIBrightRedColor": "0.99607843 0.54117647 0.57647059",
    "ANSIBrightGreenColor": "0.71372549 0.88235294 0.59215686",
    "ANSIBrightYellowColor": "1.00000000 0.87058824 0.60000000",
    "ANSIBrightBlueColor": "0.49803922 0.80392157 1.00000000",
    "ANSIBrightMagentaColor": "0.89411765 0.58823529 0.98431373",
    "ANSIBrightCyanColor": "0.45490196 0.83137255 0.87843137",
    "ANSIBrightWhiteColor": "1.00000000 1.00000000 1.00000000",
    "BackgroundColor": "0.05098039 0.06666667 0.09019608",
    "TextColor": "0.97254902 0.97254902 0.94901961",
    "TextBoldColor": "0.97254902 0.97254902 0.94901961",
    "CursorColor": "0.97254902 0.97254902 0.94901961",
    "SelectionColor": "0.16470588 0.23529412 0.29019608"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Stranger Theme Upside Down"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Stranger Theme Upside Down.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
