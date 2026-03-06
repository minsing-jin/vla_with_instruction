from __future__ import annotations


class SlackAdapter:
    def publish(self, *args, **kwargs):
        raise NotImplementedError("Slack integration is intentionally left as an adapter extension point.")
