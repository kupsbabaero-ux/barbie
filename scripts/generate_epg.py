import datetime
import xml.etree.ElementTree as ET
from pathlib import Path

CHANNEL_ID = "barbie-and-friends"
CHANNEL_NAME = "Barbie and Friends"
CHANNEL_ICON = "https://example.com/barbie-and-friends.png"  # optional

TIMEZONE_OFFSET = "+0800"  # PHT (UTC+8)

# 12-hour schedule format (start_hour_24, duration_hours, title)
# Parang Cnemo Global / Cinema One Global style na naka-slot buong araw
DAILY_SCHEDULE = [
    (0, 1, "Barbie and Friends"),
    (1, 1, "Barbie and Friends"),
    (2, 1, "Barbie and Friends"),
    (3, 1, "Barbie and Friends"),
    (4, 1, "Barbie and Friends"),
    (5, 1, "Barbie and Friends"),
    (6, 1, "Barbie and Friends"),
    (7, 1, "Barbie and Friends"),
    (8, 1, "Barbie and Friends"),
    (9, 1, "Barbie and Friends"),
    (10, 1, "Barbie and Friends"),
    (11, 1, "Barbie and Friends"),
    (12, 1, "Barbie and Friends"),
    (13, 1, "Barbie and Friends"),
    (14, 1, "Barbie and Friends"),
    (15, 1, "Barbie and Friends"),
    (16, 1, "Barbie and Friends"),
    (17, 1, "Barbie and Friends"),
    (18, 1, "Barbie and Friends"),
    (19, 1, "Barbie and Friends"),
    (20, 1, "Barbie and Friends"),
    (21, 1, "Barbie and Friends"),
    (22, 1, "Barbie and Friends"),
    (23, 1, "Barbie and Friends"),
]


def fmt_xmltv(dt: datetime.datetime) -> str:
    return dt.strftime("%Y%m%d%H%M%S") + f" {TIMEZONE_OFFSET}"


def main() -> None:
    tz = datetime.timezone(datetime.timedelta(hours=8))
    now_local = datetime.datetime.now(tz)
    day_start = now_local.replace(hour=0, minute=0, second=0, microsecond=0)

    tv = ET.Element("tv", attrib={"generator-info-name": "barbie-epg-action"})

    ch = ET.SubElement(tv, "channel", attrib={"id": CHANNEL_ID})
    display = ET.SubElement(ch, "display-name")
    display.text = CHANNEL_NAME
    icon = ET.SubElement(ch, "icon", attrib={"src": CHANNEL_ICON})
    icon.attrib["width"] = "512"

    for start_hour, duration_hours, title_text in DAILY_SCHEDULE:
        start_dt = day_start + datetime.timedelta(hours=start_hour)
        stop_dt = start_dt + datetime.timedelta(hours=duration_hours)

        prog = ET.SubElement(
            tv,
            "programme",
            attrib={
                "start": fmt_xmltv(start_dt),
                "stop": fmt_xmltv(stop_dt),
                "channel": CHANNEL_ID,
            },
        )
        title = ET.SubElement(prog, "title", attrib={"lang": "en"})
        title.text = title_text

    out_path = Path("epg/epg.xml")
    out_path.parent.mkdir(parents=True, exist_ok=True)

    tree = ET.ElementTree(tv)
    ET.indent(tree, space="  ")
    tree.write(out_path, encoding="utf-8", xml_declaration=True)


if __name__ == "__main__":
    main()
