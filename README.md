# Photo Automation Pipeline

A fully autonomous, 24/7 cloud-ready pipeline for processing RAW photos at scale (28,000+ files/month). This system eliminates manual photo editing by automatically applying client-specific XMP presets to Sony ARW RAW files and managing the end-to-end file lifecycle.

## 🚀 Key Features

- **Zero Human Involvement:** Fully automated from Dropbox upload to JPEG delivery.
- **Intelligent Preset Mapping:** Dynamically resolves XMP presets based on client/folder configuration (e.g., Automotive, Landscapes).
- **Sidecar Workflow:** Improved compatibility with `darktable-cli` (5.0+) using automated XMP sidecar placement.
- **High-Performance Orchestration:** Powered by **Celery & Redis** for parallel processing and reliable task management.
- **Automated Lifecycle:** 
  - Downloads RAW files from Dropbox.
  - Processes ARW -> JPEG using `darktable-cli`.
  - Uploads finished JPEGs to designated client `/Out` folders.
  - Archives original RAWs to `/Archive` folders.
- **Robustness & Error Handling:** 
  - **Exponential Backoff:** Automatic retries for Dropbox API transient failures.
  - **Quarantine System:** Problematic files are automatically moved to `/Quarantine` for manual review.

## 🛠 Tech Stack

- **Language:** Python 3.11+
- **Task Queue:** Celery (with Redis broker)
- **Integrations:** Dropbox Python SDK
- **Image Engine:** darktable-cli (command-line RAW processing)
- **Config:** YAML-based client management

## 📋 Prerequisites

- **Python 3.11+**
- **Redis Server:** Required for task orchestration.
- **darktable-cli:** Required for RAW image rendering.
  - *Linux:* `sudo apt install darktable`
  - *macOS:* `brew install darktable`
- **Dropbox App:** You need a Dropbox app with `files.content.read` and `files.content.write` scopes.

---

## 💻 Local Deployment

Follow these steps to get the pipeline running on your local machine.

### 1. Clone and Environment Setup
```bash
git clone https://github.com/HaritsAcheiz/photo-editing-automation.git
cd photo-editing-automation
python -m venv .venv
source .venv/bin/activate  # On Windows use `.venv\Scripts\activate`
pip install -r requirements.txt
```

### 2. Configure Client Mappings
Create or edit `config/clients.yaml`. This file tells the system which preset to use for each client.
```yaml
clients:
  client_a:
    preset: "presets/automotive_standard.xmp"
    output_folder: "/Out"
  landscape_client:
    preset: "presets/natural_landscape.xmp"
    output_folder: "/Landscape_Out"
```

### 3. Add XMP Presets
Ensure your client XMP files are placed in the `presets/` directory as referenced in the YAML config.

### 4. Start Infrastructure (Redis)
The simplest way is via Docker:
```bash
docker run -d --name redis-pipeline -p 6379:6379 redis
```

### 5. Start the Celery Worker
The worker processes the photo tasks in the background.
```bash
# Ensure you are in the project root and venv is active
PYTHONPATH=. .venv/bin/celery -A app.tasks worker --loglevel=info
```

---

## 📖 How to Use

Currently, the system processes files when a task is submitted to the queue. You can trigger processing manually or via a script.

### Triggering a Processing Job
Create a simple script (e.g., `trigger.py`) to send a file to the pipeline:

```python
from app.tasks import process_photo_task

# Configuration
ACCESS_TOKEN = "YOUR_DROPBOX_TOKEN"
CLIENT_ID = "landscape_client"
RAW_FILE_PATH = "/In/DSC00091.ARW" # Path inside your Dropbox

# Submit the task
process_photo_task.delay(
    client_id=CLIENT_ID,
    raw_path=RAW_FILE_PATH,
    access_token=ACCESS_TOKEN,
    config_path="config/clients.yaml"
)
print("Task submitted to the pipeline!")
```

### Monitoring Progress
1. **Logs:** Watch the Celery worker terminal. It will log every step (Download -> Process -> Upload -> Archive).
2. **Dropbox:** 
   - Check the client's output folder (e.g., `/Landscape_Out/`) for your processed JPEG.
   - Check the `/Archive/` folder to see the original RAW file move there after success.
   - If something goes wrong, check the `/Quarantine/` folder.

---

## 📂 Project Structure

- `app/`: Core application logic.
  - `tasks.py`: Celery task definitions (handles sidecar XMP logic).
  - `services/`: External integrations (Dropbox, RawProcessor).
  - `core/`: Business logic (PresetManager).
- `config/`: Configuration files (YAML client mappings).
- `presets/`: XMP color preset storage.
- `tests/`: Automated test suite.
