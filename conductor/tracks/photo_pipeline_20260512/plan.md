# Implementation Plan - Core Automated RAW-to-JPEG Pipeline

## Phase 1: Environment & Integration Setup [checkpoint: e9f4537]
- [x] Task: Project Scaffolding (494fe99)
    - [x] Initialize Python environment (venv, requirements.txt)
    - [x] Set up basic project structure (app/, tests/, config/)
- [x] Task: Dropbox API Foundation (6787c3e)
    - [x] Implement Dropbox client with authentication (OAuth2)
    - [x] Write tests for folder listing and file download
- [x] Task: Conductor - User Manual Verification 'Phase 1: Environment & Integration Setup' (Protocol in workflow.md)

## Phase 2: Core Processing Engine [checkpoint: cc596aa]
- [x] Task: Raw Processing Wrapper (f2f6691)
    - [x] Write tests for darktable-cli integration
    - [x] Implement wrapper to apply XMP to ARW and export JPEG
- [x] Task: Client Preset Mapping (0a69319)
    - [x] Implement YAML-based configuration for client-to-preset mapping
    - [x] Write unit tests for mapping resolution
- [x] Task: Conductor - User Manual Verification 'Phase 2: Core Processing Engine' (Protocol in workflow.md)

## Phase 3: Automation & Lifecycle [checkpoint: 09b44f5]
- [x] Task: Celery Task Orchestration (1be34d9)
    - [x] Set up Celery worker and Redis broker
    - [x] Implement the core processing task as a background job
- [x] Task: File Lifecycle Management (396a09c)
    - [x] Implement JPEG upload and ARW archival logic
    - [x] Write integration tests for the full lifecycle
- [x] Task: Conductor - User Manual Verification 'Phase 3: Automation & Lifecycle' (Protocol in workflow.md)

## Phase 4: Final Polishing & Robustness [checkpoint: 72992b8]
- [x] Task: Basic Logging & Error Handling (d0d5c21)
    - [x] Implement retry logic for Dropbox API calls
    - [x] Set up basic logging and 'Quarantine' folder for failures
- [x] Task: Conductor - User Manual Verification 'Phase 4: Final Polishing & Robustness' (Protocol in workflow.md)
