# Technology Stack: GameChanger Data Ingestion

**Project:** Scoreboard Data Ingestion
**Researched:** 2024-05-06

## Recommended Stack

### Core Framework / Language
| Technology | Version | Purpose | Why |
|------------|---------|---------|-----|
| Python | 3.10+ | Primary ingestion language | Best ecosystem for data processing and browser automation. |

### Data Extraction
| Technology | Version | Purpose | Why |
|------------|---------|---------|-----|
| Playwright | Latest | Browser Automation | Handles SPA rendering and network interception (bypassing `gc-signature` logic). |
| gamechanger-client | Latest | Unofficial API Wrapper | Useful as a reference or for simpler tasks if `GC_TOKEN` is available. |

### Data Processing
| Technology | Version | Purpose | Why |
|------------|---------|---------|-----|
| Pandas | Latest | CSV/JSON Processing | Industry standard for cleaning and transforming sports stats. |
| PyMuPDF / Camelot | Latest | PDF Parsing | For extracting data from the official GameChanger Box Score PDFs. |

### Infrastructure (Optional)
| Technology | Version | Purpose | Why |
|------------|---------|---------|-----|
| Docker | Latest | Execution environment | Ensures consistent Playwright/Chromium environment. |

## Alternatives Considered

| Category | Recommended | Alternative | Why Not |
|----------|-------------|-------------|---------|
| Scraping | Playwright | Scrapy / BeautifulSoup | GameChanger is an SPA; static scrapers won't find data in initial HTML. |
| Language | Python | Node.js | While Node.js has great Playwright support, Python is better for subsequent data analysis. |

## Installation

```bash
# Core
pip install playwright pandas pymupdf

# Install browser binaries
playwright install chromium

# Community client (optional)
pip install gamechanger-client
```

## Sources

- [TheAlanNix/gamechanger-client](https://github.com/TheAlanNix/gamechanger-client)
- [GameChanger Web Portal](https://web.gc.com)
- [Official GameChanger Help Center](https://gc.com/help)
