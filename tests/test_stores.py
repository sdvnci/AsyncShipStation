from collections.abc import Iterator
from typing import cast

import pytest
import respx

from AsyncShipStation import ErrorResponse, StorePortal
from AsyncShipStation.common import ShipStationConnection

from .conftest import V1_BASE

STATUS_URL = f"{V1_BASE}/stores/getrefreshstatus"
REFRESH_URL = f"{V1_BASE}/stores/refreshstore"


@pytest.fixture(autouse=True)
def mock_api() -> Iterator[None]:
    with respx.mock:
        yield


async def test_refresh_status_asks_about_one_store(v1: ShipStationConnection) -> None:
    body = {
        "storeId": 12345,
        "refreshStatusId": 3,
        "refreshStatus": "An error was encountered while attempting to update.",
        "refreshDate": "2026-12-24T04:00:38.487",
        "lastRefreshAttempt": "2026-12-24T05:03:15.35",
    }
    route = respx.get(STATUS_URL).respond(json=body)
    status, response = await StorePortal.refresh_status(v1, 12345)

    assert status == 200 and response == body
    assert dict(route.calls.last.request.url.params) == {"storeId": "12345"}


async def test_refresh_posts_the_store_alone_by_default(
    v1: ShipStationConnection,
) -> None:
    body = {
        "success": True,
        "message": "A store refresh has been initiated for Store ID 12345",
    }
    route = respx.post(REFRESH_URL).respond(json=body)
    status, response = await StorePortal.refresh(v1, 12345)

    assert status == 200 and response == body
    assert dict(route.calls.last.request.url.params) == {"storeId": "12345"}


async def test_refresh_can_import_from_a_date(v1: ShipStationConnection) -> None:
    route = respx.post(REFRESH_URL).respond(json={"success": True, "message": ""})
    await StorePortal.refresh(v1, 12345, refreshDate="2026-12-24 00:00:00")

    assert dict(route.calls.last.request.url.params) == {
        "storeId": "12345",
        "refreshDate": "2026-12-24 00:00:00",
    }


async def test_identity_names_the_store_responses(v1: ShipStationConnection) -> None:
    respx.get(STATUS_URL).respond(json={"storeId": 12345})
    respx.post(REFRESH_URL).respond(json={"success": True})
    _, state = await StorePortal.refresh_status(v1, 12345, identity=True)
    _, started = await StorePortal.refresh(v1, 12345, identity=True)

    assert cast(dict[str, object], state)["__kind__"] == "V1StoreRefreshStatus"
    assert cast(dict[str, object], started)["__kind__"] == "V1StoreRefreshResponse"


@pytest.mark.parametrize("code", (401, 429, 500))
async def test_store_errors_keep_their_status(
    v1: ShipStationConnection, code: int
) -> None:
    respx.get(STATUS_URL).respond(code, json={"Message": "No such store"})
    respx.post(REFRESH_URL).respond(code, json={"Message": "No such store"})

    for status, response in (
        await StorePortal.refresh_status(v1, 1),
        await StorePortal.refresh(v1, 1),
    ):
        assert status == code
        message = cast(ErrorResponse, response)["errors"][0]["message"]
        assert "No such store" in message
