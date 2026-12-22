# Shared Types

```python
from mobilerun_sdk.types import (
    DeviceCarrier,
    DeviceIdentifiers,
    DeviceSpec,
    Location,
    Meta,
    Pagination,
    PaginationMeta,
    PermissionSet,
    Socks5ProxyConfig,
)
```

# AI

## Models

Types:

```python
from mobilerun_sdk.types.ai import ModelListResponse
```

Methods:

- <code title="get /ai/models">client.ai.models.<a href="./src/mobilerun_sdk/resources/ai/models.py">list</a>() -> <a href="./src/mobilerun_sdk/types/ai/model_list_response.py">ModelListResponse</a></code>

## Chat

### Completions

Types:

```python
from mobilerun_sdk.types.ai.chat import LlmProxyRequest, LlmProxyResponse
```

Methods:

- <code title="post /ai/chat/completions">client.ai.chat.completions.<a href="./src/mobilerun_sdk/resources/ai/chat/completions.py">create</a>(\*\*<a href="src/mobilerun_sdk/types/ai/chat/completion_create_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/ai/chat/llm_proxy_response.py">LlmProxyResponse</a></code>

# Apps

Types:

```python
from mobilerun_sdk.types import (
    AppRetrieveResponse,
    AppListResponse,
    AppDeleteResponse,
    AppConfirmUploadResponse,
    AppCreateSignedUploadURLResponse,
    AppListVersionsResponse,
    AppMarkFailedResponse,
    AppStorageUsageResponse,
)
```

Methods:

- <code title="get /apps/{id}">client.apps.<a href="./src/mobilerun_sdk/resources/apps.py">retrieve</a>(id) -> <a href="./src/mobilerun_sdk/types/app_retrieve_response.py">AppRetrieveResponse</a></code>
- <code title="get /apps">client.apps.<a href="./src/mobilerun_sdk/resources/apps.py">list</a>(\*\*<a href="src/mobilerun_sdk/types/app_list_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/app_list_response.py">AppListResponse</a></code>
- <code title="delete /apps/{id}">client.apps.<a href="./src/mobilerun_sdk/resources/apps.py">delete</a>(id) -> <a href="./src/mobilerun_sdk/types/app_delete_response.py">AppDeleteResponse</a></code>
- <code title="post /apps/{id}/confirm-upload">client.apps.<a href="./src/mobilerun_sdk/resources/apps.py">confirm_upload</a>(id) -> <a href="./src/mobilerun_sdk/types/app_confirm_upload_response.py">AppConfirmUploadResponse</a></code>
- <code title="post /apps/create-signed-upload-url">client.apps.<a href="./src/mobilerun_sdk/resources/apps.py">create_signed_upload_url</a>(\*\*<a href="src/mobilerun_sdk/types/app_create_signed_upload_url_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/app_create_signed_upload_url_response.py">AppCreateSignedUploadURLResponse</a></code>
- <code title="get /apps/{id}/versions">client.apps.<a href="./src/mobilerun_sdk/resources/apps.py">list_versions</a>(id) -> <a href="./src/mobilerun_sdk/types/app_list_versions_response.py">AppListVersionsResponse</a></code>
- <code title="post /apps/{id}/mark-failed">client.apps.<a href="./src/mobilerun_sdk/resources/apps.py">mark_failed</a>(id) -> <a href="./src/mobilerun_sdk/types/app_mark_failed_response.py">AppMarkFailedResponse</a></code>
- <code title="get /apps/storage-usage">client.apps.<a href="./src/mobilerun_sdk/resources/apps.py">storage_usage</a>() -> <a href="./src/mobilerun_sdk/types/app_storage_usage_response.py">AppStorageUsageResponse</a></code>

# Commerce

Types:

```python
from mobilerun_sdk.types import (
    CommerceBalanceResponse,
    CommerceCatalogResponse,
    CommerceDevicesResponse,
)
```

Methods:

- <code title="get /commerce/balance">client.commerce.<a href="./src/mobilerun_sdk/resources/commerce.py">balance</a>() -> <a href="./src/mobilerun_sdk/types/commerce_balance_response.py">CommerceBalanceResponse</a></code>
- <code title="get /commerce/catalog">client.commerce.<a href="./src/mobilerun_sdk/resources/commerce.py">catalog</a>(\*\*<a href="src/mobilerun_sdk/types/commerce_catalog_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/commerce_catalog_response.py">CommerceCatalogResponse</a></code>
- <code title="get /commerce/devices">client.commerce.<a href="./src/mobilerun_sdk/resources/commerce.py">devices</a>() -> <a href="./src/mobilerun_sdk/types/commerce_devices_response.py">CommerceDevicesResponse</a></code>

# Credentials

Types:

```python
from mobilerun_sdk.types import (
    CredentialRetrieveResponse,
    CredentialListResponse,
    CredentialRetrieveFieldResponse,
)
```

Methods:

- <code title="get /credentials/{credentialId}">client.credentials.<a href="./src/mobilerun_sdk/resources/credentials/credentials.py">retrieve</a>(credential_id) -> <a href="./src/mobilerun_sdk/types/credential_retrieve_response.py">CredentialRetrieveResponse</a></code>
- <code title="get /credentials">client.credentials.<a href="./src/mobilerun_sdk/resources/credentials/credentials.py">list</a>(\*\*<a href="src/mobilerun_sdk/types/credential_list_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/credential_list_response.py">CredentialListResponse</a></code>
- <code title="get /credentials/{credentialId}/fields/{fieldType}">client.credentials.<a href="./src/mobilerun_sdk/resources/credentials/credentials.py">retrieve_field</a>(field_type, \*, credential_id, \*\*<a href="src/mobilerun_sdk/types/credential_retrieve_field_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/credential_retrieve_field_response.py">CredentialRetrieveFieldResponse</a></code>

## Packages

Types:

```python
from mobilerun_sdk.types.credentials import (
    PackageCreateResponse,
    PackageListResponse,
    PackageListAllResponse,
)
```

Methods:

- <code title="post /credentials/packages">client.credentials.packages.<a href="./src/mobilerun_sdk/resources/credentials/packages/packages.py">create</a>(\*\*<a href="src/mobilerun_sdk/types/credentials/package_create_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/credentials/package_create_response.py">PackageCreateResponse</a></code>
- <code title="get /credentials/packages/{packageName}">client.credentials.packages.<a href="./src/mobilerun_sdk/resources/credentials/packages/packages.py">list</a>(package_name, \*\*<a href="src/mobilerun_sdk/types/credentials/package_list_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/credentials/package_list_response.py">PackageListResponse</a></code>
- <code title="get /credentials/packages">client.credentials.packages.<a href="./src/mobilerun_sdk/resources/credentials/packages/packages.py">list_all</a>() -> <a href="./src/mobilerun_sdk/types/credentials/package_list_all_response.py">PackageListAllResponse</a></code>

### Credentials

Types:

```python
from mobilerun_sdk.types.credentials.packages import (
    CredentialCreateResponse,
    CredentialUpdateResponse,
    CredentialDeleteResponse,
)
```

Methods:

- <code title="post /credentials/packages/{packageName}">client.credentials.packages.credentials.<a href="./src/mobilerun_sdk/resources/credentials/packages/credentials/credentials.py">create</a>(package_name, \*\*<a href="src/mobilerun_sdk/types/credentials/packages/credential_create_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/credentials/packages/credential_create_response.py">CredentialCreateResponse</a></code>
- <code title="patch /credentials/packages/{packageName}/credentials/{credentialName}">client.credentials.packages.credentials.<a href="./src/mobilerun_sdk/resources/credentials/packages/credentials/credentials.py">update</a>(credential_name, \*, package_name, \*\*<a href="src/mobilerun_sdk/types/credentials/packages/credential_update_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/credentials/packages/credential_update_response.py">CredentialUpdateResponse</a></code>
- <code title="delete /credentials/packages/{packageName}/credentials/{credentialName}">client.credentials.packages.credentials.<a href="./src/mobilerun_sdk/resources/credentials/packages/credentials/credentials.py">delete</a>(credential_name, \*, package_name) -> <a href="./src/mobilerun_sdk/types/credentials/packages/credential_delete_response.py">CredentialDeleteResponse</a></code>

#### Fields

Types:

```python
from mobilerun_sdk.types.credentials.packages.credentials import (
    FieldCreateResponse,
    FieldUpdateResponse,
    FieldDeleteResponse,
)
```

Methods:

- <code title="post /credentials/packages/{packageName}/credentials/{credentialName}/fields">client.credentials.packages.credentials.fields.<a href="./src/mobilerun_sdk/resources/credentials/packages/credentials/fields.py">create</a>(credential_name, \*, package_name, \*\*<a href="src/mobilerun_sdk/types/credentials/packages/credentials/field_create_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/credentials/packages/credentials/field_create_response.py">FieldCreateResponse</a></code>
- <code title="patch /credentials/packages/{packageName}/credentials/{credentialName}/fields/{fieldType}">client.credentials.packages.credentials.fields.<a href="./src/mobilerun_sdk/resources/credentials/packages/credentials/fields.py">update</a>(field_type, \*, package_name, credential_name, \*\*<a href="src/mobilerun_sdk/types/credentials/packages/credentials/field_update_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/credentials/packages/credentials/field_update_response.py">FieldUpdateResponse</a></code>
- <code title="delete /credentials/packages/{packageName}/credentials/{credentialName}/fields/{fieldType}">client.credentials.packages.credentials.fields.<a href="./src/mobilerun_sdk/resources/credentials/packages/credentials/fields.py">delete</a>(field_type, \*, package_name, credential_name) -> <a href="./src/mobilerun_sdk/types/credentials/packages/credentials/field_delete_response.py">FieldDeleteResponse</a></code>

### Links

Types:

```python
from mobilerun_sdk.types.credentials.packages import LinkCreateResponse
```

Methods:

- <code title="post /credentials/packages/{packageName}/links">client.credentials.packages.links.<a href="./src/mobilerun_sdk/resources/credentials/packages/links.py">create</a>(package_name, \*\*<a href="src/mobilerun_sdk/types/credentials/packages/link_create_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/credentials/packages/link_create_response.py">LinkCreateResponse</a></code>

## Onepassword

Types:

```python
from mobilerun_sdk.types.credentials import (
    OnepasswordRetrieveResponse,
    OnepasswordConnectResponse,
    OnepasswordDisconnectResponse,
)
```

Methods:

- <code title="get /credentials/onepassword">client.credentials.onepassword.<a href="./src/mobilerun_sdk/resources/credentials/onepassword/onepassword.py">retrieve</a>() -> <a href="./src/mobilerun_sdk/types/credentials/onepassword_retrieve_response.py">OnepasswordRetrieveResponse</a></code>
- <code title="put /credentials/onepassword">client.credentials.onepassword.<a href="./src/mobilerun_sdk/resources/credentials/onepassword/onepassword.py">connect</a>(\*\*<a href="src/mobilerun_sdk/types/credentials/onepassword_connect_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/credentials/onepassword_connect_response.py">OnepasswordConnectResponse</a></code>
- <code title="delete /credentials/onepassword">client.credentials.onepassword.<a href="./src/mobilerun_sdk/resources/credentials/onepassword/onepassword.py">disconnect</a>() -> <a href="./src/mobilerun_sdk/types/credentials/onepassword_disconnect_response.py">OnepasswordDisconnectResponse</a></code>

### Vaults

#### Items

Types:

```python
from mobilerun_sdk.types.credentials.onepassword.vaults import ItemListResponse
```

Methods:

- <code title="get /credentials/onepassword/vaults/{vaultId}/items">client.credentials.onepassword.vaults.items.<a href="./src/mobilerun_sdk/resources/credentials/onepassword/vaults/items/items.py">list</a>(vault_id) -> <a href="./src/mobilerun_sdk/types/credentials/onepassword/vaults/item_list_response.py">ItemListResponse</a></code>

##### Fields

Types:

```python
from mobilerun_sdk.types.credentials.onepassword.vaults.items import FieldListResponse
```

Methods:

- <code title="get /credentials/onepassword/vaults/{vaultId}/items/{itemId}/fields">client.credentials.onepassword.vaults.items.fields.<a href="./src/mobilerun_sdk/resources/credentials/onepassword/vaults/items/fields.py">list</a>(item_id, \*, vault_id) -> <a href="./src/mobilerun_sdk/types/credentials/onepassword/vaults/items/field_list_response.py">FieldListResponse</a></code>

# Devices

Types:

```python
from mobilerun_sdk.types import (
    DeviceCreateResponse,
    DeviceRetrieveResponse,
    DeviceListResponse,
    DeviceCountResponse,
    DeviceFingerprintResponse,
    DeviceRetrieveCapabilitiesResponse,
    DeviceSetNameResponse,
    DeviceStateHistoryResponse,
    DeviceSummaryResponse,
    DeviceUpdateIdleTimeoutResponse,
    DeviceWaitReadyResponse,
)
```

Methods:

- <code title="post /devices">client.devices.<a href="./src/mobilerun_sdk/resources/devices/devices.py">create</a>(\*\*<a href="src/mobilerun_sdk/types/device_create_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/device_create_response.py">DeviceCreateResponse</a></code>
- <code title="get /devices/{deviceId}">client.devices.<a href="./src/mobilerun_sdk/resources/devices/devices.py">retrieve</a>(device_id) -> <a href="./src/mobilerun_sdk/types/device_retrieve_response.py">DeviceRetrieveResponse</a></code>
- <code title="get /devices">client.devices.<a href="./src/mobilerun_sdk/resources/devices/devices.py">list</a>(\*\*<a href="src/mobilerun_sdk/types/device_list_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/device_list_response.py">DeviceListResponse</a></code>
- <code title="get /devices/count">client.devices.<a href="./src/mobilerun_sdk/resources/devices/devices.py">count</a>() -> <a href="./src/mobilerun_sdk/types/device_count_response.py">DeviceCountResponse</a></code>
- <code title="get /devices/{deviceId}/fingerprint">client.devices.<a href="./src/mobilerun_sdk/resources/devices/devices.py">fingerprint</a>(device_id) -> <a href="./src/mobilerun_sdk/types/device_fingerprint_response.py">DeviceFingerprintResponse</a></code>
- <code title="post /devices/{deviceId}/reboot">client.devices.<a href="./src/mobilerun_sdk/resources/devices/devices.py">reboot</a>(device_id) -> None</code>
- <code title="post /devices/{deviceId}/reset">client.devices.<a href="./src/mobilerun_sdk/resources/devices/devices.py">reset</a>(device_id, \*\*<a href="src/mobilerun_sdk/types/device_reset_params.py">params</a>) -> None</code>
- <code title="post /devices/{deviceId}/resume">client.devices.<a href="./src/mobilerun_sdk/resources/devices/devices.py">resume</a>(device_id) -> None</code>
- <code title="get /devices/{deviceId}/capabilities">client.devices.<a href="./src/mobilerun_sdk/resources/devices/devices.py">retrieve_capabilities</a>(device_id) -> <a href="./src/mobilerun_sdk/types/device_retrieve_capabilities_response.py">DeviceRetrieveCapabilitiesResponse</a></code>
- <code title="put /devices/{deviceId}/name">client.devices.<a href="./src/mobilerun_sdk/resources/devices/devices.py">set_name</a>(device_id, \*\*<a href="src/mobilerun_sdk/types/device_set_name_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/device_set_name_response.py">DeviceSetNameResponse</a></code>
- <code title="get /devices/state-history">client.devices.<a href="./src/mobilerun_sdk/resources/devices/devices.py">state_history</a>(\*\*<a href="src/mobilerun_sdk/types/device_state_history_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/device_state_history_response.py">DeviceStateHistoryResponse</a></code>
- <code title="post /devices/{deviceId}/stop">client.devices.<a href="./src/mobilerun_sdk/resources/devices/devices.py">stop</a>(device_id) -> None</code>
- <code title="get /devices/summary">client.devices.<a href="./src/mobilerun_sdk/resources/devices/devices.py">summary</a>(\*\*<a href="src/mobilerun_sdk/types/device_summary_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/device_summary_response.py">DeviceSummaryResponse</a></code>
- <code title="delete /devices/{deviceId}">client.devices.<a href="./src/mobilerun_sdk/resources/devices/devices.py">terminate</a>(device_id, \*\*<a href="src/mobilerun_sdk/types/device_terminate_params.py">params</a>) -> None</code>
- <code title="put /devices/{deviceId}/idle-timeout">client.devices.<a href="./src/mobilerun_sdk/resources/devices/devices.py">update_idle_timeout</a>(device_id, \*\*<a href="src/mobilerun_sdk/types/device_update_idle_timeout_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/device_update_idle_timeout_response.py">DeviceUpdateIdleTimeoutResponse</a></code>
- <code title="get /devices/{deviceId}/wait">client.devices.<a href="./src/mobilerun_sdk/resources/devices/devices.py">wait_ready</a>(device_id) -> <a href="./src/mobilerun_sdk/types/device_wait_ready_response.py">DeviceWaitReadyResponse</a></code>

## IdleTimeout

Types:

```python
from mobilerun_sdk.types.devices import IdleTimeoutRetrieveResponse, IdleTimeoutUpdateResponse
```

Methods:

- <code title="get /devices/idle-timeout">client.devices.idle_timeout.<a href="./src/mobilerun_sdk/resources/devices/idle_timeout.py">retrieve</a>() -> <a href="./src/mobilerun_sdk/types/devices/idle_timeout_retrieve_response.py">IdleTimeoutRetrieveResponse</a></code>
- <code title="put /devices/idle-timeout">client.devices.idle_timeout.<a href="./src/mobilerun_sdk/resources/devices/idle_timeout.py">update</a>(\*\*<a href="src/mobilerun_sdk/types/devices/idle_timeout_update_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/devices/idle_timeout_update_response.py">IdleTimeoutUpdateResponse</a></code>

## Actions

Types:

```python
from mobilerun_sdk.types.devices import ActionOverlayVisibleResponse
```

Methods:

- <code title="post /devices/{deviceId}/global">client.devices.actions.<a href="./src/mobilerun_sdk/resources/devices/actions.py">global\_</a>(device_id, \*\*<a href="src/mobilerun_sdk/types/devices/action_global_params.py">params</a>) -> None</code>
- <code title="get /devices/{deviceId}/overlay">client.devices.actions.<a href="./src/mobilerun_sdk/resources/devices/actions.py">overlay_visible</a>(device_id) -> <a href="./src/mobilerun_sdk/types/devices/action_overlay_visible_response.py">ActionOverlayVisibleResponse</a></code>
- <code title="post /devices/{deviceId}/overlay">client.devices.actions.<a href="./src/mobilerun_sdk/resources/devices/actions.py">set_overlay_visible</a>(device_id, \*\*<a href="src/mobilerun_sdk/types/devices/action_set_overlay_visible_params.py">params</a>) -> None</code>
- <code title="post /devices/{deviceId}/swipe">client.devices.actions.<a href="./src/mobilerun_sdk/resources/devices/actions.py">swipe</a>(device_id, \*\*<a href="src/mobilerun_sdk/types/devices/action_swipe_params.py">params</a>) -> None</code>
- <code title="post /devices/{deviceId}/tap">client.devices.actions.<a href="./src/mobilerun_sdk/resources/devices/actions.py">tap</a>(device_id, \*\*<a href="src/mobilerun_sdk/types/devices/action_tap_params.py">params</a>) -> None</code>

## Apps

Types:

```python
from mobilerun_sdk.types.devices import AppListResponse, AppListInstallsResponse
```

Methods:

- <code title="get /devices/{deviceId}/apps">client.devices.apps.<a href="./src/mobilerun_sdk/resources/devices/apps.py">list</a>(device_id, \*\*<a href="src/mobilerun_sdk/types/devices/app_list_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/devices/app_list_response.py">Optional[AppListResponse]</a></code>
- <code title="delete /devices/{deviceId}/apps/{packageName}">client.devices.apps.<a href="./src/mobilerun_sdk/resources/devices/apps.py">delete</a>(package_name, \*, device_id) -> None</code>
- <code title="put /devices/{deviceId}/apps/{packageName}/permissions/{permission}">client.devices.apps.<a href="./src/mobilerun_sdk/resources/devices/apps.py">grant_permission</a>(permission, \*, device_id, package_name) -> None</code>
- <code title="post /devices/{deviceId}/apps">client.devices.apps.<a href="./src/mobilerun_sdk/resources/devices/apps.py">install</a>(device_id, \*\*<a href="src/mobilerun_sdk/types/devices/app_install_params.py">params</a>) -> None</code>
- <code title="get /devices/{deviceId}/apps/installs">client.devices.apps.<a href="./src/mobilerun_sdk/resources/devices/apps.py">list_installs</a>(device_id) -> <a href="./src/mobilerun_sdk/types/devices/app_list_installs_response.py">AppListInstallsResponse</a></code>
- <code title="delete /devices/{deviceId}/apps/{packageName}/permissions/{permission}">client.devices.apps.<a href="./src/mobilerun_sdk/resources/devices/apps.py">revoke_permission</a>(permission, \*, device_id, package_name) -> None</code>
- <code title="put /devices/{deviceId}/apps/{packageName}">client.devices.apps.<a href="./src/mobilerun_sdk/resources/devices/apps.py">start</a>(package_name, \*, device_id, \*\*<a href="src/mobilerun_sdk/types/devices/app_start_params.py">params</a>) -> None</code>
- <code title="patch /devices/{deviceId}/apps/{packageName}">client.devices.apps.<a href="./src/mobilerun_sdk/resources/devices/apps.py">stop</a>(package_name, \*, device_id, \*\*<a href="src/mobilerun_sdk/types/devices/app_stop_params.py">params</a>) -> None</code>

## Elements

Types:

```python
from mobilerun_sdk.types.devices import ElementFindResult, ElementMatch
```

Methods:

- <code title="post /devices/{deviceId}/elements/find">client.devices.elements.<a href="./src/mobilerun_sdk/resources/devices/elements.py">find</a>(device_id, \*\*<a href="src/mobilerun_sdk/types/devices/element_find_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/devices/element_find_result.py">ElementFindResult</a></code>

## Esim

Types:

```python
from mobilerun_sdk.types.devices import EsimListResponse, EsimActivateResponse, EsimStatusResponse
```

Methods:

- <code title="get /devices/{deviceId}/esim">client.devices.esim.<a href="./src/mobilerun_sdk/resources/devices/esim/esim.py">list</a>(device_id) -> <a href="./src/mobilerun_sdk/types/devices/esim_list_response.py">Optional[EsimListResponse]</a></code>
- <code title="post /devices/{deviceId}/esim">client.devices.esim.<a href="./src/mobilerun_sdk/resources/devices/esim/esim.py">activate</a>(device_id, \*\*<a href="src/mobilerun_sdk/types/devices/esim_activate_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/devices/esim_activate_response.py">EsimActivateResponse</a></code>
- <code title="put /devices/{deviceId}/esim">client.devices.esim.<a href="./src/mobilerun_sdk/resources/devices/esim/esim.py">enable</a>(device_id, \*\*<a href="src/mobilerun_sdk/types/devices/esim_enable_params.py">params</a>) -> None</code>
- <code title="delete /devices/{deviceId}/esim">client.devices.esim.<a href="./src/mobilerun_sdk/resources/devices/esim/esim.py">remove</a>(device_id, \*\*<a href="src/mobilerun_sdk/types/devices/esim_remove_params.py">params</a>) -> None</code>
- <code title="put /devices/{deviceId}/esim/roaming">client.devices.esim.<a href="./src/mobilerun_sdk/resources/devices/esim/esim.py">set_roaming</a>(device_id, \*\*<a href="src/mobilerun_sdk/types/devices/esim_set_roaming_params.py">params</a>) -> None</code>
- <code title="get /devices/{deviceId}/esim/status">client.devices.esim.<a href="./src/mobilerun_sdk/resources/devices/esim/esim.py">status</a>(device_id) -> <a href="./src/mobilerun_sdk/types/devices/esim_status_response.py">Optional[EsimStatusResponse]</a></code>

### Apn

Types:

```python
from mobilerun_sdk.types.devices.esim import ApnListResponse
```

Methods:

- <code title="get /devices/{deviceId}/esim/apn">client.devices.esim.apn.<a href="./src/mobilerun_sdk/resources/devices/esim/apn.py">list</a>(device_id) -> <a href="./src/mobilerun_sdk/types/devices/esim/apn_list_response.py">Optional[ApnListResponse]</a></code>
- <code title="put /devices/{deviceId}/esim/apn">client.devices.esim.apn.<a href="./src/mobilerun_sdk/resources/devices/esim/apn.py">select</a>(device_id, \*\*<a href="src/mobilerun_sdk/types/devices/esim/apn_select_params.py">params</a>) -> None</code>
- <code title="post /devices/{deviceId}/esim/apn">client.devices.esim.apn.<a href="./src/mobilerun_sdk/resources/devices/esim/apn.py">set</a>(device_id, \*\*<a href="src/mobilerun_sdk/types/devices/esim/apn_set_params.py">params</a>) -> None</code>

## Files

Types:

```python
from mobilerun_sdk.types.devices import FileListResponse, FileDownloadResponse
```

Methods:

- <code title="get /devices/{deviceId}/files">client.devices.files.<a href="./src/mobilerun_sdk/resources/devices/files.py">list</a>(device_id, \*\*<a href="src/mobilerun_sdk/types/devices/file_list_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/devices/file_list_response.py">FileListResponse</a></code>
- <code title="delete /devices/{deviceId}/files">client.devices.files.<a href="./src/mobilerun_sdk/resources/devices/files.py">delete</a>(device_id, \*\*<a href="src/mobilerun_sdk/types/devices/file_delete_params.py">params</a>) -> None</code>
- <code title="get /devices/{deviceId}/files/download">client.devices.files.<a href="./src/mobilerun_sdk/resources/devices/files.py">download</a>(device_id, \*\*<a href="src/mobilerun_sdk/types/devices/file_download_params.py">params</a>) -> str</code>
- <code title="post /devices/{deviceId}/files">client.devices.files.<a href="./src/mobilerun_sdk/resources/devices/files.py">upload</a>(device_id, \*\*<a href="src/mobilerun_sdk/types/devices/file_upload_params.py">params</a>) -> None</code>

## Keyboard

Methods:

- <code title="delete /devices/{deviceId}/keyboard">client.devices.keyboard.<a href="./src/mobilerun_sdk/resources/devices/keyboard.py">clear</a>(device_id) -> None</code>
- <code title="put /devices/{deviceId}/keyboard">client.devices.keyboard.<a href="./src/mobilerun_sdk/resources/devices/keyboard.py">key</a>(device_id, \*\*<a href="src/mobilerun_sdk/types/devices/keyboard_key_params.py">params</a>) -> None</code>
- <code title="post /devices/{deviceId}/keyboard">client.devices.keyboard.<a href="./src/mobilerun_sdk/resources/devices/keyboard.py">write</a>(device_id, \*\*<a href="src/mobilerun_sdk/types/devices/keyboard_write_params.py">params</a>) -> None</code>

## Location

Methods:

- <code title="get /devices/{deviceId}/location">client.devices.location.<a href="./src/mobilerun_sdk/resources/devices/location.py">get</a>(device_id) -> <a href="./src/mobilerun_sdk/types/shared/location.py">Location</a></code>
- <code title="delete /devices/{deviceId}/location">client.devices.location.<a href="./src/mobilerun_sdk/resources/devices/location.py">reset</a>(device_id) -> None</code>
- <code title="post /devices/{deviceId}/location">client.devices.location.<a href="./src/mobilerun_sdk/resources/devices/location.py">set</a>(device_id, \*\*<a href="src/mobilerun_sdk/types/devices/location_set_params.py">params</a>) -> None</code>

## Packages

Types:

```python
from mobilerun_sdk.types.devices import PackageListResponse
```

Methods:

- <code title="get /devices/{deviceId}/packages">client.devices.packages.<a href="./src/mobilerun_sdk/resources/devices/packages.py">list</a>(device_id, \*\*<a href="src/mobilerun_sdk/types/devices/package_list_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/devices/package_list_response.py">Optional[PackageListResponse]</a></code>

## Profile

Methods:

- <code title="put /devices/{deviceId}/profile">client.devices.profile.<a href="./src/mobilerun_sdk/resources/devices/profile.py">update</a>(device_id, \*\*<a href="src/mobilerun_sdk/types/devices/profile_update_params.py">params</a>) -> None</code>

## Proxy

Types:

```python
from mobilerun_sdk.types.devices import ProxyStatusResponse
```

Methods:

- <code title="post /devices/{deviceId}/proxy">client.devices.proxy.<a href="./src/mobilerun_sdk/resources/devices/proxy.py">connect</a>(device_id, \*\*<a href="src/mobilerun_sdk/types/devices/proxy_connect_params.py">params</a>) -> None</code>
- <code title="delete /devices/{deviceId}/proxy">client.devices.proxy.<a href="./src/mobilerun_sdk/resources/devices/proxy.py">disconnect</a>(device_id) -> None</code>
- <code title="get /devices/{deviceId}/proxy">client.devices.proxy.<a href="./src/mobilerun_sdk/resources/devices/proxy.py">status</a>(device_id) -> <a href="./src/mobilerun_sdk/types/devices/proxy_status_response.py">ProxyStatusResponse</a></code>

## Screenshots

Types:

```python
from mobilerun_sdk.types.devices import (
    ScreenshotListResponse,
    ScreenshotCaptureResponse,
    ScreenshotListAllResponse,
    ScreenshotSaveResponse,
)
```

Methods:

- <code title="get /devices/{deviceId}/screenshots">client.devices.screenshots.<a href="./src/mobilerun_sdk/resources/devices/screenshots.py">list</a>(device_id, \*\*<a href="src/mobilerun_sdk/types/devices/screenshot_list_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/devices/screenshot_list_response.py">ScreenshotListResponse</a></code>
- <code title="delete /devices/{deviceId}/screenshots/{screenshotId}">client.devices.screenshots.<a href="./src/mobilerun_sdk/resources/devices/screenshots.py">delete</a>(screenshot_id, \*, device_id) -> None</code>
- <code title="post /devices/{deviceId}/screenshots">client.devices.screenshots.<a href="./src/mobilerun_sdk/resources/devices/screenshots.py">capture</a>(device_id, \*\*<a href="src/mobilerun_sdk/types/devices/screenshot_capture_params.py">params</a>) -> str</code>
- <code title="get /devices/{deviceId}/screenshots/{screenshotId}/image">client.devices.screenshots.<a href="./src/mobilerun_sdk/resources/devices/screenshots.py">image</a>(screenshot_id, \*, device_id) -> None</code>
- <code title="get /devices/screenshots">client.devices.screenshots.<a href="./src/mobilerun_sdk/resources/devices/screenshots.py">list_all</a>(\*\*<a href="src/mobilerun_sdk/types/devices/screenshot_list_all_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/devices/screenshot_list_all_response.py">ScreenshotListAllResponse</a></code>
- <code title="post /devices/{deviceId}/screenshots/save">client.devices.screenshots.<a href="./src/mobilerun_sdk/resources/devices/screenshots.py">save</a>(device_id, \*\*<a href="src/mobilerun_sdk/types/devices/screenshot_save_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/devices/screenshot_save_response.py">ScreenshotSaveResponse</a></code>

## State

Types:

```python
from mobilerun_sdk.types.devices import (
    A11YNode,
    StateScreenshotResponse,
    StateTimeResponse,
    StateUiResponse,
)
```

Methods:

- <code title="get /devices/{deviceId}/screenshot">client.devices.state.<a href="./src/mobilerun_sdk/resources/devices/state.py">screenshot</a>(device_id, \*\*<a href="src/mobilerun_sdk/types/devices/state_screenshot_params.py">params</a>) -> str</code>
- <code title="get /devices/{deviceId}/time">client.devices.state.<a href="./src/mobilerun_sdk/resources/devices/state.py">time</a>(device_id) -> str</code>
- <code title="get /devices/{deviceId}/ui-state">client.devices.state.<a href="./src/mobilerun_sdk/resources/devices/state.py">ui</a>(device_id, \*\*<a href="src/mobilerun_sdk/types/devices/state_ui_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/devices/state_ui_response.py">StateUiResponse</a></code>

## Tasks

Types:

```python
from mobilerun_sdk.types.devices import TaskListResponse
```

Methods:

- <code title="get /devices/{deviceId}/tasks">client.devices.tasks.<a href="./src/mobilerun_sdk/resources/devices/tasks.py">list</a>(device_id, \*\*<a href="src/mobilerun_sdk/types/devices/task_list_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/devices/task_list_response.py">TaskListResponse</a></code>

## Clipboard

Types:

```python
from mobilerun_sdk.types.devices import ClipboardGetResponse
```

Methods:

- <code title="get /devices/{deviceId}/clipboard">client.devices.clipboard.<a href="./src/mobilerun_sdk/resources/devices/clipboard.py">get</a>(device_id) -> <a href="./src/mobilerun_sdk/types/devices/clipboard_get_response.py">ClipboardGetResponse</a></code>
- <code title="post /devices/{deviceId}/clipboard">client.devices.clipboard.<a href="./src/mobilerun_sdk/resources/devices/clipboard.py">set</a>(device_id, \*\*<a href="src/mobilerun_sdk/types/devices/clipboard_set_params.py">params</a>) -> None</code>

## Timezone

Types:

```python
from mobilerun_sdk.types.devices import TimezoneGetResponse
```

Methods:

- <code title="get /devices/{deviceId}/timezone">client.devices.timezone.<a href="./src/mobilerun_sdk/resources/devices/timezone.py">get</a>(device_id) -> <a href="./src/mobilerun_sdk/types/devices/timezone_get_response.py">TimezoneGetResponse</a></code>
- <code title="post /devices/{deviceId}/timezone">client.devices.timezone.<a href="./src/mobilerun_sdk/resources/devices/timezone.py">set</a>(device_id, \*\*<a href="src/mobilerun_sdk/types/devices/timezone_set_params.py">params</a>) -> None</code>

## Language

Types:

```python
from mobilerun_sdk.types.devices import LanguageGetResponse
```

Methods:

- <code title="get /devices/{deviceId}/language">client.devices.language.<a href="./src/mobilerun_sdk/resources/devices/language.py">get</a>(device_id) -> <a href="./src/mobilerun_sdk/types/devices/language_get_response.py">LanguageGetResponse</a></code>
- <code title="post /devices/{deviceId}/language">client.devices.language.<a href="./src/mobilerun_sdk/resources/devices/language.py">set</a>(device_id, \*\*<a href="src/mobilerun_sdk/types/devices/language_set_params.py">params</a>) -> None</code>

## DeepLink

Methods:

- <code title="post /devices/{deviceId}/apps/open-deep-link">client.devices.deep_link.<a href="./src/mobilerun_sdk/resources/devices/deep_link.py">execute_deep_link</a>(device_id, \*\*<a href="src/mobilerun_sdk/types/devices/deep_link_execute_deep_link_params.py">params</a>) -> None</code>

## Browser

Types:

```python
from mobilerun_sdk.types.devices import BrowserExecuteScriptResponse
```

Methods:

- <code title="post /devices/{deviceId}/browser/execute-script">client.devices.browser.<a href="./src/mobilerun_sdk/resources/devices/browser.py">execute_script</a>(device_id, \*\*<a href="src/mobilerun_sdk/types/devices/browser_execute_script_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/devices/browser_execute_script_response.py">BrowserExecuteScriptResponse</a></code>

## Kiosk

Methods:

- <code title="delete /devices/{deviceId}/kiosk">client.devices.kiosk.<a href="./src/mobilerun_sdk/resources/devices/kiosk.py">disable</a>(device_id) -> None</code>
- <code title="put /devices/{deviceId}/kiosk">client.devices.kiosk.<a href="./src/mobilerun_sdk/resources/devices/kiosk.py">enable</a>(device_id, \*\*<a href="src/mobilerun_sdk/types/devices/kiosk_enable_params.py">params</a>) -> None</code>

## Recordings

Types:

```python
from mobilerun_sdk.types.devices import (
    RecordingListResponse,
    RecordingListAllResponse,
    RecordingScreenshotsResponse,
    RecordingStartResponse,
    RecordingStatusResponse,
    RecordingStopResponse,
)
```

Methods:

- <code title="get /devices/{deviceId}/recordings">client.devices.recordings.<a href="./src/mobilerun_sdk/resources/devices/recordings.py">list</a>(device_id, \*\*<a href="src/mobilerun_sdk/types/devices/recording_list_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/devices/recording_list_response.py">Optional[RecordingListResponse]</a></code>
- <code title="delete /devices/{deviceId}/recordings/{recordingId}">client.devices.recordings.<a href="./src/mobilerun_sdk/resources/devices/recordings.py">delete</a>(recording_id, \*, device_id) -> None</code>
- <code title="get /devices/recordings">client.devices.recordings.<a href="./src/mobilerun_sdk/resources/devices/recordings.py">list_all</a>(\*\*<a href="src/mobilerun_sdk/types/devices/recording_list_all_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/devices/recording_list_all_response.py">RecordingListAllResponse</a></code>
- <code title="get /devices/{deviceId}/recordings/{recordingId}/screenshots">client.devices.recordings.<a href="./src/mobilerun_sdk/resources/devices/recordings.py">screenshots</a>(recording_id, \*, device_id) -> <a href="./src/mobilerun_sdk/types/devices/recording_screenshots_response.py">Optional[RecordingScreenshotsResponse]</a></code>
- <code title="post /devices/{deviceId}/recordings">client.devices.recordings.<a href="./src/mobilerun_sdk/resources/devices/recordings.py">start</a>(device_id, \*\*<a href="src/mobilerun_sdk/types/devices/recording_start_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/devices/recording_start_response.py">RecordingStartResponse</a></code>
- <code title="get /devices/{deviceId}/recordings/{recordingId}">client.devices.recordings.<a href="./src/mobilerun_sdk/resources/devices/recordings.py">status</a>(recording_id, \*, device_id) -> <a href="./src/mobilerun_sdk/types/devices/recording_status_response.py">RecordingStatusResponse</a></code>
- <code title="post /devices/{deviceId}/recordings/{recordingId}">client.devices.recordings.<a href="./src/mobilerun_sdk/resources/devices/recordings.py">stop</a>(recording_id, \*, device_id) -> <a href="./src/mobilerun_sdk/types/devices/recording_stop_response.py">RecordingStopResponse</a></code>
- <code title="get /devices/{deviceId}/recordings/{recordingId}/trajectory">client.devices.recordings.<a href="./src/mobilerun_sdk/resources/devices/recordings.py">trajectory</a>(recording_id, \*, device_id) -> None</code>
- <code title="get /devices/{deviceId}/recordings/{recordingId}/video">client.devices.recordings.<a href="./src/mobilerun_sdk/resources/devices/recordings.py">video</a>(recording_id, \*, device_id) -> None</code>

## TrafficSessions

Types:

```python
from mobilerun_sdk.types.devices import (
    TrafficSessionCreateResponse,
    TrafficSessionRetrieveResponse,
    TrafficSessionListResponse,
    TrafficSessionDeleteResponse,
)
```

Methods:

- <code title="post /devices/{deviceId}/traffic/sessions">client.devices.traffic_sessions.<a href="./src/mobilerun_sdk/resources/devices/traffic_sessions.py">create</a>(device_id, \*\*<a href="src/mobilerun_sdk/types/devices/traffic_session_create_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/devices/traffic_session_create_response.py">TrafficSessionCreateResponse</a></code>
- <code title="get /devices/{deviceId}/traffic/sessions/{sessionId}">client.devices.traffic_sessions.<a href="./src/mobilerun_sdk/resources/devices/traffic_sessions.py">retrieve</a>(session_id, \*, device_id) -> <a href="./src/mobilerun_sdk/types/devices/traffic_session_retrieve_response.py">TrafficSessionRetrieveResponse</a></code>
- <code title="get /devices/{deviceId}/traffic/sessions">client.devices.traffic_sessions.<a href="./src/mobilerun_sdk/resources/devices/traffic_sessions.py">list</a>(device_id, \*\*<a href="src/mobilerun_sdk/types/devices/traffic_session_list_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/devices/traffic_session_list_response.py">TrafficSessionListResponse</a></code>
- <code title="delete /devices/{deviceId}/traffic/sessions/{sessionId}">client.devices.traffic_sessions.<a href="./src/mobilerun_sdk/resources/devices/traffic_sessions.py">delete</a>(session_id, \*, device_id) -> <a href="./src/mobilerun_sdk/types/devices/traffic_session_delete_response.py">TrafficSessionDeleteResponse</a></code>

# StreamTokens

Types:

```python
from mobilerun_sdk.types import StreamTokenCreateResponse
```

Methods:

- <code title="post /identity/stream-keys">client.stream_tokens.<a href="./src/mobilerun_sdk/resources/stream_tokens.py">create</a>(\*\*<a href="src/mobilerun_sdk/types/stream_token_create_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/stream_token_create_response.py">StreamTokenCreateResponse</a></code>
- <code title="delete /identity/stream-keys/{id}">client.stream_tokens.<a href="./src/mobilerun_sdk/resources/stream_tokens.py">delete</a>(id) -> None</code>

# Identity

Types:

```python
from mobilerun_sdk.types import IdentityMeResponse
```

Methods:

- <code title="get /identity/me">client.identity.<a href="./src/mobilerun_sdk/resources/identity.py">me</a>() -> <a href="./src/mobilerun_sdk/types/identity_me_response.py">IdentityMeResponse</a></code>

# Models

Types:

```python
from mobilerun_sdk.types import ModelListResponse
```

Methods:

- <code title="get /models">client.models.<a href="./src/mobilerun_sdk/resources/models.py">list</a>() -> <a href="./src/mobilerun_sdk/types/model_list_response.py">ModelListResponse</a></code>

# Proxies

Types:

```python
from mobilerun_sdk.types import (
    ProxyCreateResponse,
    ProxyRetrieveResponse,
    ProxyUpdateResponse,
    ProxyListResponse,
    ProxyDeleteResponse,
)
```

Methods:

- <code title="post /proxies">client.proxies.<a href="./src/mobilerun_sdk/resources/proxies.py">create</a>(\*\*<a href="src/mobilerun_sdk/types/proxy_create_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/proxy_create_response.py">ProxyCreateResponse</a></code>
- <code title="get /proxies/{proxyId}">client.proxies.<a href="./src/mobilerun_sdk/resources/proxies.py">retrieve</a>(proxy_id) -> <a href="./src/mobilerun_sdk/types/proxy_retrieve_response.py">ProxyRetrieveResponse</a></code>
- <code title="put /proxies/{proxyId}">client.proxies.<a href="./src/mobilerun_sdk/resources/proxies.py">update</a>(proxy_id, \*\*<a href="src/mobilerun_sdk/types/proxy_update_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/proxy_update_response.py">ProxyUpdateResponse</a></code>
- <code title="get /proxies">client.proxies.<a href="./src/mobilerun_sdk/resources/proxies.py">list</a>(\*\*<a href="src/mobilerun_sdk/types/proxy_list_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/proxy_list_response.py">ProxyListResponse</a></code>
- <code title="delete /proxies/{proxyId}">client.proxies.<a href="./src/mobilerun_sdk/resources/proxies.py">delete</a>(proxy_id) -> <a href="./src/mobilerun_sdk/types/proxy_delete_response.py">ProxyDeleteResponse</a></code>

# Compute

## Functions

Types:

```python
from mobilerun_sdk.types.compute import (
    FunctionSource,
    ServerlessFunction,
    FunctionCreateResponse,
    FunctionRetrieveResponse,
    FunctionUpdateResponse,
    FunctionListResponse,
    FunctionRuntimesResponse,
    FunctionSourceResponse,
)
```

Methods:

- <code title="post /compute/functions">client.compute.functions.<a href="./src/mobilerun_sdk/resources/compute/functions/functions.py">create</a>(\*\*<a href="src/mobilerun_sdk/types/compute/function_create_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/compute/function_create_response.py">FunctionCreateResponse</a></code>
- <code title="get /compute/functions/{functionId}">client.compute.functions.<a href="./src/mobilerun_sdk/resources/compute/functions/functions.py">retrieve</a>(function_id) -> <a href="./src/mobilerun_sdk/types/compute/function_retrieve_response.py">FunctionRetrieveResponse</a></code>
- <code title="patch /compute/functions/{functionId}">client.compute.functions.<a href="./src/mobilerun_sdk/resources/compute/functions/functions.py">update</a>(function_id, \*\*<a href="src/mobilerun_sdk/types/compute/function_update_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/compute/function_update_response.py">FunctionUpdateResponse</a></code>
- <code title="get /compute/functions">client.compute.functions.<a href="./src/mobilerun_sdk/resources/compute/functions/functions.py">list</a>(\*\*<a href="src/mobilerun_sdk/types/compute/function_list_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/compute/function_list_response.py">FunctionListResponse</a></code>
- <code title="delete /compute/functions/{functionId}">client.compute.functions.<a href="./src/mobilerun_sdk/resources/compute/functions/functions.py">delete</a>(function_id) -> None</code>
- <code title="get /compute/functions/runtimes">client.compute.functions.<a href="./src/mobilerun_sdk/resources/compute/functions/functions.py">runtimes</a>() -> <a href="./src/mobilerun_sdk/types/compute/function_runtimes_response.py">FunctionRuntimesResponse</a></code>
- <code title="get /compute/functions/{functionId}/source">client.compute.functions.<a href="./src/mobilerun_sdk/resources/compute/functions/functions.py">source</a>(function_id, \*\*<a href="src/mobilerun_sdk/types/compute/function_source_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/compute/function_source_response.py">FunctionSourceResponse</a></code>

### Validations

Types:

```python
from mobilerun_sdk.types.compute.functions import (
    FunctionValidation,
    ValidationCreateResponse,
    ValidationRetrieveResponse,
)
```

Methods:

- <code title="post /compute/functions/validations">client.compute.functions.validations.<a href="./src/mobilerun_sdk/resources/compute/functions/validations.py">create</a>(\*\*<a href="src/mobilerun_sdk/types/compute/functions/validation_create_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/compute/functions/validation_create_response.py">ValidationCreateResponse</a></code>
- <code title="get /compute/functions/validations/{validationId}">client.compute.functions.validations.<a href="./src/mobilerun_sdk/resources/compute/functions/validations.py">retrieve</a>(validation_id, \*\*<a href="src/mobilerun_sdk/types/compute/functions/validation_retrieve_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/compute/functions/validation_retrieve_response.py">ValidationRetrieveResponse</a></code>

### Versions

Types:

```python
from mobilerun_sdk.types.compute.functions import (
    VersionCreateResponse,
    VersionRetrieveResponse,
    VersionListResponse,
)
```

Methods:

- <code title="post /compute/functions/{functionId}/versions">client.compute.functions.versions.<a href="./src/mobilerun_sdk/resources/compute/functions/versions.py">create</a>(function_id, \*\*<a href="src/mobilerun_sdk/types/compute/functions/version_create_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/compute/functions/version_create_response.py">VersionCreateResponse</a></code>
- <code title="get /compute/functions/{functionId}/versions/{version}">client.compute.functions.versions.<a href="./src/mobilerun_sdk/resources/compute/functions/versions.py">retrieve</a>(version, \*, function_id) -> <a href="./src/mobilerun_sdk/types/compute/functions/version_retrieve_response.py">VersionRetrieveResponse</a></code>
- <code title="get /compute/functions/{functionId}/versions">client.compute.functions.versions.<a href="./src/mobilerun_sdk/resources/compute/functions/versions.py">list</a>(function_id, \*\*<a href="src/mobilerun_sdk/types/compute/functions/version_list_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/compute/functions/version_list_response.py">VersionListResponse</a></code>
- <code title="delete /compute/functions/{functionId}/versions/{version}">client.compute.functions.versions.<a href="./src/mobilerun_sdk/resources/compute/functions/versions.py">delete</a>(version, \*, function_id) -> None</code>

### Runs

Types:

```python
from mobilerun_sdk.types.compute.functions import RunCreateResponse, RunListResponse
```

Methods:

- <code title="post /compute/functions/{functionId}/runs">client.compute.functions.runs.<a href="./src/mobilerun_sdk/resources/compute/functions/runs.py">create</a>(function_id, \*\*<a href="src/mobilerun_sdk/types/compute/functions/run_create_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/compute/functions/run_create_response.py">RunCreateResponse</a></code>
- <code title="get /compute/functions/{functionId}/runs">client.compute.functions.runs.<a href="./src/mobilerun_sdk/resources/compute/functions/runs.py">list</a>(function_id, \*\*<a href="src/mobilerun_sdk/types/compute/functions/run_list_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/compute/functions/run_list_response.py">RunListResponse</a></code>

## Runs

Types:

```python
from mobilerun_sdk.types.compute import (
    RunRetrieveResponse,
    RunListResponse,
    RunCancelResponse,
    RunLogsResponse,
)
```

Methods:

- <code title="get /compute/runs/{runId}">client.compute.runs.<a href="./src/mobilerun_sdk/resources/compute/runs.py">retrieve</a>(run_id, \*\*<a href="src/mobilerun_sdk/types/compute/run_retrieve_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/compute/run_retrieve_response.py">RunRetrieveResponse</a></code>
- <code title="get /compute/runs">client.compute.runs.<a href="./src/mobilerun_sdk/resources/compute/runs.py">list</a>(\*\*<a href="src/mobilerun_sdk/types/compute/run_list_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/compute/run_list_response.py">RunListResponse</a></code>
- <code title="post /compute/runs/{runId}/cancel">client.compute.runs.<a href="./src/mobilerun_sdk/resources/compute/runs.py">cancel</a>(run_id) -> <a href="./src/mobilerun_sdk/types/compute/run_cancel_response.py">RunCancelResponse</a></code>
- <code title="get /compute/runs/{runId}/logs">client.compute.runs.<a href="./src/mobilerun_sdk/resources/compute/runs.py">logs</a>(run_id) -> <a href="./src/mobilerun_sdk/types/compute/run_logs_response.py">RunLogsResponse</a></code>

## Sandboxes

Types:

```python
from mobilerun_sdk.types.compute import (
    SandboxCreateResponse,
    SandboxRetrieveResponse,
    SandboxListResponse,
    SandboxDeleteResponse,
    SandboxExecResponse,
)
```

Methods:

- <code title="post /compute/sandboxes">client.compute.sandboxes.<a href="./src/mobilerun_sdk/resources/compute/sandboxes/sandboxes.py">create</a>(\*\*<a href="src/mobilerun_sdk/types/compute/sandbox_create_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/compute/sandbox_create_response.py">SandboxCreateResponse</a></code>
- <code title="get /compute/sandboxes/{sandboxId}">client.compute.sandboxes.<a href="./src/mobilerun_sdk/resources/compute/sandboxes/sandboxes.py">retrieve</a>(sandbox_id) -> <a href="./src/mobilerun_sdk/types/compute/sandbox_retrieve_response.py">SandboxRetrieveResponse</a></code>
- <code title="get /compute/sandboxes">client.compute.sandboxes.<a href="./src/mobilerun_sdk/resources/compute/sandboxes/sandboxes.py">list</a>(\*\*<a href="src/mobilerun_sdk/types/compute/sandbox_list_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/compute/sandbox_list_response.py">SandboxListResponse</a></code>
- <code title="delete /compute/sandboxes/{sandboxId}">client.compute.sandboxes.<a href="./src/mobilerun_sdk/resources/compute/sandboxes/sandboxes.py">delete</a>(sandbox_id) -> <a href="./src/mobilerun_sdk/types/compute/sandbox_delete_response.py">SandboxDeleteResponse</a></code>
- <code title="post /compute/sandboxes/{sandboxId}/exec">client.compute.sandboxes.<a href="./src/mobilerun_sdk/resources/compute/sandboxes/sandboxes.py">exec</a>(sandbox_id, \*\*<a href="src/mobilerun_sdk/types/compute/sandbox_exec_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/compute/sandbox_exec_response.py">SandboxExecResponse</a></code>

### Commands

Types:

```python
from mobilerun_sdk.types.compute.sandboxes import CommandRetrieveResponse, CommandListResponse
```

Methods:

- <code title="get /compute/sandboxes/{sandboxId}/commands/{commandId}">client.compute.sandboxes.commands.<a href="./src/mobilerun_sdk/resources/compute/sandboxes/commands.py">retrieve</a>(command_id, \*, sandbox_id, \*\*<a href="src/mobilerun_sdk/types/compute/sandboxes/command_retrieve_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/compute/sandboxes/command_retrieve_response.py">CommandRetrieveResponse</a></code>
- <code title="get /compute/sandboxes/{sandboxId}/commands">client.compute.sandboxes.commands.<a href="./src/mobilerun_sdk/resources/compute/sandboxes/commands.py">list</a>(sandbox_id) -> <a href="./src/mobilerun_sdk/types/compute/sandboxes/command_list_response.py">CommandListResponse</a></code>

### Files

Methods:

- <code title="get /compute/sandboxes/{sandboxId}/files">client.compute.sandboxes.files.<a href="./src/mobilerun_sdk/resources/compute/sandboxes/files.py">retrieve</a>(sandbox_id, \*\*<a href="src/mobilerun_sdk/types/compute/sandboxes/file_retrieve_params.py">params</a>) -> BinaryAPIResponse</code>
- <code title="put /compute/sandboxes/{sandboxId}/files">client.compute.sandboxes.files.<a href="./src/mobilerun_sdk/resources/compute/sandboxes/files.py">upload</a>(sandbox_id, body, \*\*<a href="src/mobilerun_sdk/types/compute/sandboxes/file_upload_params.py">params</a>) -> None</code>

# Connect

## Countries

Types:

```python
from mobilerun_sdk.types.connect import CountryListResponse
```

Methods:

- <code title="get /connect/countries">client.connect.countries.<a href="./src/mobilerun_sdk/resources/connect/countries.py">list</a>(\*\*<a href="src/mobilerun_sdk/types/connect/country_list_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/connect/country_list_response.py">CountryListResponse</a></code>

## Proxies

Types:

```python
from mobilerun_sdk.types.connect import (
    ProxyRetrieveResponse,
    ProxyUpdateResponse,
    ProxyListResponse,
    ProxyBuyResponse,
    ProxyCheckoutResponse,
    ProxyEnsureHealthyResponse,
    ProxyListConnectionsResponse,
    ProxyPingResponse,
    ProxyQuotaResponse,
    ProxyRotateResponse,
)
```

Methods:

- <code title="get /connect/proxies/{id}">client.connect.proxies.<a href="./src/mobilerun_sdk/resources/connect/proxies.py">retrieve</a>(id) -> <a href="./src/mobilerun_sdk/types/connect/proxy_retrieve_response.py">ProxyRetrieveResponse</a></code>
- <code title="patch /connect/proxies/{id}">client.connect.proxies.<a href="./src/mobilerun_sdk/resources/connect/proxies.py">update</a>(id, \*\*<a href="src/mobilerun_sdk/types/connect/proxy_update_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/connect/proxy_update_response.py">ProxyUpdateResponse</a></code>
- <code title="get /connect/proxies">client.connect.proxies.<a href="./src/mobilerun_sdk/resources/connect/proxies.py">list</a>(\*\*<a href="src/mobilerun_sdk/types/connect/proxy_list_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/connect/proxy_list_response.py">ProxyListResponse</a></code>
- <code title="post /connect/proxies">client.connect.proxies.<a href="./src/mobilerun_sdk/resources/connect/proxies.py">buy</a>(\*\*<a href="src/mobilerun_sdk/types/connect/proxy_buy_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/connect/proxy_buy_response.py">ProxyBuyResponse</a></code>
- <code title="delete /connect/proxies/{id}">client.connect.proxies.<a href="./src/mobilerun_sdk/resources/connect/proxies.py">cancel</a>(id) -> None</code>
- <code title="post /connect/proxies/{id}/checkout">client.connect.proxies.<a href="./src/mobilerun_sdk/resources/connect/proxies.py">checkout</a>(id) -> <a href="./src/mobilerun_sdk/types/connect/proxy_checkout_response.py">ProxyCheckoutResponse</a></code>
- <code title="post /connect/proxies/{id}/ensure-healthy">client.connect.proxies.<a href="./src/mobilerun_sdk/resources/connect/proxies.py">ensure_healthy</a>(id) -> <a href="./src/mobilerun_sdk/types/connect/proxy_ensure_healthy_response.py">ProxyEnsureHealthyResponse</a></code>
- <code title="get /connect/proxies/{id}/connections">client.connect.proxies.<a href="./src/mobilerun_sdk/resources/connect/proxies.py">list_connections</a>(id, \*\*<a href="src/mobilerun_sdk/types/connect/proxy_list_connections_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/connect/proxy_list_connections_response.py">ProxyListConnectionsResponse</a></code>
- <code title="get /connect/proxies/{id}/ping">client.connect.proxies.<a href="./src/mobilerun_sdk/resources/connect/proxies.py">ping</a>(id) -> <a href="./src/mobilerun_sdk/types/connect/proxy_ping_response.py">ProxyPingResponse</a></code>
- <code title="get /connect/proxies/{id}/quota">client.connect.proxies.<a href="./src/mobilerun_sdk/resources/connect/proxies.py">quota</a>(id) -> <a href="./src/mobilerun_sdk/types/connect/proxy_quota_response.py">ProxyQuotaResponse</a></code>
- <code title="post /connect/proxies/{id}/rotate">client.connect.proxies.<a href="./src/mobilerun_sdk/resources/connect/proxies.py">rotate</a>(id) -> <a href="./src/mobilerun_sdk/types/connect/proxy_rotate_response.py">ProxyRotateResponse</a></code>

## Users

Types:

```python
from mobilerun_sdk.types.connect import (
    UserCreateResponse,
    UserRetrieveResponse,
    UserUpdateResponse,
    UserListResponse,
    UserListConnectionsResponse,
)
```

Methods:

- <code title="post /connect/users">client.connect.users.<a href="./src/mobilerun_sdk/resources/connect/users.py">create</a>(\*\*<a href="src/mobilerun_sdk/types/connect/user_create_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/connect/user_create_response.py">UserCreateResponse</a></code>
- <code title="get /connect/users/{id}">client.connect.users.<a href="./src/mobilerun_sdk/resources/connect/users.py">retrieve</a>(id) -> <a href="./src/mobilerun_sdk/types/connect/user_retrieve_response.py">UserRetrieveResponse</a></code>
- <code title="patch /connect/users/{id}">client.connect.users.<a href="./src/mobilerun_sdk/resources/connect/users.py">update</a>(id, \*\*<a href="src/mobilerun_sdk/types/connect/user_update_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/connect/user_update_response.py">UserUpdateResponse</a></code>
- <code title="get /connect/users">client.connect.users.<a href="./src/mobilerun_sdk/resources/connect/users.py">list</a>(\*\*<a href="src/mobilerun_sdk/types/connect/user_list_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/connect/user_list_response.py">UserListResponse</a></code>
- <code title="delete /connect/users/{id}">client.connect.users.<a href="./src/mobilerun_sdk/resources/connect/users.py">delete</a>(id) -> None</code>
- <code title="get /connect/users/{id}/connections">client.connect.users.<a href="./src/mobilerun_sdk/resources/connect/users.py">list_connections</a>(id, \*\*<a href="src/mobilerun_sdk/types/connect/user_list_connections_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/connect/user_list_connections_response.py">UserListConnectionsResponse</a></code>

# Tasks

Types:

```python
from mobilerun_sdk.types import (
    TaskRetrieveResponse,
    TaskListResponse,
    TaskGetStatusResponse,
    TaskGetTrajectoryResponse,
    TaskRunResponse,
    TaskSendMessageResponse,
    TaskStatsResponse,
    TaskStopResponse,
)
```

Methods:

- <code title="get /tasks/{task_id}">client.tasks.<a href="./src/mobilerun_sdk/resources/tasks/tasks.py">retrieve</a>(task_id) -> <a href="./src/mobilerun_sdk/types/task_retrieve_response.py">TaskRetrieveResponse</a></code>
- <code title="get /tasks">client.tasks.<a href="./src/mobilerun_sdk/resources/tasks/tasks.py">list</a>(\*\*<a href="src/mobilerun_sdk/types/task_list_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/task_list_response.py">TaskListResponse</a></code>
- <code title="get /tasks/{task_id}/attach">client.tasks.<a href="./src/mobilerun_sdk/resources/tasks/tasks.py">attach</a>(task_id) -> None</code>
- <code title="get /tasks/{task_id}/status">client.tasks.<a href="./src/mobilerun_sdk/resources/tasks/tasks.py">get_status</a>(task_id) -> <a href="./src/mobilerun_sdk/types/task_get_status_response.py">TaskGetStatusResponse</a></code>
- <code title="get /tasks/{task_id}/trajectory">client.tasks.<a href="./src/mobilerun_sdk/resources/tasks/tasks.py">get_trajectory</a>(task_id) -> <a href="./src/mobilerun_sdk/types/task_get_trajectory_response.py">TaskGetTrajectoryResponse</a></code>
- <code title="post /tasks">client.tasks.<a href="./src/mobilerun_sdk/resources/tasks/tasks.py">run</a>(\*\*<a href="src/mobilerun_sdk/types/task_run_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/task_run_response.py">TaskRunResponse</a></code>
- <code title="post /tasks/stream">client.tasks.<a href="./src/mobilerun_sdk/resources/tasks/tasks.py">run_streamed</a>(\*\*<a href="src/mobilerun_sdk/types/task_run_streamed_params.py">params</a>) -> object</code>
- <code title="post /tasks/{task_id}/message">client.tasks.<a href="./src/mobilerun_sdk/resources/tasks/tasks.py">send_message</a>(task_id, \*\*<a href="src/mobilerun_sdk/types/task_send_message_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/task_send_message_response.py">TaskSendMessageResponse</a></code>
- <code title="get /tasks/stats">client.tasks.<a href="./src/mobilerun_sdk/resources/tasks/tasks.py">stats</a>(\*\*<a href="src/mobilerun_sdk/types/task_stats_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/task_stats_response.py">TaskStatsResponse</a></code>
- <code title="post /tasks/{task_id}/cancel">client.tasks.<a href="./src/mobilerun_sdk/resources/tasks/tasks.py">stop</a>(task_id) -> <a href="./src/mobilerun_sdk/types/task_stop_response.py">TaskStopResponse</a></code>

## Screenshots

Types:

```python
from mobilerun_sdk.types.tasks import ScreenshotRetrieveResponse, ScreenshotListResponse
```

Methods:

- <code title="get /tasks/{task_id}/screenshots/{index}">client.tasks.screenshots.<a href="./src/mobilerun_sdk/resources/tasks/screenshots.py">retrieve</a>(index, \*, task_id) -> <a href="./src/mobilerun_sdk/types/tasks/screenshot_retrieve_response.py">ScreenshotRetrieveResponse</a></code>
- <code title="get /tasks/{task_id}/screenshots">client.tasks.screenshots.<a href="./src/mobilerun_sdk/resources/tasks/screenshots.py">list</a>(task_id) -> <a href="./src/mobilerun_sdk/types/tasks/screenshot_list_response.py">ScreenshotListResponse</a></code>

## UiStates

Types:

```python
from mobilerun_sdk.types.tasks import UiStateRetrieveResponse, UiStateListResponse
```

Methods:

- <code title="get /tasks/{task_id}/ui_states/{index}">client.tasks.ui_states.<a href="./src/mobilerun_sdk/resources/tasks/ui_states.py">retrieve</a>(index, \*, task_id) -> <a href="./src/mobilerun_sdk/types/tasks/ui_state_retrieve_response.py">UiStateRetrieveResponse</a></code>
- <code title="get /tasks/{task_id}/ui_states">client.tasks.ui_states.<a href="./src/mobilerun_sdk/resources/tasks/ui_states.py">list</a>(task_id) -> <a href="./src/mobilerun_sdk/types/tasks/ui_state_list_response.py">UiStateListResponse</a></code>

## Approvals

Types:

```python
from mobilerun_sdk.types.tasks import ApprovalDecideResponse
```

Methods:

- <code title="post /tasks/{task_id}/approvals/{approval_id}">client.tasks.approvals.<a href="./src/mobilerun_sdk/resources/tasks/approvals.py">decide</a>(approval_id, \*, task_id, \*\*<a href="src/mobilerun_sdk/types/tasks/approval_decide_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/tasks/approval_decide_response.py">ApprovalDecideResponse</a></code>

# Workflows

## Triggers

Types:

```python
from mobilerun_sdk.types.workflows import (
    TriggerCreateResponse,
    TriggerRetrieveResponse,
    TriggerUpdateResponse,
    TriggerListResponse,
    TriggerDeleteResponse,
    TriggerFireResponse,
)
```

Methods:

- <code title="post /triggers">client.workflows.triggers.<a href="./src/mobilerun_sdk/resources/workflows/triggers.py">create</a>(\*\*<a href="src/mobilerun_sdk/types/workflows/trigger_create_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/workflows/trigger_create_response.py">TriggerCreateResponse</a></code>
- <code title="get /triggers/{triggerId}">client.workflows.triggers.<a href="./src/mobilerun_sdk/resources/workflows/triggers.py">retrieve</a>(trigger_id) -> <a href="./src/mobilerun_sdk/types/workflows/trigger_retrieve_response.py">TriggerRetrieveResponse</a></code>
- <code title="patch /triggers/{triggerId}">client.workflows.triggers.<a href="./src/mobilerun_sdk/resources/workflows/triggers.py">update</a>(trigger_id, \*\*<a href="src/mobilerun_sdk/types/workflows/trigger_update_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/workflows/trigger_update_response.py">TriggerUpdateResponse</a></code>
- <code title="get /triggers">client.workflows.triggers.<a href="./src/mobilerun_sdk/resources/workflows/triggers.py">list</a>(\*\*<a href="src/mobilerun_sdk/types/workflows/trigger_list_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/workflows/trigger_list_response.py">TriggerListResponse</a></code>
- <code title="delete /triggers/{triggerId}">client.workflows.triggers.<a href="./src/mobilerun_sdk/resources/workflows/triggers.py">delete</a>(trigger_id) -> <a href="./src/mobilerun_sdk/types/workflows/trigger_delete_response.py">TriggerDeleteResponse</a></code>
- <code title="post /triggers/{triggerId}/fire">client.workflows.triggers.<a href="./src/mobilerun_sdk/resources/workflows/triggers.py">fire</a>(trigger_id, \*\*<a href="src/mobilerun_sdk/types/workflows/trigger_fire_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/workflows/trigger_fire_response.py">TriggerFireResponse</a></code>

## ActionCatalog

Types:

```python
from mobilerun_sdk.types.workflows import ActionCatalogRetrieveResponse, ActionCatalogListResponse
```

Methods:

- <code title="get /action-catalog/{catalogEntryId}">client.workflows.action_catalog.<a href="./src/mobilerun_sdk/resources/workflows/action_catalog.py">retrieve</a>(catalog_entry_id, \*\*<a href="src/mobilerun_sdk/types/workflows/action_catalog_retrieve_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/workflows/action_catalog_retrieve_response.py">ActionCatalogRetrieveResponse</a></code>
- <code title="get /action-catalog">client.workflows.action_catalog.<a href="./src/mobilerun_sdk/resources/workflows/action_catalog.py">list</a>(\*\*<a href="src/mobilerun_sdk/types/workflows/action_catalog_list_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/workflows/action_catalog_list_response.py">ActionCatalogListResponse</a></code>

## Actions

Types:

```python
from mobilerun_sdk.types.workflows import (
    ActionCreateResponse,
    ActionRetrieveResponse,
    ActionUpdateResponse,
    ActionListResponse,
    ActionDeleteResponse,
)
```

Methods:

- <code title="post /actions">client.workflows.actions.<a href="./src/mobilerun_sdk/resources/workflows/actions/actions.py">create</a>(\*\*<a href="src/mobilerun_sdk/types/workflows/action_create_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/workflows/action_create_response.py">ActionCreateResponse</a></code>
- <code title="get /actions/{actionId}">client.workflows.actions.<a href="./src/mobilerun_sdk/resources/workflows/actions/actions.py">retrieve</a>(action_id, \*\*<a href="src/mobilerun_sdk/types/workflows/action_retrieve_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/workflows/action_retrieve_response.py">ActionRetrieveResponse</a></code>
- <code title="patch /actions/{actionId}">client.workflows.actions.<a href="./src/mobilerun_sdk/resources/workflows/actions/actions.py">update</a>(action_id, \*\*<a href="src/mobilerun_sdk/types/workflows/action_update_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/workflows/action_update_response.py">ActionUpdateResponse</a></code>
- <code title="get /actions">client.workflows.actions.<a href="./src/mobilerun_sdk/resources/workflows/actions/actions.py">list</a>(\*\*<a href="src/mobilerun_sdk/types/workflows/action_list_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/workflows/action_list_response.py">ActionListResponse</a></code>
- <code title="delete /actions/{actionId}">client.workflows.actions.<a href="./src/mobilerun_sdk/resources/workflows/actions/actions.py">delete</a>(action_id) -> <a href="./src/mobilerun_sdk/types/workflows/action_delete_response.py">ActionDeleteResponse</a></code>

### Services

Types:

```python
from mobilerun_sdk.types.workflows.actions import ServiceListResponse, ServiceListMethodsResponse
```

Methods:

- <code title="get /actions/services">client.workflows.actions.services.<a href="./src/mobilerun_sdk/resources/workflows/actions/services.py">list</a>() -> <a href="./src/mobilerun_sdk/types/workflows/actions/service_list_response.py">ServiceListResponse</a></code>
- <code title="get /actions/services/{service}/methods">client.workflows.actions.services.<a href="./src/mobilerun_sdk/resources/workflows/actions/services.py">list_methods</a>(service) -> <a href="./src/mobilerun_sdk/types/workflows/actions/service_list_methods_response.py">ServiceListMethodsResponse</a></code>

## Flows

Types:

```python
from mobilerun_sdk.types.workflows import (
    FlowCreateResponse,
    FlowRetrieveResponse,
    FlowUpdateResponse,
    FlowListResponse,
    FlowDeleteResponse,
    FlowActivateResponse,
    FlowCapacityResponse,
    FlowCloneResponse,
    FlowCreateFromDocumentResponse,
    FlowDeliveryOptionsResponse,
    FlowDocumentSchemaResponse,
    FlowDryRunResponse,
    FlowListRepairsResponse,
    FlowReplaceDocumentResponse,
    FlowRetrieveDocumentResponse,
    FlowRetrieveRepairResponse,
    FlowRunResponse,
    FlowTemplateContextResponse,
    FlowUnblockResponse,
    FlowValidateResponse,
    FlowValidateDocumentResponse,
    FlowVerifyResponse,
)
```

Methods:

- <code title="post /flows">client.workflows.flows.<a href="./src/mobilerun_sdk/resources/workflows/flows/flows.py">create</a>(\*\*<a href="src/mobilerun_sdk/types/workflows/flow_create_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/workflows/flow_create_response.py">FlowCreateResponse</a></code>
- <code title="get /flows/{flowId}">client.workflows.flows.<a href="./src/mobilerun_sdk/resources/workflows/flows/flows.py">retrieve</a>(flow_id) -> <a href="./src/mobilerun_sdk/types/workflows/flow_retrieve_response.py">FlowRetrieveResponse</a></code>
- <code title="patch /flows/{flowId}">client.workflows.flows.<a href="./src/mobilerun_sdk/resources/workflows/flows/flows.py">update</a>(flow_id, \*\*<a href="src/mobilerun_sdk/types/workflows/flow_update_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/workflows/flow_update_response.py">FlowUpdateResponse</a></code>
- <code title="get /flows">client.workflows.flows.<a href="./src/mobilerun_sdk/resources/workflows/flows/flows.py">list</a>(\*\*<a href="src/mobilerun_sdk/types/workflows/flow_list_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/workflows/flow_list_response.py">FlowListResponse</a></code>
- <code title="delete /flows/{flowId}">client.workflows.flows.<a href="./src/mobilerun_sdk/resources/workflows/flows/flows.py">delete</a>(flow_id) -> <a href="./src/mobilerun_sdk/types/workflows/flow_delete_response.py">FlowDeleteResponse</a></code>
- <code title="post /flows/{flowId}/activate">client.workflows.flows.<a href="./src/mobilerun_sdk/resources/workflows/flows/flows.py">activate</a>(flow_id, \*\*<a href="src/mobilerun_sdk/types/workflows/flow_activate_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/workflows/flow_activate_response.py">FlowActivateResponse</a></code>
- <code title="get /flows/capacity">client.workflows.flows.<a href="./src/mobilerun_sdk/resources/workflows/flows/flows.py">capacity</a>(\*\*<a href="src/mobilerun_sdk/types/workflows/flow_capacity_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/workflows/flow_capacity_response.py">FlowCapacityResponse</a></code>
- <code title="post /flows/{flowId}/clone">client.workflows.flows.<a href="./src/mobilerun_sdk/resources/workflows/flows/flows.py">clone</a>(flow_id, \*\*<a href="src/mobilerun_sdk/types/workflows/flow_clone_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/workflows/flow_clone_response.py">FlowCloneResponse</a></code>
- <code title="post /flows/document">client.workflows.flows.<a href="./src/mobilerun_sdk/resources/workflows/flows/flows.py">create_from_document</a>(\*\*<a href="src/mobilerun_sdk/types/workflows/flow_create_from_document_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/workflows/flow_create_from_document_response.py">FlowCreateFromDocumentResponse</a></code>
- <code title="get /flows/{flowId}/delivery-options">client.workflows.flows.<a href="./src/mobilerun_sdk/resources/workflows/flows/flows.py">delivery_options</a>(flow_id) -> <a href="./src/mobilerun_sdk/types/workflows/flow_delivery_options_response.py">FlowDeliveryOptionsResponse</a></code>
- <code title="get /flows/document-schema">client.workflows.flows.<a href="./src/mobilerun_sdk/resources/workflows/flows/flows.py">document_schema</a>(\*\*<a href="src/mobilerun_sdk/types/workflows/flow_document_schema_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/workflows/flow_document_schema_response.py">FlowDocumentSchemaResponse</a></code>
- <code title="post /flows/{flowId}/dry-run">client.workflows.flows.<a href="./src/mobilerun_sdk/resources/workflows/flows/flows.py">dry_run</a>(flow_id, \*\*<a href="src/mobilerun_sdk/types/workflows/flow_dry_run_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/workflows/flow_dry_run_response.py">FlowDryRunResponse</a></code>
- <code title="get /flows/{flowId}/repairs">client.workflows.flows.<a href="./src/mobilerun_sdk/resources/workflows/flows/flows.py">list_repairs</a>(flow_id) -> <a href="./src/mobilerun_sdk/types/workflows/flow_list_repairs_response.py">FlowListRepairsResponse</a></code>
- <code title="put /flows/{flowId}/document">client.workflows.flows.<a href="./src/mobilerun_sdk/resources/workflows/flows/flows.py">replace_document</a>(flow_id, \*\*<a href="src/mobilerun_sdk/types/workflows/flow_replace_document_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/workflows/flow_replace_document_response.py">FlowReplaceDocumentResponse</a></code>
- <code title="get /flows/{flowId}/document">client.workflows.flows.<a href="./src/mobilerun_sdk/resources/workflows/flows/flows.py">retrieve_document</a>(flow_id) -> <a href="./src/mobilerun_sdk/types/workflows/flow_retrieve_document_response.py">FlowRetrieveDocumentResponse</a></code>
- <code title="get /flows/{flowId}/repairs/{episodeId}">client.workflows.flows.<a href="./src/mobilerun_sdk/resources/workflows/flows/flows.py">retrieve_repair</a>(episode_id, \*, flow_id) -> <a href="./src/mobilerun_sdk/types/workflows/flow_retrieve_repair_response.py">FlowRetrieveRepairResponse</a></code>
- <code title="post /flows/{flowId}/run">client.workflows.flows.<a href="./src/mobilerun_sdk/resources/workflows/flows/flows.py">run</a>(flow_id, \*\*<a href="src/mobilerun_sdk/types/workflows/flow_run_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/workflows/flow_run_response.py">FlowRunResponse</a></code>
- <code title="get /flows/template-context">client.workflows.flows.<a href="./src/mobilerun_sdk/resources/workflows/flows/flows.py">template_context</a>(\*\*<a href="src/mobilerun_sdk/types/workflows/flow_template_context_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/workflows/flow_template_context_response.py">FlowTemplateContextResponse</a></code>
- <code title="post /flows/{flowId}/unblock">client.workflows.flows.<a href="./src/mobilerun_sdk/resources/workflows/flows/flows.py">unblock</a>(flow_id) -> <a href="./src/mobilerun_sdk/types/workflows/flow_unblock_response.py">FlowUnblockResponse</a></code>
- <code title="post /flows/validate">client.workflows.flows.<a href="./src/mobilerun_sdk/resources/workflows/flows/flows.py">validate</a>(\*\*<a href="src/mobilerun_sdk/types/workflows/flow_validate_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/workflows/flow_validate_response.py">FlowValidateResponse</a></code>
- <code title="post /flows/document/validate">client.workflows.flows.<a href="./src/mobilerun_sdk/resources/workflows/flows/flows.py">validate_document</a>(\*\*<a href="src/mobilerun_sdk/types/workflows/flow_validate_document_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/workflows/flow_validate_document_response.py">FlowValidateDocumentResponse</a></code>
- <code title="post /flows/{flowId}/verify">client.workflows.flows.<a href="./src/mobilerun_sdk/resources/workflows/flows/flows.py">verify</a>(flow_id, \*\*<a href="src/mobilerun_sdk/types/workflows/flow_verify_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/workflows/flow_verify_response.py">FlowVerifyResponse</a></code>

### ScheduledRuns

Types:

```python
from mobilerun_sdk.types.workflows.flows import (
    ScheduledRunCreateResponse,
    ScheduledRunListResponse,
    ScheduledRunCancelResponse,
)
```

Methods:

- <code title="post /flows/{flowId}/scheduled-runs">client.workflows.flows.scheduled_runs.<a href="./src/mobilerun_sdk/resources/workflows/flows/scheduled_runs.py">create</a>(flow_id, \*\*<a href="src/mobilerun_sdk/types/workflows/flows/scheduled_run_create_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/workflows/flows/scheduled_run_create_response.py">ScheduledRunCreateResponse</a></code>
- <code title="get /flows/{flowId}/scheduled-runs">client.workflows.flows.scheduled_runs.<a href="./src/mobilerun_sdk/resources/workflows/flows/scheduled_runs.py">list</a>(flow_id, \*\*<a href="src/mobilerun_sdk/types/workflows/flows/scheduled_run_list_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/workflows/flows/scheduled_run_list_response.py">ScheduledRunListResponse</a></code>
- <code title="post /flows/{flowId}/scheduled-runs/{scheduledRunId}/cancel">client.workflows.flows.scheduled_runs.<a href="./src/mobilerun_sdk/resources/workflows/flows/scheduled_runs.py">cancel</a>(scheduled_run_id, \*, flow_id) -> <a href="./src/mobilerun_sdk/types/workflows/flows/scheduled_run_cancel_response.py">ScheduledRunCancelResponse</a></code>

### Actions

Types:

```python
from mobilerun_sdk.types.workflows.flows import (
    ActionListResponse,
    ActionAddResponse,
    ActionRemoveResponse,
    ActionReplaceResponse,
)
```

Methods:

- <code title="get /flows/{flowId}/actions">client.workflows.flows.actions.<a href="./src/mobilerun_sdk/resources/workflows/flows/actions.py">list</a>(flow_id) -> <a href="./src/mobilerun_sdk/types/workflows/flows/action_list_response.py">ActionListResponse</a></code>
- <code title="post /flows/{flowId}/actions">client.workflows.flows.actions.<a href="./src/mobilerun_sdk/resources/workflows/flows/actions.py">add</a>(flow_id, \*\*<a href="src/mobilerun_sdk/types/workflows/flows/action_add_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/workflows/flows/action_add_response.py">ActionAddResponse</a></code>
- <code title="delete /flows/{flowId}/actions/{flowActionId}">client.workflows.flows.actions.<a href="./src/mobilerun_sdk/resources/workflows/flows/actions.py">remove</a>(flow_action_id, \*, flow_id) -> <a href="./src/mobilerun_sdk/types/workflows/flows/action_remove_response.py">ActionRemoveResponse</a></code>
- <code title="put /flows/{flowId}/actions">client.workflows.flows.actions.<a href="./src/mobilerun_sdk/resources/workflows/flows/actions.py">replace</a>(flow_id, \*\*<a href="src/mobilerun_sdk/types/workflows/flows/action_replace_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/workflows/flows/action_replace_response.py">ActionReplaceResponse</a></code>

### State

Types:

```python
from mobilerun_sdk.types.workflows.flows import (
    StateListResponse,
    StateDeleteResponse,
    StateListVersionsResponse,
)
```

Methods:

- <code title="get /flows/{flowId}/state">client.workflows.flows.state.<a href="./src/mobilerun_sdk/resources/workflows/flows/state.py">list</a>(flow_id) -> <a href="./src/mobilerun_sdk/types/workflows/flows/state_list_response.py">StateListResponse</a></code>
- <code title="delete /flows/{flowId}/state/{key}">client.workflows.flows.state.<a href="./src/mobilerun_sdk/resources/workflows/flows/state.py">delete</a>(key, \*, flow_id) -> <a href="./src/mobilerun_sdk/types/workflows/flows/state_delete_response.py">StateDeleteResponse</a></code>
- <code title="get /flows/{flowId}/state/{key}/versions">client.workflows.flows.state.<a href="./src/mobilerun_sdk/resources/workflows/flows/state.py">list_versions</a>(key, \*, flow_id) -> <a href="./src/mobilerun_sdk/types/workflows/flows/state_list_versions_response.py">StateListVersionsResponse</a></code>

## Events

Types:

```python
from mobilerun_sdk.types.workflows import EventDryRunResponse, EventIngestResponse
```

Methods:

- <code title="post /events/dry-run">client.workflows.events.<a href="./src/mobilerun_sdk/resources/workflows/events.py">dry_run</a>(\*\*<a href="src/mobilerun_sdk/types/workflows/event_dry_run_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/workflows/event_dry_run_response.py">EventDryRunResponse</a></code>
- <code title="post /events/ingest">client.workflows.events.<a href="./src/mobilerun_sdk/resources/workflows/events.py">ingest</a>(\*\*<a href="src/mobilerun_sdk/types/workflows/event_ingest_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/workflows/event_ingest_response.py">EventIngestResponse</a></code>

## Executions

Types:

```python
from mobilerun_sdk.types.workflows import (
    ExecutionRetrieveResponse,
    ExecutionListResponse,
    ExecutionAbortResponse,
    ExecutionGetMetricsResponse,
)
```

Methods:

- <code title="get /executions/{executionId}">client.workflows.executions.<a href="./src/mobilerun_sdk/resources/workflows/executions.py">retrieve</a>(execution_id, \*\*<a href="src/mobilerun_sdk/types/workflows/execution_retrieve_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/workflows/execution_retrieve_response.py">ExecutionRetrieveResponse</a></code>
- <code title="get /executions">client.workflows.executions.<a href="./src/mobilerun_sdk/resources/workflows/executions.py">list</a>(\*\*<a href="src/mobilerun_sdk/types/workflows/execution_list_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/workflows/execution_list_response.py">ExecutionListResponse</a></code>
- <code title="post /executions/{executionId}/abort">client.workflows.executions.<a href="./src/mobilerun_sdk/resources/workflows/executions.py">abort</a>(execution_id) -> <a href="./src/mobilerun_sdk/types/workflows/execution_abort_response.py">ExecutionAbortResponse</a></code>
- <code title="get /executions/metrics">client.workflows.executions.<a href="./src/mobilerun_sdk/resources/workflows/executions.py">get_metrics</a>(\*\*<a href="src/mobilerun_sdk/types/workflows/execution_get_metrics_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/workflows/execution_get_metrics_response.py">ExecutionGetMetricsResponse</a></code>

## Timezones

Types:

```python
from mobilerun_sdk.types.workflows import TimezoneListResponse
```

Methods:

- <code title="get /timezones">client.workflows.timezones.<a href="./src/mobilerun_sdk/resources/workflows/timezones.py">list</a>() -> <a href="./src/mobilerun_sdk/types/workflows/timezone_list_response.py">TimezoneListResponse</a></code>

# Webhooks

Types:

```python
from mobilerun_sdk.types import (
    WebhookCreateResponse,
    WebhookRetrieveResponse,
    WebhookUpdateResponse,
    WebhookListResponse,
    WebhookRotateSecretResponse,
    WebhookTestDeliveryResponse,
)
```

Methods:

- <code title="post /webhooks">client.webhooks.<a href="./src/mobilerun_sdk/resources/webhooks/webhooks.py">create</a>(\*\*<a href="src/mobilerun_sdk/types/webhook_create_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/webhook_create_response.py">WebhookCreateResponse</a></code>
- <code title="get /webhooks/{id}">client.webhooks.<a href="./src/mobilerun_sdk/resources/webhooks/webhooks.py">retrieve</a>(id) -> <a href="./src/mobilerun_sdk/types/webhook_retrieve_response.py">WebhookRetrieveResponse</a></code>
- <code title="patch /webhooks/{id}">client.webhooks.<a href="./src/mobilerun_sdk/resources/webhooks/webhooks.py">update</a>(id, \*\*<a href="src/mobilerun_sdk/types/webhook_update_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/webhook_update_response.py">WebhookUpdateResponse</a></code>
- <code title="get /webhooks">client.webhooks.<a href="./src/mobilerun_sdk/resources/webhooks/webhooks.py">list</a>(\*\*<a href="src/mobilerun_sdk/types/webhook_list_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/webhook_list_response.py">WebhookListResponse</a></code>
- <code title="delete /webhooks/{id}">client.webhooks.<a href="./src/mobilerun_sdk/resources/webhooks/webhooks.py">delete</a>(id) -> None</code>
- <code title="post /webhooks/{id}/rotate-secret">client.webhooks.<a href="./src/mobilerun_sdk/resources/webhooks/webhooks.py">rotate_secret</a>(id) -> <a href="./src/mobilerun_sdk/types/webhook_rotate_secret_response.py">WebhookRotateSecretResponse</a></code>
- <code title="post /webhooks/{id}/test">client.webhooks.<a href="./src/mobilerun_sdk/resources/webhooks/webhooks.py">test_delivery</a>(id) -> <a href="./src/mobilerun_sdk/types/webhook_test_delivery_response.py">WebhookTestDeliveryResponse</a></code>

## Integrations

Types:

```python
from mobilerun_sdk.types.webhooks import IntegrationListResponse, IntegrationListTargetsResponse
```

Methods:

- <code title="get /webhooks/integrations">client.webhooks.integrations.<a href="./src/mobilerun_sdk/resources/webhooks/integrations.py">list</a>() -> <a href="./src/mobilerun_sdk/types/webhooks/integration_list_response.py">IntegrationListResponse</a></code>
- <code title="get /webhooks/integrations/{capabilityId}/targets">client.webhooks.integrations.<a href="./src/mobilerun_sdk/resources/webhooks/integrations.py">list_targets</a>(capability_id, \*\*<a href="src/mobilerun_sdk/types/webhooks/integration_list_targets_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/webhooks/integration_list_targets_response.py">IntegrationListTargetsResponse</a></code>

## Deliveries

Types:

```python
from mobilerun_sdk.types.webhooks import (
    DeliveryListResponse,
    DeliveryListForWebhookResponse,
    DeliveryRetrieveAttemptsResponse,
    DeliveryStatsResponse,
)
```

Methods:

- <code title="get /webhooks/deliveries">client.webhooks.deliveries.<a href="./src/mobilerun_sdk/resources/webhooks/deliveries.py">list</a>(\*\*<a href="src/mobilerun_sdk/types/webhooks/delivery_list_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/webhooks/delivery_list_response.py">DeliveryListResponse</a></code>
- <code title="get /webhooks/{id}/deliveries">client.webhooks.deliveries.<a href="./src/mobilerun_sdk/resources/webhooks/deliveries.py">list_for_webhook</a>(id, \*\*<a href="src/mobilerun_sdk/types/webhooks/delivery_list_for_webhook_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/webhooks/delivery_list_for_webhook_response.py">DeliveryListForWebhookResponse</a></code>
- <code title="get /webhooks/{id}/deliveries/{deliveryId}">client.webhooks.deliveries.<a href="./src/mobilerun_sdk/resources/webhooks/deliveries.py">retrieve_attempts</a>(delivery_id, \*, id) -> <a href="./src/mobilerun_sdk/types/webhooks/delivery_retrieve_attempts_response.py">DeliveryRetrieveAttemptsResponse</a></code>
- <code title="get /webhooks/deliveries/stats">client.webhooks.deliveries.<a href="./src/mobilerun_sdk/resources/webhooks/deliveries.py">stats</a>(\*\*<a href="src/mobilerun_sdk/types/webhooks/delivery_stats_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/webhooks/delivery_stats_response.py">DeliveryStatsResponse</a></code>

# Mailboxes

Types:

```python
from mobilerun_sdk.types import (
    MailboxCreateResponse,
    MailboxRetrieveResponse,
    MailboxUpdateResponse,
    MailboxListResponse,
    MailboxDeleteResponse,
    MailboxCapacityResponse,
    MailboxDisconnectResponse,
    MailboxOtpResponse,
    MailboxRestartResponse,
    MailboxUncancelResponse,
)
```

Methods:

- <code title="post /mailboxes">client.mailboxes.<a href="./src/mobilerun_sdk/resources/mailboxes/mailboxes.py">create</a>(\*\*<a href="src/mobilerun_sdk/types/mailbox_create_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/mailbox_create_response.py">MailboxCreateResponse</a></code>
- <code title="get /mailboxes/{mailboxId}">client.mailboxes.<a href="./src/mobilerun_sdk/resources/mailboxes/mailboxes.py">retrieve</a>(mailbox_id) -> <a href="./src/mobilerun_sdk/types/mailbox_retrieve_response.py">MailboxRetrieveResponse</a></code>
- <code title="patch /mailboxes/{mailboxId}">client.mailboxes.<a href="./src/mobilerun_sdk/resources/mailboxes/mailboxes.py">update</a>(mailbox_id, \*\*<a href="src/mobilerun_sdk/types/mailbox_update_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/mailbox_update_response.py">MailboxUpdateResponse</a></code>
- <code title="get /mailboxes">client.mailboxes.<a href="./src/mobilerun_sdk/resources/mailboxes/mailboxes.py">list</a>(\*\*<a href="src/mobilerun_sdk/types/mailbox_list_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/mailbox_list_response.py">MailboxListResponse</a></code>
- <code title="delete /mailboxes/{mailboxId}">client.mailboxes.<a href="./src/mobilerun_sdk/resources/mailboxes/mailboxes.py">delete</a>(mailbox_id) -> <a href="./src/mobilerun_sdk/types/mailbox_delete_response.py">MailboxDeleteResponse</a></code>
- <code title="get /mailboxes/capacity">client.mailboxes.<a href="./src/mobilerun_sdk/resources/mailboxes/mailboxes.py">capacity</a>() -> <a href="./src/mobilerun_sdk/types/mailbox_capacity_response.py">MailboxCapacityResponse</a></code>
- <code title="post /mailboxes/{mailboxId}/disconnect">client.mailboxes.<a href="./src/mobilerun_sdk/resources/mailboxes/mailboxes.py">disconnect</a>(mailbox_id) -> <a href="./src/mobilerun_sdk/types/mailbox_disconnect_response.py">MailboxDisconnectResponse</a></code>
- <code title="get /mailboxes/{mailboxId}/otp">client.mailboxes.<a href="./src/mobilerun_sdk/resources/mailboxes/mailboxes.py">otp</a>(mailbox_id, \*\*<a href="src/mobilerun_sdk/types/mailbox_otp_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/mailbox_otp_response.py">MailboxOtpResponse</a></code>
- <code title="post /mailboxes/{mailboxId}/restart">client.mailboxes.<a href="./src/mobilerun_sdk/resources/mailboxes/mailboxes.py">restart</a>(mailbox_id, \*\*<a href="src/mobilerun_sdk/types/mailbox_restart_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/mailbox_restart_response.py">MailboxRestartResponse</a></code>
- <code title="post /mailboxes/{mailboxId}/uncancel">client.mailboxes.<a href="./src/mobilerun_sdk/resources/mailboxes/mailboxes.py">uncancel</a>(mailbox_id) -> <a href="./src/mobilerun_sdk/types/mailbox_uncancel_response.py">MailboxUncancelResponse</a></code>

## Connections

Types:

```python
from mobilerun_sdk.types.mailboxes import ConnectionCreateResponse, ConnectionRetrieveResponse
```

Methods:

- <code title="post /mailboxes/connections">client.mailboxes.connections.<a href="./src/mobilerun_sdk/resources/mailboxes/connections.py">create</a>(\*\*<a href="src/mobilerun_sdk/types/mailboxes/connection_create_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/mailboxes/connection_create_response.py">ConnectionCreateResponse</a></code>
- <code title="get /mailboxes/connections/{connectionId}">client.mailboxes.connections.<a href="./src/mobilerun_sdk/resources/mailboxes/connections.py">retrieve</a>(connection_id) -> <a href="./src/mobilerun_sdk/types/mailboxes/connection_retrieve_response.py">ConnectionRetrieveResponse</a></code>

## Messages

Types:

```python
from mobilerun_sdk.types.mailboxes import MessageRetrieveResponse, MessageListResponse
```

Methods:

- <code title="get /mailboxes/{mailboxId}/messages/{messageId}">client.mailboxes.messages.<a href="./src/mobilerun_sdk/resources/mailboxes/messages.py">retrieve</a>(message_id, \*, mailbox_id, \*\*<a href="src/mobilerun_sdk/types/mailboxes/message_retrieve_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/mailboxes/message_retrieve_response.py">MessageRetrieveResponse</a></code>
- <code title="get /mailboxes/{mailboxId}/messages">client.mailboxes.messages.<a href="./src/mobilerun_sdk/resources/mailboxes/messages.py">list</a>(mailbox_id, \*\*<a href="src/mobilerun_sdk/types/mailboxes/message_list_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/mailboxes/message_list_response.py">MessageListResponse</a></code>

# RoutineFiles

Types:

```python
from mobilerun_sdk.types import (
    RoutineFileListResponse,
    RoutineFileDeleteManyResponse,
    RoutineFileListFoldersResponse,
)
```

Methods:

- <code title="get /routine-files">client.routine_files.<a href="./src/mobilerun_sdk/resources/routine_files.py">list</a>(\*\*<a href="src/mobilerun_sdk/types/routine_file_list_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/routine_file_list_response.py">RoutineFileListResponse</a></code>
- <code title="delete /routine-files/{fileId}">client.routine_files.<a href="./src/mobilerun_sdk/resources/routine_files.py">delete</a>(file_id) -> None</code>
- <code title="delete /routine-files">client.routine_files.<a href="./src/mobilerun_sdk/resources/routine_files.py">delete_many</a>(\*\*<a href="src/mobilerun_sdk/types/routine_file_delete_many_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/routine_file_delete_many_response.py">RoutineFileDeleteManyResponse</a></code>
- <code title="get /routine-files/{fileId}/download">client.routine_files.<a href="./src/mobilerun_sdk/resources/routine_files.py">download</a>(file_id) -> None</code>
- <code title="get /routine-files/folders">client.routine_files.<a href="./src/mobilerun_sdk/resources/routine_files.py">list_folders</a>(\*\*<a href="src/mobilerun_sdk/types/routine_file_list_folders_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/routine_file_list_folders_response.py">RoutineFileListFoldersResponse</a></code>

# Routines

Types:

```python
from mobilerun_sdk.types import (
    RoutineCreateResponse,
    RoutineRetrieveResponse,
    RoutineUpdateResponse,
    RoutineListResponse,
    RoutineDeleteResponse,
    RoutineActivateResponse,
    RoutineCapacityResponse,
    RoutineCloneResponse,
    RoutineDryRunResponse,
    RoutineRunResponse,
    RoutineTemplateContextResponse,
    RoutineUnblockResponse,
    RoutineValidateResponse,
    RoutineVerifyResponse,
)
```

Methods:

- <code title="post /routines">client.routines.<a href="./src/mobilerun_sdk/resources/routines/routines.py">create</a>(\*\*<a href="src/mobilerun_sdk/types/routine_create_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/routine_create_response.py">RoutineCreateResponse</a></code>
- <code title="get /routines/{flowId}">client.routines.<a href="./src/mobilerun_sdk/resources/routines/routines.py">retrieve</a>(flow_id) -> <a href="./src/mobilerun_sdk/types/routine_retrieve_response.py">RoutineRetrieveResponse</a></code>
- <code title="patch /routines/{flowId}">client.routines.<a href="./src/mobilerun_sdk/resources/routines/routines.py">update</a>(flow_id, \*\*<a href="src/mobilerun_sdk/types/routine_update_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/routine_update_response.py">RoutineUpdateResponse</a></code>
- <code title="get /routines">client.routines.<a href="./src/mobilerun_sdk/resources/routines/routines.py">list</a>(\*\*<a href="src/mobilerun_sdk/types/routine_list_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/routine_list_response.py">RoutineListResponse</a></code>
- <code title="delete /routines/{flowId}">client.routines.<a href="./src/mobilerun_sdk/resources/routines/routines.py">delete</a>(flow_id) -> <a href="./src/mobilerun_sdk/types/routine_delete_response.py">RoutineDeleteResponse</a></code>
- <code title="post /routines/{flowId}/activate">client.routines.<a href="./src/mobilerun_sdk/resources/routines/routines.py">activate</a>(flow_id, \*\*<a href="src/mobilerun_sdk/types/routine_activate_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/routine_activate_response.py">RoutineActivateResponse</a></code>
- <code title="get /routines/capacity">client.routines.<a href="./src/mobilerun_sdk/resources/routines/routines.py">capacity</a>(\*\*<a href="src/mobilerun_sdk/types/routine_capacity_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/routine_capacity_response.py">RoutineCapacityResponse</a></code>
- <code title="post /routines/{flowId}/clone">client.routines.<a href="./src/mobilerun_sdk/resources/routines/routines.py">clone</a>(flow_id, \*\*<a href="src/mobilerun_sdk/types/routine_clone_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/routine_clone_response.py">RoutineCloneResponse</a></code>
- <code title="post /routines/{flowId}/dry-run">client.routines.<a href="./src/mobilerun_sdk/resources/routines/routines.py">dry_run</a>(flow_id, \*\*<a href="src/mobilerun_sdk/types/routine_dry_run_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/routine_dry_run_response.py">RoutineDryRunResponse</a></code>
- <code title="post /routines/{flowId}/run">client.routines.<a href="./src/mobilerun_sdk/resources/routines/routines.py">run</a>(flow_id, \*\*<a href="src/mobilerun_sdk/types/routine_run_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/routine_run_response.py">RoutineRunResponse</a></code>
- <code title="get /routines/template-context">client.routines.<a href="./src/mobilerun_sdk/resources/routines/routines.py">template_context</a>(\*\*<a href="src/mobilerun_sdk/types/routine_template_context_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/routine_template_context_response.py">RoutineTemplateContextResponse</a></code>
- <code title="post /routines/{flowId}/unblock">client.routines.<a href="./src/mobilerun_sdk/resources/routines/routines.py">unblock</a>(flow_id) -> <a href="./src/mobilerun_sdk/types/routine_unblock_response.py">RoutineUnblockResponse</a></code>
- <code title="post /routines/validate">client.routines.<a href="./src/mobilerun_sdk/resources/routines/routines.py">validate</a>(\*\*<a href="src/mobilerun_sdk/types/routine_validate_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/routine_validate_response.py">RoutineValidateResponse</a></code>
- <code title="post /routines/{flowId}/verify">client.routines.<a href="./src/mobilerun_sdk/resources/routines/routines.py">verify</a>(flow_id, \*\*<a href="src/mobilerun_sdk/types/routine_verify_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/routine_verify_response.py">RoutineVerifyResponse</a></code>

## Runs

Types:

```python
from mobilerun_sdk.types.routines import (
    RunRetrieveResponse,
    RunListResponse,
    RunAbortResponse,
    RunMetricsResponse,
)
```

Methods:

- <code title="get /routines/runs/{executionId}">client.routines.runs.<a href="./src/mobilerun_sdk/resources/routines/runs.py">retrieve</a>(execution_id, \*\*<a href="src/mobilerun_sdk/types/routines/run_retrieve_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/routines/run_retrieve_response.py">RunRetrieveResponse</a></code>
- <code title="get /routines/runs">client.routines.runs.<a href="./src/mobilerun_sdk/resources/routines/runs.py">list</a>(\*\*<a href="src/mobilerun_sdk/types/routines/run_list_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/routines/run_list_response.py">RunListResponse</a></code>
- <code title="post /routines/runs/{executionId}/abort">client.routines.runs.<a href="./src/mobilerun_sdk/resources/routines/runs.py">abort</a>(execution_id) -> <a href="./src/mobilerun_sdk/types/routines/run_abort_response.py">RunAbortResponse</a></code>
- <code title="get /routines/runs/metrics">client.routines.runs.<a href="./src/mobilerun_sdk/resources/routines/runs.py">metrics</a>(\*\*<a href="src/mobilerun_sdk/types/routines/run_metrics_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/routines/run_metrics_response.py">RunMetricsResponse</a></code>

## Batches

Types:

```python
from mobilerun_sdk.types.routines import (
    Batch,
    BatchCondition,
    BatchCounts,
    BatchItem,
    BatchItemResult,
    BatchItemWithResult,
    BatchCreateResponse,
    BatchRetrieveResponse,
    BatchUpdateResponse,
    BatchListResponse,
    BatchCancelResponse,
    BatchListItemsResponse,
)
```

Methods:

- <code title="post /routines/{flowId}/batches">client.routines.batches.<a href="./src/mobilerun_sdk/resources/routines/batches.py">create</a>(flow_id, \*\*<a href="src/mobilerun_sdk/types/routines/batch_create_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/routines/batch_create_response.py">BatchCreateResponse</a></code>
- <code title="get /routines/{flowId}/batches/{batchId}">client.routines.batches.<a href="./src/mobilerun_sdk/resources/routines/batches.py">retrieve</a>(batch_id, \*, flow_id) -> <a href="./src/mobilerun_sdk/types/routines/batch_retrieve_response.py">BatchRetrieveResponse</a></code>
- <code title="patch /routines/{flowId}/batches/{batchId}">client.routines.batches.<a href="./src/mobilerun_sdk/resources/routines/batches.py">update</a>(batch_id, \*, flow_id, \*\*<a href="src/mobilerun_sdk/types/routines/batch_update_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/routines/batch_update_response.py">BatchUpdateResponse</a></code>
- <code title="get /routines/{flowId}/batches">client.routines.batches.<a href="./src/mobilerun_sdk/resources/routines/batches.py">list</a>(flow_id, \*\*<a href="src/mobilerun_sdk/types/routines/batch_list_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/routines/batch_list_response.py">BatchListResponse</a></code>
- <code title="post /routines/{flowId}/batches/{batchId}/cancel">client.routines.batches.<a href="./src/mobilerun_sdk/resources/routines/batches.py">cancel</a>(batch_id, \*, flow_id) -> <a href="./src/mobilerun_sdk/types/routines/batch_cancel_response.py">BatchCancelResponse</a></code>
- <code title="get /routines/{flowId}/batches/{batchId}/items">client.routines.batches.<a href="./src/mobilerun_sdk/resources/routines/batches.py">list_items</a>(batch_id, \*, flow_id, \*\*<a href="src/mobilerun_sdk/types/routines/batch_list_items_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/routines/batch_list_items_response.py">BatchListItemsResponse</a></code>
- <code title="get /routines/{flowId}/batches/{batchId}/results">client.routines.batches.<a href="./src/mobilerun_sdk/resources/routines/batches.py">results</a>(batch_id, \*, flow_id) -> <a href="./src/mobilerun_sdk/types/routines/batch_item_with_result.py">JSONLDecoder[BatchItemWithResult]</a></code>

## BatchSchedules

Types:

```python
from mobilerun_sdk.types.routines import (
    BatchSchedule,
    BatchScheduleCronRule,
    BatchScheduleOccurrence,
    BatchScheduleOnceRule,
    BatchScheduleRecurringRule,
    BatchScheduleSummary,
    BatchScheduleCreateResponse,
    BatchScheduleRetrieveResponse,
    BatchScheduleUpdateResponse,
    BatchScheduleListResponse,
)
```

Methods:

- <code title="post /routines/{flowId}/batch-schedules">client.routines.batch_schedules.<a href="./src/mobilerun_sdk/resources/routines/batch_schedules/batch_schedules.py">create</a>(flow_id, \*\*<a href="src/mobilerun_sdk/types/routines/batch_schedule_create_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/routines/batch_schedule_create_response.py">BatchScheduleCreateResponse</a></code>
- <code title="get /routines/{flowId}/batch-schedules/{scheduleId}">client.routines.batch_schedules.<a href="./src/mobilerun_sdk/resources/routines/batch_schedules/batch_schedules.py">retrieve</a>(schedule_id, \*, flow_id) -> <a href="./src/mobilerun_sdk/types/routines/batch_schedule_retrieve_response.py">BatchScheduleRetrieveResponse</a></code>
- <code title="patch /routines/{flowId}/batch-schedules/{scheduleId}">client.routines.batch_schedules.<a href="./src/mobilerun_sdk/resources/routines/batch_schedules/batch_schedules.py">update</a>(schedule_id, \*, flow_id, \*\*<a href="src/mobilerun_sdk/types/routines/batch_schedule_update_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/routines/batch_schedule_update_response.py">BatchScheduleUpdateResponse</a></code>
- <code title="get /routines/{flowId}/batch-schedules">client.routines.batch_schedules.<a href="./src/mobilerun_sdk/resources/routines/batch_schedules/batch_schedules.py">list</a>(flow_id, \*\*<a href="src/mobilerun_sdk/types/routines/batch_schedule_list_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/routines/batch_schedule_list_response.py">BatchScheduleListResponse</a></code>
- <code title="delete /routines/{flowId}/batch-schedules/{scheduleId}">client.routines.batch_schedules.<a href="./src/mobilerun_sdk/resources/routines/batch_schedules/batch_schedules.py">delete</a>(schedule_id, \*, flow_id) -> None</code>

### Occurrences

Types:

```python
from mobilerun_sdk.types.routines.batch_schedules import (
    OccurrenceUpdateResponse,
    OccurrenceListResponse,
)
```

Methods:

- <code title="patch /routines/{flowId}/batch-schedules/{scheduleId}/occurrences/{occurrenceId}">client.routines.batch_schedules.occurrences.<a href="./src/mobilerun_sdk/resources/routines/batch_schedules/occurrences.py">update</a>(occurrence_id, \*, flow_id, schedule_id, \*\*<a href="src/mobilerun_sdk/types/routines/batch_schedules/occurrence_update_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/routines/batch_schedules/occurrence_update_response.py">OccurrenceUpdateResponse</a></code>
- <code title="get /routines/{flowId}/batch-schedules/{scheduleId}/occurrences">client.routines.batch_schedules.occurrences.<a href="./src/mobilerun_sdk/resources/routines/batch_schedules/occurrences.py">list</a>(schedule_id, \*, flow_id, \*\*<a href="src/mobilerun_sdk/types/routines/batch_schedules/occurrence_list_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/routines/batch_schedules/occurrence_list_response.py">OccurrenceListResponse</a></code>

## ScheduledRuns

Types:

```python
from mobilerun_sdk.types.routines import (
    ScheduledRunCreateResponse,
    ScheduledRunListResponse,
    ScheduledRunCancelResponse,
)
```

Methods:

- <code title="post /routines/{flowId}/scheduled-runs">client.routines.scheduled_runs.<a href="./src/mobilerun_sdk/resources/routines/scheduled_runs.py">create</a>(flow_id, \*\*<a href="src/mobilerun_sdk/types/routines/scheduled_run_create_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/routines/scheduled_run_create_response.py">ScheduledRunCreateResponse</a></code>
- <code title="get /routines/{flowId}/scheduled-runs">client.routines.scheduled_runs.<a href="./src/mobilerun_sdk/resources/routines/scheduled_runs.py">list</a>(flow_id, \*\*<a href="src/mobilerun_sdk/types/routines/scheduled_run_list_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/routines/scheduled_run_list_response.py">ScheduledRunListResponse</a></code>
- <code title="post /routines/{flowId}/scheduled-runs/{scheduledRunId}/cancel">client.routines.scheduled_runs.<a href="./src/mobilerun_sdk/resources/routines/scheduled_runs.py">cancel</a>(scheduled_run_id, \*, flow_id) -> <a href="./src/mobilerun_sdk/types/routines/scheduled_run_cancel_response.py">ScheduledRunCancelResponse</a></code>

## State

Types:

```python
from mobilerun_sdk.types.routines import (
    StateListResponse,
    StateDeleteResponse,
    StateListVersionsResponse,
)
```

Methods:

- <code title="get /routines/{flowId}/state">client.routines.state.<a href="./src/mobilerun_sdk/resources/routines/state.py">list</a>(flow_id) -> <a href="./src/mobilerun_sdk/types/routines/state_list_response.py">StateListResponse</a></code>
- <code title="delete /routines/{flowId}/state/{key}">client.routines.state.<a href="./src/mobilerun_sdk/resources/routines/state.py">delete</a>(key, \*, flow_id) -> <a href="./src/mobilerun_sdk/types/routines/state_delete_response.py">StateDeleteResponse</a></code>
- <code title="get /routines/{flowId}/state/{key}/versions">client.routines.state.<a href="./src/mobilerun_sdk/resources/routines/state.py">list_versions</a>(key, \*, flow_id) -> <a href="./src/mobilerun_sdk/types/routines/state_list_versions_response.py">StateListVersionsResponse</a></code>

## Actions

Types:

```python
from mobilerun_sdk.types.routines import (
    ActionCreateResponse,
    ActionListResponse,
    ActionDeleteResponse,
    ActionReplaceResponse,
)
```

Methods:

- <code title="post /routines/{flowId}/actions">client.routines.actions.<a href="./src/mobilerun_sdk/resources/routines/actions.py">create</a>(flow_id, \*\*<a href="src/mobilerun_sdk/types/routines/action_create_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/routines/action_create_response.py">ActionCreateResponse</a></code>
- <code title="get /routines/{flowId}/actions">client.routines.actions.<a href="./src/mobilerun_sdk/resources/routines/actions.py">list</a>(flow_id) -> <a href="./src/mobilerun_sdk/types/routines/action_list_response.py">ActionListResponse</a></code>
- <code title="delete /routines/{flowId}/actions/{flowActionId}">client.routines.actions.<a href="./src/mobilerun_sdk/resources/routines/actions.py">delete</a>(flow_action_id, \*, flow_id) -> <a href="./src/mobilerun_sdk/types/routines/action_delete_response.py">ActionDeleteResponse</a></code>
- <code title="put /routines/{flowId}/actions">client.routines.actions.<a href="./src/mobilerun_sdk/resources/routines/actions.py">replace</a>(flow_id, \*\*<a href="src/mobilerun_sdk/types/routines/action_replace_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/routines/action_replace_response.py">ActionReplaceResponse</a></code>

## Delivery

Types:

```python
from mobilerun_sdk.types.routines import (
    DeliveryRetrieveResponse,
    DeliveryUpdateResponse,
    DeliveryOptionsResponse,
)
```

Methods:

- <code title="get /routines/{flowId}/delivery">client.routines.delivery.<a href="./src/mobilerun_sdk/resources/routines/delivery.py">retrieve</a>(flow_id) -> <a href="./src/mobilerun_sdk/types/routines/delivery_retrieve_response.py">DeliveryRetrieveResponse</a></code>
- <code title="patch /routines/{flowId}/delivery">client.routines.delivery.<a href="./src/mobilerun_sdk/resources/routines/delivery.py">update</a>(flow_id, \*\*<a href="src/mobilerun_sdk/types/routines/delivery_update_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/routines/delivery_update_response.py">DeliveryUpdateResponse</a></code>
- <code title="get /routines/{flowId}/delivery-options">client.routines.delivery.<a href="./src/mobilerun_sdk/resources/routines/delivery.py">options</a>(flow_id) -> <a href="./src/mobilerun_sdk/types/routines/delivery_options_response.py">DeliveryOptionsResponse</a></code>

## Repairs

Types:

```python
from mobilerun_sdk.types.routines import RepairRetrieveResponse, RepairListResponse
```

Methods:

- <code title="get /routines/{flowId}/repairs/{episodeId}">client.routines.repairs.<a href="./src/mobilerun_sdk/resources/routines/repairs.py">retrieve</a>(episode_id, \*, flow_id) -> <a href="./src/mobilerun_sdk/types/routines/repair_retrieve_response.py">RepairRetrieveResponse</a></code>
- <code title="get /routines/{flowId}/repairs">client.routines.repairs.<a href="./src/mobilerun_sdk/resources/routines/repairs.py">list</a>(flow_id) -> <a href="./src/mobilerun_sdk/types/routines/repair_list_response.py">RepairListResponse</a></code>

## Document

Types:

```python
from mobilerun_sdk.types.routines import (
    DocumentCreateResponse,
    DocumentRetrieveResponse,
    DocumentReplaceResponse,
    DocumentSchemaResponse,
    DocumentValidateResponse,
)
```

Methods:

- <code title="post /routines/document">client.routines.document.<a href="./src/mobilerun_sdk/resources/routines/document.py">create</a>(\*\*<a href="src/mobilerun_sdk/types/routines/document_create_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/routines/document_create_response.py">DocumentCreateResponse</a></code>
- <code title="get /routines/{flowId}/document">client.routines.document.<a href="./src/mobilerun_sdk/resources/routines/document.py">retrieve</a>(flow_id) -> <a href="./src/mobilerun_sdk/types/routines/document_retrieve_response.py">DocumentRetrieveResponse</a></code>
- <code title="put /routines/{flowId}/document">client.routines.document.<a href="./src/mobilerun_sdk/resources/routines/document.py">replace</a>(flow_id, \*\*<a href="src/mobilerun_sdk/types/routines/document_replace_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/routines/document_replace_response.py">DocumentReplaceResponse</a></code>
- <code title="get /routines/document-schema">client.routines.document.<a href="./src/mobilerun_sdk/resources/routines/document.py">schema</a>(\*\*<a href="src/mobilerun_sdk/types/routines/document_schema_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/routines/document_schema_response.py">DocumentSchemaResponse</a></code>
- <code title="post /routines/document/validate">client.routines.document.<a href="./src/mobilerun_sdk/resources/routines/document.py">validate</a>(\*\*<a href="src/mobilerun_sdk/types/routines/document_validate_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/routines/document_validate_response.py">DocumentValidateResponse</a></code>

# Files

Types:

```python
from mobilerun_sdk.types import FileRetrieveResponse, FileListResponse, FileUsageResponse
```

Methods:

- <code title="get /files/{id}">client.files.<a href="./src/mobilerun_sdk/resources/files.py">retrieve</a>(id) -> <a href="./src/mobilerun_sdk/types/file_retrieve_response.py">FileRetrieveResponse</a></code>
- <code title="get /files">client.files.<a href="./src/mobilerun_sdk/resources/files.py">list</a>(\*\*<a href="src/mobilerun_sdk/types/file_list_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/file_list_response.py">FileListResponse</a></code>
- <code title="delete /files/{id}">client.files.<a href="./src/mobilerun_sdk/resources/files.py">delete</a>(id) -> None</code>
- <code title="get /files/{id}/contents">client.files.<a href="./src/mobilerun_sdk/resources/files.py">contents</a>(id) -> None</code>
- <code title="get /files/usage">client.files.<a href="./src/mobilerun_sdk/resources/files.py">usage</a>() -> <a href="./src/mobilerun_sdk/types/file_usage_response.py">FileUsageResponse</a></code>

# Marketplace

## Functions

Types:

```python
from mobilerun_sdk.types.marketplace import (
    FunctionRetrieveResponse,
    FunctionListResponse,
    FunctionListVersionsResponse,
)
```

Methods:

- <code title="get /marketplace/functions/{slug}">client.marketplace.functions.<a href="./src/mobilerun_sdk/resources/marketplace/functions.py">retrieve</a>(slug) -> <a href="./src/mobilerun_sdk/types/marketplace/function_retrieve_response.py">FunctionRetrieveResponse</a></code>
- <code title="get /marketplace/functions">client.marketplace.functions.<a href="./src/mobilerun_sdk/resources/marketplace/functions.py">list</a>(\*\*<a href="src/mobilerun_sdk/types/marketplace/function_list_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/marketplace/function_list_response.py">FunctionListResponse</a></code>
- <code title="get /marketplace/functions/{slug}/versions">client.marketplace.functions.<a href="./src/mobilerun_sdk/resources/marketplace/functions.py">list_versions</a>(slug) -> <a href="./src/mobilerun_sdk/types/marketplace/function_list_versions_response.py">FunctionListVersionsResponse</a></code>

## Installations

Types:

```python
from mobilerun_sdk.types.marketplace import InstallationListResponse
```

Methods:

- <code title="get /marketplace/installations">client.marketplace.installations.<a href="./src/mobilerun_sdk/resources/marketplace/installations.py">list</a>() -> <a href="./src/mobilerun_sdk/types/marketplace/installation_list_response.py">InstallationListResponse</a></code>

# Agents

Types:

```python
from mobilerun_sdk.types import AgentCreateResponse, AgentListResponse, AgentModelProfilesResponse
```

Methods:

- <code title="post /agents">client.agents.<a href="./src/mobilerun_sdk/resources/agents/agents.py">create</a>(\*\*<a href="src/mobilerun_sdk/types/agent_create_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/agent_create_response.py">AgentCreateResponse</a></code>
- <code title="get /agents">client.agents.<a href="./src/mobilerun_sdk/resources/agents/agents.py">list</a>() -> <a href="./src/mobilerun_sdk/types/agent_list_response.py">AgentListResponse</a></code>
- <code title="get /agents/model-profiles">client.agents.<a href="./src/mobilerun_sdk/resources/agents/agents.py">model_profiles</a>() -> <a href="./src/mobilerun_sdk/types/agent_model_profiles_response.py">AgentModelProfilesResponse</a></code>

## Profile

Types:

```python
from mobilerun_sdk.types.agents import ProfileUpdateResponse
```

Methods:

- <code title="patch /agents/{agentId}/profile">client.agents.profile.<a href="./src/mobilerun_sdk/resources/agents/profile.py">update</a>(agent_id, \*\*<a href="src/mobilerun_sdk/types/agents/profile_update_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/agents/profile_update_response.py">ProfileUpdateResponse</a></code>

## Files

Types:

```python
from mobilerun_sdk.types.agents import (
    FileUpdateResponse,
    FileListResponse,
    FileDeleteResponse,
    FileCancelPendingResponse,
    FileConfirmResponse,
    FileListAllResponse,
    FileUploadURLResponse,
)
```

Methods:

- <code title="patch /agents/files/{fileId}">client.agents.files.<a href="./src/mobilerun_sdk/resources/agents/files.py">update</a>(file_id, \*\*<a href="src/mobilerun_sdk/types/agents/file_update_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/agents/file_update_response.py">FileUpdateResponse</a></code>
- <code title="get /agents/{agentId}/files">client.agents.files.<a href="./src/mobilerun_sdk/resources/agents/files.py">list</a>(agent_id, \*\*<a href="src/mobilerun_sdk/types/agents/file_list_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/agents/file_list_response.py">FileListResponse</a></code>
- <code title="delete /agents/files/{fileId}">client.agents.files.<a href="./src/mobilerun_sdk/resources/agents/files.py">delete</a>(file_id) -> <a href="./src/mobilerun_sdk/types/agents/file_delete_response.py">FileDeleteResponse</a></code>
- <code title="delete /agents/files/{fileId}/pending">client.agents.files.<a href="./src/mobilerun_sdk/resources/agents/files.py">cancel_pending</a>(file_id) -> <a href="./src/mobilerun_sdk/types/agents/file_cancel_pending_response.py">FileCancelPendingResponse</a></code>
- <code title="post /agents/files/{fileId}/confirm">client.agents.files.<a href="./src/mobilerun_sdk/resources/agents/files.py">confirm</a>(file_id) -> <a href="./src/mobilerun_sdk/types/agents/file_confirm_response.py">FileConfirmResponse</a></code>
- <code title="get /agents/files/{fileId}/download">client.agents.files.<a href="./src/mobilerun_sdk/resources/agents/files.py">download</a>(file_id) -> None</code>
- <code title="get /agents/files">client.agents.files.<a href="./src/mobilerun_sdk/resources/agents/files.py">list_all</a>(\*\*<a href="src/mobilerun_sdk/types/agents/file_list_all_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/agents/file_list_all_response.py">FileListAllResponse</a></code>
- <code title="post /agents/files/upload-url">client.agents.files.<a href="./src/mobilerun_sdk/resources/agents/files.py">upload_url</a>(\*\*<a href="src/mobilerun_sdk/types/agents/file_upload_url_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/agents/file_upload_url_response.py">FileUploadURLResponse</a></code>

## Conversations

Types:

```python
from mobilerun_sdk.types.agents import ConversationCreateResponse, ConversationListResponse
```

Methods:

- <code title="post /agents/{agentId}/chat/sessions">client.agents.conversations.<a href="./src/mobilerun_sdk/resources/agents/conversations.py">create</a>(agent_id, \*\*<a href="src/mobilerun_sdk/types/agents/conversation_create_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/agents/conversation_create_response.py">ConversationCreateResponse</a></code>
- <code title="get /agents/{agentId}/chat/sessions">client.agents.conversations.<a href="./src/mobilerun_sdk/resources/agents/conversations.py">list</a>(agent_id, \*\*<a href="src/mobilerun_sdk/types/agents/conversation_list_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/agents/conversation_list_response.py">ConversationListResponse</a></code>

## Requests

Types:

```python
from mobilerun_sdk.types.agents import (
    RequestRetrieveResponse,
    RequestListResponse,
    RequestListForAgentResponse,
    RequestRetrieveBySessionResponse,
)
```

Methods:

- <code title="get /agents/requests/{requestId}">client.agents.requests.<a href="./src/mobilerun_sdk/resources/agents/requests.py">retrieve</a>(request_id) -> <a href="./src/mobilerun_sdk/types/agents/request_retrieve_response.py">RequestRetrieveResponse</a></code>
- <code title="get /agents/requests">client.agents.requests.<a href="./src/mobilerun_sdk/resources/agents/requests.py">list</a>(\*\*<a href="src/mobilerun_sdk/types/agents/request_list_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/agents/request_list_response.py">RequestListResponse</a></code>
- <code title="get /agents/{agentId}/requests">client.agents.requests.<a href="./src/mobilerun_sdk/resources/agents/requests.py">list_for_agent</a>(agent_id, \*\*<a href="src/mobilerun_sdk/types/agents/request_list_for_agent_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/agents/request_list_for_agent_response.py">RequestListForAgentResponse</a></code>
- <code title="get /agents/sessions/{sessionId}/request">client.agents.requests.<a href="./src/mobilerun_sdk/resources/agents/requests.py">retrieve_by_session</a>(session_id) -> <a href="./src/mobilerun_sdk/types/agents/request_retrieve_by_session_response.py">RequestRetrieveBySessionResponse</a></code>

## Routines

Types:

```python
from mobilerun_sdk.types.agents import RoutineCreateResponse, RoutineCloneResponse
```

Methods:

- <code title="post /agents/{agentId}/routines">client.agents.routines.<a href="./src/mobilerun_sdk/resources/agents/routines.py">create</a>(agent_id, \*\*<a href="src/mobilerun_sdk/types/agents/routine_create_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/agents/routine_create_response.py">RoutineCreateResponse</a></code>
- <code title="post /agents/{agentId}/routines/{routineId}/clone">client.agents.routines.<a href="./src/mobilerun_sdk/resources/agents/routines.py">clone</a>(routine_id, \*, agent_id, \*\*<a href="src/mobilerun_sdk/types/agents/routine_clone_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/agents/routine_clone_response.py">RoutineCloneResponse</a></code>

# Assistant

## Conversations

Types:

```python
from mobilerun_sdk.types.assistant import (
    ConversationCreateResponse,
    ConversationUpdateResponse,
    ConversationListResponse,
    ConversationAbortResponse,
    ConversationAnswerPermissionResponse,
    ConversationAnswerQuestionResponse,
    ConversationHistoryResponse,
    ConversationRejectQuestionResponse,
    ConversationSendResponse,
    ConversationStreamResponse,
)
```

Methods:

- <code title="post /assistant/chat/sessions">client.assistant.conversations.<a href="./src/mobilerun_sdk/resources/assistant/conversations.py">create</a>(\*\*<a href="src/mobilerun_sdk/types/assistant/conversation_create_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/assistant/conversation_create_response.py">ConversationCreateResponse</a></code>
- <code title="patch /assistant/chat/sessions/{id}">client.assistant.conversations.<a href="./src/mobilerun_sdk/resources/assistant/conversations.py">update</a>(id, \*\*<a href="src/mobilerun_sdk/types/assistant/conversation_update_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/assistant/conversation_update_response.py">ConversationUpdateResponse</a></code>
- <code title="get /assistant/chat/sessions">client.assistant.conversations.<a href="./src/mobilerun_sdk/resources/assistant/conversations.py">list</a>(\*\*<a href="src/mobilerun_sdk/types/assistant/conversation_list_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/assistant/conversation_list_response.py">ConversationListResponse</a></code>
- <code title="post /assistant/chat/abort">client.assistant.conversations.<a href="./src/mobilerun_sdk/resources/assistant/conversations.py">abort</a>(\*\*<a href="src/mobilerun_sdk/types/assistant/conversation_abort_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/assistant/conversation_abort_response.py">ConversationAbortResponse</a></code>
- <code title="post /assistant/chat/permission">client.assistant.conversations.<a href="./src/mobilerun_sdk/resources/assistant/conversations.py">answer_permission</a>(\*\*<a href="src/mobilerun_sdk/types/assistant/conversation_answer_permission_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/assistant/conversation_answer_permission_response.py">ConversationAnswerPermissionResponse</a></code>
- <code title="post /assistant/chat/question">client.assistant.conversations.<a href="./src/mobilerun_sdk/resources/assistant/conversations.py">answer_question</a>(\*\*<a href="src/mobilerun_sdk/types/assistant/conversation_answer_question_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/assistant/conversation_answer_question_response.py">ConversationAnswerQuestionResponse</a></code>
- <code title="get /assistant/chat/sessions/{id}/messages">client.assistant.conversations.<a href="./src/mobilerun_sdk/resources/assistant/conversations.py">history</a>(id, \*\*<a href="src/mobilerun_sdk/types/assistant/conversation_history_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/assistant/conversation_history_response.py">ConversationHistoryResponse</a></code>
- <code title="post /assistant/chat/question/reject">client.assistant.conversations.<a href="./src/mobilerun_sdk/resources/assistant/conversations.py">reject_question</a>(\*\*<a href="src/mobilerun_sdk/types/assistant/conversation_reject_question_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/assistant/conversation_reject_question_response.py">ConversationRejectQuestionResponse</a></code>
- <code title="post /assistant/chat/message">client.assistant.conversations.<a href="./src/mobilerun_sdk/resources/assistant/conversations.py">send</a>(\*\*<a href="src/mobilerun_sdk/types/assistant/conversation_send_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/assistant/conversation_send_response.py">ConversationSendResponse</a></code>
- <code title="get /assistant/chat/stream">client.assistant.conversations.<a href="./src/mobilerun_sdk/resources/assistant/conversations.py">stream</a>(\*\*<a href="src/mobilerun_sdk/types/assistant/conversation_stream_params.py">params</a>) -> str</code>

# Messages

Types:

```python
from mobilerun_sdk.types import MessageRetrieveResponse, MessageListResponse
```

Methods:

- <code title="get /numbers/messages/{id}">client.messages.<a href="./src/mobilerun_sdk/resources/messages/messages.py">retrieve</a>(id) -> <a href="./src/mobilerun_sdk/types/message_retrieve_response.py">MessageRetrieveResponse</a></code>
- <code title="get /numbers/messages">client.messages.<a href="./src/mobilerun_sdk/resources/messages/messages.py">list</a>(\*\*<a href="src/mobilerun_sdk/types/message_list_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/message_list_response.py">MessageListResponse</a></code>

## Conversations

Types:

```python
from mobilerun_sdk.types.messages import ConversationListResponse, ConversationMarkReadResponse
```

Methods:

- <code title="get /numbers/messages/conversations">client.messages.conversations.<a href="./src/mobilerun_sdk/resources/messages/conversations.py">list</a>(\*\*<a href="src/mobilerun_sdk/types/messages/conversation_list_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/messages/conversation_list_response.py">ConversationListResponse</a></code>
- <code title="post /numbers/messages/conversations/read">client.messages.conversations.<a href="./src/mobilerun_sdk/resources/messages/conversations.py">mark_read</a>(\*\*<a href="src/mobilerun_sdk/types/messages/conversation_mark_read_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/messages/conversation_mark_read_response.py">ConversationMarkReadResponse</a></code>

# Numbers

Types:

```python
from mobilerun_sdk.types import (
    NumberCreateResponse,
    NumberRetrieveResponse,
    NumberUpdateResponse,
    NumberListResponse,
    NumberDeleteResponse,
    NumberCapacityResponse,
    NumberCountriesResponse,
)
```

Methods:

- <code title="post /numbers/phones">client.numbers.<a href="./src/mobilerun_sdk/resources/numbers/numbers.py">create</a>(\*\*<a href="src/mobilerun_sdk/types/number_create_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/number_create_response.py">NumberCreateResponse</a></code>
- <code title="get /numbers/phones/{id}">client.numbers.<a href="./src/mobilerun_sdk/resources/numbers/numbers.py">retrieve</a>(id) -> <a href="./src/mobilerun_sdk/types/number_retrieve_response.py">NumberRetrieveResponse</a></code>
- <code title="patch /numbers/phones/{id}">client.numbers.<a href="./src/mobilerun_sdk/resources/numbers/numbers.py">update</a>(id, \*\*<a href="src/mobilerun_sdk/types/number_update_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/number_update_response.py">NumberUpdateResponse</a></code>
- <code title="get /numbers/phones">client.numbers.<a href="./src/mobilerun_sdk/resources/numbers/numbers.py">list</a>(\*\*<a href="src/mobilerun_sdk/types/number_list_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/number_list_response.py">NumberListResponse</a></code>
- <code title="delete /numbers/phones/{id}">client.numbers.<a href="./src/mobilerun_sdk/resources/numbers/numbers.py">delete</a>(id) -> <a href="./src/mobilerun_sdk/types/number_delete_response.py">NumberDeleteResponse</a></code>
- <code title="get /numbers/phones/capacity">client.numbers.<a href="./src/mobilerun_sdk/resources/numbers/numbers.py">capacity</a>(\*\*<a href="src/mobilerun_sdk/types/number_capacity_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/number_capacity_response.py">NumberCapacityResponse</a></code>
- <code title="get /numbers/phones/countries">client.numbers.<a href="./src/mobilerun_sdk/resources/numbers/numbers.py">countries</a>() -> <a href="./src/mobilerun_sdk/types/number_countries_response.py">NumberCountriesResponse</a></code>

## Messages

Types:

```python
from mobilerun_sdk.types.numbers import (
    MessageDeletion,
    MessageListResponse,
    MessageDeleteResponse,
    MessageSendResponse,
)
```

Methods:

- <code title="get /numbers/phones/{id}/messages">client.numbers.messages.<a href="./src/mobilerun_sdk/resources/numbers/messages.py">list</a>(id, \*\*<a href="src/mobilerun_sdk/types/numbers/message_list_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/numbers/message_list_response.py">MessageListResponse</a></code>
- <code title="delete /numbers/messages/{id}">client.numbers.messages.<a href="./src/mobilerun_sdk/resources/numbers/messages.py">delete</a>(id) -> <a href="./src/mobilerun_sdk/types/numbers/message_delete_response.py">MessageDeleteResponse</a></code>
- <code title="post /numbers/phones/{id}/messages">client.numbers.messages.<a href="./src/mobilerun_sdk/resources/numbers/messages.py">send</a>(id, \*\*<a href="src/mobilerun_sdk/types/numbers/message_send_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/numbers/message_send_response.py">MessageSendResponse</a></code>

# Store

## Apps

Types:

```python
from mobilerun_sdk.types.store import AppListResponse
```

Methods:

- <code title="get /store/apps">client.store.apps.<a href="./src/mobilerun_sdk/resources/store/apps.py">list</a>(\*\*<a href="src/mobilerun_sdk/types/store/app_list_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/store/app_list_response.py">AppListResponse</a></code>

## Requests

Types:

```python
from mobilerun_sdk.types.store import RequestCreateResponse
```

Methods:

- <code title="post /store/requests">client.store.requests.<a href="./src/mobilerun_sdk/resources/store/requests.py">create</a>(\*\*<a href="src/mobilerun_sdk/types/store/request_create_params.py">params</a>) -> <a href="./src/mobilerun_sdk/types/store/request_create_response.py">RequestCreateResponse</a></code>
