import contextlib
import importlib.util
import io
import pathlib
import tempfile

ROOT = pathlib.Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("contrast_check", ROOT / "skills/brand-lead-agent/scripts/contrast_check.py")
cc = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cc)


def test_black_on_white_is_21():
    assert round(cc.ratio("#000000", "#FFFFFF"), 1) == 21.0


def test_short_hex_and_symmetry():
    assert cc.ratio("#fff", "#000") == cc.ratio("#000000", "#ffffff")


def test_grey_777_fails_aa_passes_large():
    v = cc.verdicts(cc.ratio("#777777", "#FFFFFF"))
    assert v["AA-large"] and not v["AA"]


def test_bad_hex_raises():
    try:
        cc.parse_hex("#12345")
    except ValueError:
        return
    raise AssertionError("expected ValueError")


def test_palette_and_require_exit_code():
    with tempfile.TemporaryDirectory() as tmp:
        p = pathlib.Path(tmp) / "palette.txt"
        p.write_text("text #111111\nbackground: #FFFFFF\nmuted #BBBBBB\n", encoding="utf-8")
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            code = cc.main(["--palette", str(p), "--require", "AA"])
        assert code == 1 and "pairs fail AA" in buf.getvalue()
        with contextlib.redirect_stdout(io.StringIO()):
            assert cc.main(["#111111", "#FFFFFF", "--require", "AAA"]) == 0
