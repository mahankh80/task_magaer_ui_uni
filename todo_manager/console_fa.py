from __future__ import annotations

import sys


def setup_console() -> None:
    """UTF-8 and Windows terminal prep for Persian output."""
    if sys.platform != "win32":
        if hasattr(sys.stdout, "reconfigure"):
            try:
                sys.stdout.reconfigure(encoding="utf-8")
                sys.stderr.reconfigure(encoding="utf-8")
            except Exception:
                pass
        return

    try:
        import ctypes

        kernel32 = ctypes.windll.kernel32
        kernel32.SetConsoleOutputCP(65001)
        kernel32.SetConsoleCP(65001)
    except Exception:
        pass

    if hasattr(sys.stdout, "reconfigure"):
        try:
            sys.stdout.reconfigure(encoding="utf-8")
            sys.stderr.reconfigure(encoding="utf-8")
        except Exception:
            pass


_reshaper = None
_bidi_get_display = None


def _load_rtl_libs() -> bool:
    global _reshaper, _bidi_get_display
    if _bidi_get_display is not None:
        return True
    try:
        import arabic_reshaper
        from bidi.algorithm import get_display

        _reshaper = arabic_reshaper
        _bidi_get_display = get_display
        return True
    except ImportError:
        return False


def fa(text: str, *, enabled: bool = True) -> str:
    """
    Shape and reorder Persian/Arabic text for terminal display.
    Leaves ASCII-only strings unchanged.
    """
    if not enabled or not text:
        return text

    if not _load_rtl_libs():
        return text

    assert _reshaper is not None and _bidi_get_display is not None
    reshaped = _reshaper.reshape(text)
    return _bidi_get_display(reshaped)


class PersianIO:
    """Wraps print/input with RTL-safe Persian rendering."""

    def __init__(
        self,
        print_fn=print,
        input_fn=input,
        *,
        rtl: bool = True,
    ) -> None:
        self._print = print_fn
        self._input = input_fn
        self.rtl = rtl

    def print(self, text: str = "") -> None:
        self._print(fa(text, enabled=self.rtl))

    def input(self, prompt: str = "") -> str:
        return self._input(fa(prompt, enabled=self.rtl))
