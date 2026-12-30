from ..common._types import Taggable


class V1Store(Taggable):
    storeId: int
    storeName: str
    marketplaceId: int
    marketplaceName: str
    accountName: str | None
    email: str | None
    integrationUrl: str | None
    active: bool
    companyName: str | None
    phone: str | None
    publicEmail: str | None
    website: str | None
    refreshDate: str | None  # formatted as YYYY-MM-DDTHH:MM:SS.ZZZ
    lastRefreshAttempt: str | None  # formatted as YYYY-MM-DDTHH:MM:SS.ZZZ
    createDate: str  # formatted as YYYY-MM-DDTHH:MM:SS.ZZZ
    modifyDate: str  # formatted as YYYY-MM-DDTHH:MM:SS.ZZZ
    autoRefresh: bool


class V1StoreRefreshStatus(Taggable):
    storeId: int
    refreshStatusId: int  # 0 is idle, 2 is updating, 3 is a failed import
    refreshStatus: str  # refreshStatusId in words, such as "Store is idle"
    lastRefreshAttempt: str | None  # formatted as YYYY-MM-DDTHH:MM:SS.ZZZ
    refreshDate: str | None  # formatted as YYYY-MM-DDTHH:MM:SS.ZZZ


class V1StoreRefreshResponse(Taggable):
    success: bool
    message: str


class V1MarketPlace(Taggable):
    name: str
    marketplaceId: int
    canRefresh: bool
    supportsCustomMappings: bool
    supportsCustomStatuses: bool
    canConfirmShipments: bool
