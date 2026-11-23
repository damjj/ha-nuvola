from __future__ import annotations

import logging

import voluptuous as vol
from homeassistant import config_entries
from homeassistant.const import CONF_PASSWORD, CONF_USERNAME

from .api import NuvolaAPI, NuvolaAuthError
from .const import CONF_SESSION_COOKIE, DOMAIN

_LOGGER = logging.getLogger(__name__)


class ConfigFlow(config_entries.ConfigFlow, domain=DOMAIN):
    VERSION = 1

    async def async_step_user(self, user_input=None):
        errors = {}
        if user_input is not None:
            cookie = (user_input.get(CONF_SESSION_COOKIE) or "").strip()
            username = (user_input.get(CONF_USERNAME) or "").strip()
            password = user_input.get(CONF_PASSWORD) or ""

            if cookie and (username or password):
                errors["base"] = "choose_one_auth_method"
            elif not cookie and (not username or not password):
                errors["base"] = "missing_credentials"
            else:
                try:
                    api = NuvolaAPI(
                        username=username or None,
                        password=password or None,
                        session_cookie=cookie or None,
                    )
                    try:
                        students = await api.students()
                    finally:
                        await api.close()
                except (NuvolaAuthError, ValueError) as err:
                    _LOGGER.warning("Nuvola authentication failed during setup: %s", str(err))
                    errors["base"] = "invalid_auth"
                except Exception:
                    _LOGGER.exception("Unexpected error while configuring Nuvola")
                    errors["base"] = "unknown"
                else:
                    if cookie:
                        data = {CONF_SESSION_COOKIE: cookie}
                        title = "Nuvola SPID/CIE"
                    else:
                        data = {CONF_USERNAME: username, CONF_PASSWORD: password}
                        title = username
                    _LOGGER.info("Nuvola authentication successful; %d students found", len(students))
                    return self.async_create_entry(title=title, data=data)

        return self.async_show_form(
            step_id="user",
            data_schema=vol.Schema({
                vol.Optional(CONF_USERNAME): str,
                vol.Optional(CONF_PASSWORD): str,
                vol.Optional(CONF_SESSION_COOKIE): str,
            }),
            errors=errors,
            description_placeholders={},
        )
