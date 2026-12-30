import pytest
from PySide6.QtCore import QUrl
from browser.ad_blocker import AdBlocker


# Stands in for the QWebEngineUrlRequestInfo that the browser normally passes in, which tests
# can't build themselves. It has only the two methods AdBlocker uses, and remembers block().
class FakeRequestInfo:
    def __init__(self, url):
        self.url = QUrl(url)
        self.blocked = False

    def requestUrl(self):
        return self.url

    def block(self, should_block):
        self.blocked = should_block


# Each blocked host, plus subdomains of them at any depth.
BLOCKED_URLS = [
    "https://pubmatic.com/",
    "https://imasdk.googleapis.com/js/sdkloader/ima3.js",
    "https://doubleclick.net/",
    "https://audigent.com/",
    "https://ads.pubmatic.com/AdServer/js/pwt.js",
    "https://securepubads.g.doubleclick.net/tag/js/gpt.js",
    "https://a.b.audigent.com/",
]

# The site itself, plus look-alikes that must not be caught by the subdomain rule.
ALLOWED_URLS = [
    "https://pokemonshowdown.com/",
    "https://play.pokemonshowdown.com/",
    "https://notdoubleclick.net/",
    "https://doubleclick.net.example.com/",
    "https://googleapis.com/",
    "https://fonts.googleapis.com/css",
    "data:text/plain,no-host",
]


def run_blocker(url):
    blocker = AdBlocker()
    info = FakeRequestInfo(url)
    blocker.interceptRequest(info)
    return info


@pytest.mark.parametrize("url", BLOCKED_URLS)
def test_ad_blocker_blocks_ad_hosts(url):

    # Act
    info = run_blocker(url)

    # Assert
    assert info.blocked == True


@pytest.mark.parametrize("url", ALLOWED_URLS)
def test_ad_blocker_allows_other_hosts(url):

    # Act
    info = run_blocker(url)

    # Assert
    assert info.blocked == False
