from ..common import Taggable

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
    refreshDate: str | None
    lastRefreshAttempt: str | None
    createDate: str
    modifyDate: str
    autoRefresh: bool

class V1StoreRefreshStatus(Taggable):
    storeId: int
    refreshStatusId: int
    refreshStatus: str
    lastRefreshAttempt: str | None
    refreshDate: str | None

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
