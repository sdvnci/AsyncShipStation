from typing import List

from ..common import ErrorResponse, ShipStationClient, ShipStationConnection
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
    ) -> tuple[int, ErrorResponse | List[V1Store]]: ...
    @classmethod
    async def list_marketplaces(
        cls: type["StorePortal"],
        connection: ShipStationConnection,
        identity: bool = False,
    ) -> tuple[int, ErrorResponse | List[V1MarketPlace]]: ...
    @classmethod
    async def refresh_status(
        cls: type["StorePortal"],
        connection: ShipStationConnection,
        storeId: int,
        identity: bool = False,
    ) -> tuple[int, ErrorResponse | V1StoreRefreshStatus]: ...
    @classmethod
    async def refresh(
        cls: type["StorePortal"],
        connection: ShipStationConnection,
        storeId: int,
        refreshDate: str | None = None,
        identity: bool = False,
    ) -> tuple[int, ErrorResponse | V1StoreRefreshResponse]: ...
