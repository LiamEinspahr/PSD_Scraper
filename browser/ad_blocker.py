from PySide6.QtWebEngineCore import QWebEngineUrlRequestInterceptor

BLOCKED_HOSTS = ["pubmatic.com", "imasdk.googleapis.com", "doubleclick.net", "audigent.com"]


class AdBlocker(QWebEngineUrlRequestInterceptor):
    def interceptRequest(self, info):
        host = info.requestUrl().host()
        for blocked in BLOCKED_HOSTS:
            if host == blocked or host.endswith("." + blocked):
                info.block(True)
                return