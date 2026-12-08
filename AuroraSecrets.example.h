#pragma once
// Home Assistant connection for the AC page.
//
// 1. Copy this file to AuroraSecrets.h (same folder). AuroraSecrets.h is
//    gitignored so your token never ends up in version control.
// 2. HA_BASE_URL: your Home Assistant on the local network, plain http://
//    (no trailing slash needed), e.g. "http://192.168.1.50:8123".
// 3. HA_TOKEN: Home Assistant -> your profile -> Security -> Long-lived access
//    tokens -> Create token. Paste the whole string.
// 4. HA_CLIMATE_ENTITY: the AC's entity ID, e.g. "climate.living_room"
//    (Settings -> Devices & services -> Entities, search "climate.").
//
// Without AuroraSecrets.h the sketch still builds; the AC page then shows
// "Add AuroraSecrets.h".

#define HA_BASE_URL       "http://192.168.1.50:8123"
#define HA_TOKEN          "paste-your-long-lived-access-token-here"
#define HA_CLIMATE_ENTITY "climate.living_room"
