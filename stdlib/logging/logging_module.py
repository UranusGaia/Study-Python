import logging
import logging.handlers
import sys
import io
import tempfile
from pathlib import Path

# --- basic setup ---
logging.basicConfig(
    level=logging.DEBUG,
    format="%(asctime)s %(levelname)-8s %(name)s: %(message)s",
    datefmt="%H:%M:%S",
    stream=sys.stdout,
)

log = logging.getLogger(__name__)
log.debug("debug message")
log.info("info message")
log.warning("warning message")
log.error("error message")
try:
    1 / 0
except ZeroDivisionError:
    log.exception("caught exception")   # includes traceback


# --- hierarchy: child loggers inherit parent's handlers ---
parent = logging.getLogger("myapp")
child  = logging.getLogger("myapp.db")
parent.setLevel(logging.WARNING)

child.debug("won't show — parent is WARNING")
child.warning("will show")


# --- custom handler + formatter ---
with tempfile.NamedTemporaryFile(mode="w", suffix=".log", delete=False) as f:
    log_path = f.name

file_handler = logging.FileHandler(log_path)
file_handler.setLevel(logging.ERROR)
file_handler.setFormatter(logging.Formatter("%(levelname)s %(message)s"))

app_log = logging.getLogger("demo_app")
app_log.addHandler(file_handler)
app_log.setLevel(logging.DEBUG)

app_log.info("goes to root handler only")
app_log.error("goes to BOTH root and file")

print("file contents:", Path(log_path).read_text())
Path(log_path).unlink()


# --- capture log output in tests ---
buf = io.StringIO()
handler = logging.StreamHandler(buf)
handler.setLevel(logging.DEBUG)

test_log = logging.getLogger("test_logger")
test_log.addHandler(handler)
test_log.propagate = False       # don't also send to root logger
test_log.setLevel(logging.DEBUG)

test_log.info("captured line 1")
test_log.warning("captured line 2")

buf.seek(0)
captured = buf.getvalue()
print("captured:", repr(captured))


# --- rotating file handler ---
with tempfile.TemporaryDirectory() as tmp:
    rot_handler = logging.handlers.RotatingFileHandler(
        Path(tmp) / "app.log",
        maxBytes=1024,
        backupCount=3,
    )
    rot_log = logging.getLogger("rotating")
    rot_log.addHandler(rot_handler)
    rot_log.setLevel(logging.DEBUG)
    for i in range(20):
        rot_log.info("log line %d — padding %s", i, "x" * 60)
    print("log files:", list(Path(tmp).iterdir()))
