#!/usr/bin/python3
# Nova for macOS Terminal
# License: MIT
# Scheme author: George Essig (https://github.com/gessig), Trevor D. Miller (https://trevordmiller.com)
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
    "ANSIBlackColor": "0.33333333 0.40784314 0.45098039",
    "ANSIRedColor": "0.51372549 0.68627451 0.89803922",
    "ANSIGreenColor": "0.49803922 0.75686275 0.79215686",
    "ANSIYellowColor": "0.65882353 0.80784314 0.57647059",
    "ANSIBlueColor": "0.51372549 0.68627451 0.89803922",
    "ANSIMagentaColor": "0.60392157 0.57647059 0.88235294",
    "ANSICyanColor": "0.94901961 0.76470588 0.56078431",
    "ANSIWhiteColor": "0.53725490 0.60784314 0.65098039",
    "ANSIBrightBlackColor": "0.53725490 0.60784314 0.65098039",
    "ANSIBrightRedColor": "0.51372549 0.68627451 0.89803922",
    "ANSIBrightGreenColor": "0.49803922 0.75686275 0.79215686",
    "ANSIBrightYellowColor": "0.65882353 0.80784314 0.57647059",
    "ANSIBrightBlueColor": "0.51372549 0.68627451 0.89803922",
    "ANSIBrightMagentaColor": "0.60392157 0.57647059 0.88235294",
    "ANSIBrightCyanColor": "0.94901961 0.76470588 0.56078431",
    "ANSIBrightWhiteColor": "0.33333333 0.40784314 0.45098039",
    "BackgroundColor": "0.23529412 0.29803922 0.33333333",
    "TextColor": "0.77254902 0.83137255 0.86666667",
    "TextBoldColor": "0.77254902 0.83137255 0.86666667",
    "CursorColor": "0.77254902 0.83137255 0.86666667",
    "SelectionColor": "0.41568627 0.49019608 0.53725490"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Nova"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Nova.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
