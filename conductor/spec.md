# Specification - Core Automated RAW-to-JPEG Pipeline

## Overview
This track implements the foundational automation for the automotive photo pipeline. It focuses on the end-to-end flow: detecting Sony ARW files in Dropbox, applying XMP presets via a raw engine, exporting JPEGs, and archiving the originals.

## Functional Scope
1. **Dropbox Monitor:** A service that polls or receives webhooks from Dropbox to detect new files in specific client folders.
2. **Preset Resolver:** Logic to map the detected folder/client to a specific XMP preset file using a central configuration.
3. **Processing Engine:** A wrapper for `darktable-cli` (or similar) that takes an ARW + XMP and produces a high-quality JPEG.
4. **Lifecycle Manager:** Logic to upload the JPEG to the output folder and move the original ARW to an archive.
5. **Error Handling:** Basic retry logic and a quarantine mechanism for failed files.

## Technical Details
- **Language:** Python 3.11+
- **Integration:** Dropbox API (v2)
- **Image Tool:** `darktable-cli`
- **Orchestration:** `Celery` + `Redis`
