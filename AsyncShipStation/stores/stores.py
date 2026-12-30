from typing import List

from ..common import Endpoints, ErrorResponse, ShipStationClient, ShipStationConnection
from ._types import (
    V1MarketPlace,
    V1Store,
    V1StoreRefreshResponse,
    V1StoreRefreshStatus,
)


class StorePortal(ShipStationClient):
    @classmethod
    async def all(
        cls: type["StorePortal"],
        connection: ShipStationConnection,
        identity: bool = False,
        showInactive: bool | None = None,
        marketplaceId: int | None = None,
    ) -> tuple[int, ErrorResponse | List[V1Store]]:
        params = {
            "showInactive": showInactive,
            "marketplaceId": marketplaceId,
        }
        params = {k: v for k, v in params.items() if v is not None}
        endpoint = f"{connection.v1_endpoint}/{Endpoints.STORES.value}"
        res = await connection.request("GET", endpoint, "v1", params=params)  # type: ignore[arg-type]
        try:
            return cls.validate_response(res, (200,), list[V1Store])
        except Exception as e:
            return cls.parse_unknown_exception(e)

    @classmethod
    async def list_marketplaces(
        cls: type["StorePortal"],
        connection: ShipStationConnection,
        identity: bool = False,
    ) -> tuple[int, ErrorResponse | List[V1MarketPlace]]:
        endpoint = f"{connection.v1_endpoint}/{Endpoints.STORES.value}/marketplaces"
        res = await connection.request("GET", endpoint, "v1")
        try:
            return cls.validate_response(res, (200,), list[V1MarketPlace])
        except Exception as e:
            return cls.parse_unknown_exception(e)

    @classmethod
    async def refresh_status(
        cls: type["StorePortal"],
        connection: ShipStationConnection,
        storeId: int,
        identity: bool = False,
    ) -> tuple[int, ErrorResponse | V1StoreRefreshStatus]:
        """Whether a store is idle, importing its orders, or failed to import them."""
        endpoint = f"{connection.v1_endpoint}/{Endpoints.STORES.value}/getrefreshstatus"
        res = await connection.request(
            "GET", endpoint, "v1", params={"storeId": storeId}
        )
        try:
            return cls.validate_response(res, (200,), V1StoreRefreshStatus, identity)
        except Exception as e:
            return cls.parse_unknown_exception(e)

    @classmethod
    async def refresh(
        cls: type["StorePortal"],
        connection: ShipStationConnection,
        storeId: int,
        refreshDate: str | None = None,
        identity: bool = False,
    ) -> tuple[int, ErrorResponse | V1StoreRefreshResponse]:
        """
        Starts importing a store's orders, like the refresh button on the website.
        It returns before the import is done: follow it with ``refresh_status``.

        Args:
            connection (ShipStationConnection): The connection to use.
            storeId (int): The store to refresh. ShipStation refreshes every store
                when it is left out, so it is required here.
            refreshDate (str | None): Import orders from this Pacific time on,
                formatted as YYYY-MM-DD HH:MM:SS. Defaults to the last import.
            identity (bool): Whether to tag the response with its type.
        """
        params: dict[str, int | str] = {"storeId": storeId}
        if refreshDate is not None:
            params["refreshDate"] = refreshDate
        endpoint = f"{connection.v1_endpoint}/{Endpoints.STORES.value}/refreshstore"
        res = await connection.request("POST", endpoint, "v1", params=params)
        try:
            return cls.validate_response(res, (200,), V1StoreRefreshResponse, identity)
        except Exception as e:
            return cls.parse_unknown_exception(e)
