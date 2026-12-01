# 🎨 Art-Gallery-AI-Marketing — Free Open-Source Fine Art Marketing & Gallery Social Pipeline

[![License: AGPL v3](https://img.shields.io/badge/License-AGPLv3-blue.svg)](https://www.gnu.org/licenses/agpl-3.0)
[![Stack: Flask + Gemini + Meta Graph](https://img.shields.io/badge/Stack-Flask%20%7C%20Gemini%20%7C%20Meta%20Graph-orange.svg)](Prototype/)

![Art-Gallery-AI-Marketing Architecture](docs/architecture.png)

> **Free, open-source intelligent content automation pipeline** for art galleries, independent painters, and exhibition curators, leveraging Google Gemini AI for artistic storytelling, MySQL catalog tracking, and the Meta Instagram Graph API.

- **License:** `AGPL-3.0-or-later` ([LICENSE](LICENSE)) | **Cite:** [CITATION.cff](CITATION.cff) | **Contribute:** [CONTRIBUTING.md](CONTRIBUTING.md)
- **Commercial Licensing:** Contact **Suraj Prakash Surve** (`@surajsurve4511` / [surajsurve4511.github.io](https://surajsurve4511.github.io))
- **Tags:** `#art-marketing` `#instagram-graph-api` `#gemini-ai` `#flask` `#python` `#mysql` `#apscheduler` `#open-source`

---

## 📐 System Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                 Curator & Ingestion Layer                   │
│  ┌───────────────────────┐         ┌─────────────────────┐  │
│  │ Flask Web Management  │         │ Excel Bulk Importer │  │
│  │ UI (`src/app.py`)     │         │ (`user_posts.xlsx`) │  │
│  └───────────┬───────────┘         └──────────┬──────────┘  │
└──────────────┼────────────────────────────────┼─────────────┘
               │                                │
               ▼                                ▼
┌─────────────────────────────────────────────────────────────┐
│             Artistic Intelligence Engine (Python)           │
│  ┌───────────────────────────────────────────────────────┐  │
│  │ Gemini Vision & Language API                          │  │
│  │ • Art style recognition & palette analysis            │  │
│  │ • Emotional storytelling & artist statement synthesis │  │
│  │ • Dynamic niche art hashtag optimization              │  │
│  └───────────────────────────┬───────────────────────────┘  │
└──────────────────────────────┼──────────────────────────────┘
                               │
                               ▼
┌─────────────────────────────────────────────────────────────┐
│             Database, Scheduling & Distribution             │
│  ┌──────────────────┐  ┌────────────────┐  ┌──────────────┐ │
│  │ MySQL Catalog DB │  │ APScheduler    │  │ Meta Graph   │ │
│  │ (`schema.sql`)   │  │ Timed Dispatch │  │ Instagram API│ │
│  └──────────────────┘  └────────────────┘  └──────────────┘ │
└─────────────────────────────────────────────────────────────┘
```

---

## ✨ Key Features

- **Art-Centric Content Generation**: Generates contextual captions, emotional narratives, painter biographies, and curated art hashtags using Google Gemini AI.
- **Official Meta Instagram Graph Integration**: Compliant automated publishing for single images, carousels, and gallery collections via Instagram Business accounts.
- **Curator Web Dashboard**: Lightweight Flask web interface to preview generated captions, review artwork details, and manually queue posts.
- **Bulk Excel Ingestion**: Mass upload artwork metadata, artist names, medium types (Oil, Acrylic, Watercolor), and image URLs via spreadsheets.
- **Artwork & Engagement Analytics**: MySQL tracking system recording post impressions, likes, comments, and historical gallery reach.

---

## 💻 Tech Stack

| Category | Technology | Description |
|---|---|---|
| **Backend Framework** | Python 3.8+ & Flask | Core orchestration and curator web portal |
| **Generative AI** | Google Gemini API | Multimodal artwork analysis and creative copy generation |
| **Social API** | Meta Instagram Graph API | Official media container creation and publishing |
| **Database** | MySQL | Artwork metadata, scheduled queues, and performance metrics |
| **Scheduler** | APScheduler | Background job execution and scheduled posting |
| **Data Ingestion** | OpenPyXL / Pandas | Excel-based bulk artwork staging |

---

## 📋 Prerequisites & System Requirements

- **Python**: v3.8 or higher
- **MySQL Server**: v8.0+ running locally or in cloud
- **Google Gemini API Key**: From Google AI Studio
- **Meta Developer Account**:
  - Instagram Professional/Business Account linked to a Facebook Page
  - Valid Instagram Graph API User Access Token and Instagram Business Account ID

---

## 🚀 Installation & Quickstart

```bash
# 1. Navigate to the Prototype directory
cd "/home/suraj/Suraj/MY_OS/Art Of Living/Prototype"

# 2. Set up Python virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# 3. Install required packages
pip install -r requirements.txt

# 4. Initialize the MySQL database
mysql -u root -p < database/schema.sql

# 5. Configure environment and credentials
# Edit config/config.py with your Gemini API Key, MySQL credentials, and Instagram tokens

# 6. Launch the curator management dashboard
python src/app.py

# 7. Or run the automated posting daemon
python main.py
```

Access the gallery portal at `http://localhost:5000`.

---

## 📂 Directory Structure

```
Art Of Living/
├── AUTOMATIC/              # Shared enterprise Instagram automation core
└── Prototype/              # Dedicated fine art marketing suite
    ├── config/             # System credentials and API settings
    ├── database/
    │   └── schema.sql      # Database tables for artworks, posts, and metrics
    ├── main.py             # CLI runner for automated queue processing
    ├── requirements.txt    # Python library dependencies
    ├── src/
    │   └── app.py          # Flask curation dashboard
    ├── static/             # CSS styling, artwork previews, and UI scripts
    └── templates/          # Jinja2 HTML templates for post management
```

---

## 👤 Author & Attribution

- **Author**: Suraj Prakash Surve
- **Project**: Art Of Living Instagram Marketing System
- **License**: Open-Source under the [MIT License](LICENSE)
