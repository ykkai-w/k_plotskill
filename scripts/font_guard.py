"""Repair missing CJK glyphs without changing plotted data or label wording."""
import re

from matplotlib import font_manager
from matplotlib.ft2font import FT2Font
from matplotlib.text import Text

CJK = re.compile(r"[\u3400-\u4dbf\u4e00-\u9fff]")


def repair_cjk_fonts(fig):
    changes = []
    cache = {}

    def charset(path):
        if path not in cache:
            cache[path] = FT2Font(path).get_charmap()
        return cache[path]

    for text in fig.findobj(match=Text):
        label = text.get_text()
        required = {ord(c) for c in CJK.findall(label)}
        if not required:
            continue
        old_path = font_manager.findfont(text.get_fontproperties())
        if required.issubset(charset(old_path)):
            continue
        replacement = None
        for family in ("STHeiti", "Arial Unicode MS", "Noto Sans CJK SC"):
            try:
                path = font_manager.findfont(family, fallback_to_default=False)
            except ValueError:
                continue
            if required.issubset(charset(path)):
                replacement = path
                break
        if replacement is None:
            raise RuntimeError(f"No installed font covers CJK label: {label!r}")
        prop = text.get_fontproperties().copy()
        prop.set_file(replacement)
        text.set_fontproperties(prop)
        changes.append({"text": label, "old_font": old_path, "new_font": replacement})
    return changes
