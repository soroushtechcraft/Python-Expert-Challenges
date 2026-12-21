import asyncio

import pytest

from solutions.PY_033.solution import ContextSettings


def test_nested_overrides_restore_previous_values() -> None:
    settings = ContextSettings({"mode": "base", "debug": False})
    with settings.override(mode="outer") as outer:
        assert settings.current()["mode"] == "outer"
        with settings.override(debug=True) as inner:
            assert inner["mode"] == "outer"
            assert inner["debug"] is True
        assert settings.current() is outer
        assert settings.current()["debug"] is False
    assert dict(settings.current()) == {"mode": "base", "debug": False}


def test_exception_restores_context() -> None:
    settings = ContextSettings({"value": 1})
    with pytest.raises(RuntimeError):
        with settings.override(value=2):
            raise RuntimeError("stop")
    assert settings.current()["value"] == 1


def test_base_is_not_mutated_and_view_is_read_only() -> None:
    base = {"a": 1}
    settings = ContextSettings(base)
    with settings.override(a=2):
        assert base == {"a": 1}
        with pytest.raises(TypeError):
            settings.current()["a"] = 3  # type: ignore[index]


def test_async_tasks_keep_context_isolated() -> None:
    async def scenario() -> tuple[str, str]:
        settings = ContextSettings({"tenant": "base"})
        ready = asyncio.Event()
        async def worker(name: str) -> str:
            with settings.override(tenant=name):
                ready.set()
                await asyncio.sleep(0)
                return str(settings.current()["tenant"])
        first = asyncio.create_task(worker("alpha"))
        second = asyncio.create_task(worker("beta"))
        return await first, await second

    assert asyncio.run(scenario()) == ("alpha", "beta")
