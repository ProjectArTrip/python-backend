import threading
from itertools import pairwise

import httpx
import pytest
from arttrip.application.util.exception import DomainException
from arttrip.outbound.opendata import culture_info_adapter
from arttrip.outbound.opendata.culture_info_adapter import (
    CultureInfoExhibitSourceAdapter,
)

INTERVAL_SECONDS = 0.25
CALLER_COUNT = 8
JOIN_TIMEOUT_SECONDS = 5
MAX_THROTTLE_WAIT_SECONDS = 5
EMPTY_PAGE = (
    b"<response><header><resultCode>00</resultCode></header>"
    b"<body><totalCount>0</totalCount></body></response>"
)


class FakeClock:
    def __init__(self) -> None:
        self._now = 0.0
        self._guard = threading.Lock()
        self.last_reading_by_thread: dict[int, float] = {}

    def monotonic(self) -> float:
        with self._guard:
            self.last_reading_by_thread[threading.get_ident()] = self._now
            return self._now

    def sleep(self, seconds: float) -> None:
        with self._guard:
            wake_at = self._now + seconds
        threading.Event().wait(0.005)
        with self._guard:
            self._now = max(self._now, wake_at)


class TestRequestInterval:
    def test_concurrent_calls_keep_minimum_interval(
        self, monkeypatch: pytest.MonkeyPatch
    ) -> None:

        # given
        clock = FakeClock()
        monkeypatch.setattr(culture_info_adapter, "time", clock)

        transport = httpx.MockTransport(
            lambda request: httpx.Response(200, content=EMPTY_PAGE)
        )
        adapter = CultureInfoExhibitSourceAdapter(
            http_client=httpx.Client(transport=transport),
            base_url="https://opendata.test",
            service_key="test-service-key",
            excluded_areas=frozenset(),
            min_request_interval_seconds=INTERVAL_SECONDS,
            max_throttle_wait_seconds=MAX_THROTTLE_WAIT_SECONDS,
        )

        errors: list[BaseException] = []

        def call() -> None:
            try:
                adapter.fetch_page(page_no=1, size=1)
            except BaseException as error:
                errors.append(error)

        threads = [
            threading.Thread(target=call, daemon=True) for _ in range(CALLER_COUNT)
        ]

        # when
        for thread in threads:
            thread.start()
        for thread in threads:
            thread.join(timeout=JOIN_TIMEOUT_SECONDS)

        # then
        assert not any(thread.is_alive() for thread in threads)
        assert errors == []
        turn_times = sorted(clock.last_reading_by_thread.values())
        assert len(turn_times) == CALLER_COUNT
        assert all(
            later - earlier >= INTERVAL_SECONDS
            for earlier, later in pairwise(turn_times)
        )

    def test_잠금_대기가_상한을_넘으면_요청을_보내지_않고_실패한다(self) -> None:
        # given
        requests: list[httpx.Request] = []

        def respond(request: httpx.Request) -> httpx.Response:
            requests.append(request)
            return httpx.Response(200, content=EMPTY_PAGE)

        adapter = CultureInfoExhibitSourceAdapter(
            http_client=httpx.Client(transport=httpx.MockTransport(respond)),
            base_url="https://opendata.test",
            service_key="test-service-key",
            excluded_areas=frozenset(),
            min_request_interval_seconds=0,
            max_throttle_wait_seconds=0.01,
        )
        adapter._throttle_lock.acquire()

        # when
        with pytest.raises(DomainException) as exc_info:
            adapter.fetch_page(page_no=1, size=1)

        # then
        assert exc_info.value.code == "EXHIBIT_SOURCE_UNAVAILABLE"
        assert requests == []
