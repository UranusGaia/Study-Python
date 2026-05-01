import asyncio

# PEP 654: Exception Groups and except*

# ExceptionGroup wraps multiple exceptions that happened together
# (common in async/concurrent code)

# --- basic ExceptionGroup ---
eg = ExceptionGroup("multiple errors", [
    ValueError("bad value"),
    TypeError("bad type"),
    KeyError("missing key"),
])
print(repr(eg))
print(f"subexceptions: {len(eg.exceptions)}")


# --- except* catches matching subexceptions, others propagate ---
def demo_except_star():
    try:
        raise ExceptionGroup("oops", [
            ValueError("v1"),
            TypeError("t1"),
            ValueError("v2"),
        ])
    except* ValueError as eg:
        print(f"caught ValueErrors: {[str(e) for e in eg.exceptions]}")
    except* TypeError as eg:
        print(f"caught TypeErrors:  {[str(e) for e in eg.exceptions]}")

demo_except_star()


# --- nested ExceptionGroups ---
nested = ExceptionGroup("outer", [
    ValueError("v"),
    ExceptionGroup("inner", [
        RuntimeError("r"),
        OSError("o"),
    ]),
])

try:
    raise nested
except* (ValueError, RuntimeError) as eg:
    print(f"caught: {[type(e).__name__ for e in eg.exceptions]}")
except* OSError as eg:
    print(f"OS errors: {eg.exceptions}")


# --- ExceptionGroup in async tasks (the primary motivation) ---
async def failing_task(name: str, exc_type: type) -> None:
    raise exc_type(f"error in {name}")

async def run_all():
    async with asyncio.TaskGroup() as tg:
        tg.create_task(failing_task("a", ValueError))
        tg.create_task(failing_task("b", TypeError))

async def main():
    try:
        await run_all()
    except* ValueError as eg:
        print(f"value errors: {eg.exceptions}")
    except* TypeError as eg:
        print(f"type errors:  {eg.exceptions}")

asyncio.run(main())
