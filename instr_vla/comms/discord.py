from __future__ import annotations


class DiscordAdapter:
    def publish(self, *args, **kwargs):
        raise NotImplementedError("Discord integration is intentionally left as an adapter extension point.")
