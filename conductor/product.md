# Initial Concept
I run a photography and marketing agency handling automotive dealership photos. We process approximately 28,000 Sony ARW RAW files per month across multiple clients.
I need a developer to build a fully automated pipeline that requires zero human involvement once set up.
The workflow:
	1.	Photographer uploads RAW files to a Dropbox folder
	2.	System automatically detects new files
	3.	Applies the correct XMP color preset per client
	4.	Exports finished JPEGs to a Dropbox output folder
	5.	Moves original RAWs to an archive folder
Runs 24/7 in the cloud. I already have XMP presets built per client.
I am open to any solution you recommend, Python script, cloud server, Lightroom automation, or anything else that works reliably at this scale.
Deliverables:
	•	Fully working automated system
	•	Simple documentation to manage it
	•	Quick walkthrough call on completion

# Product Definition - Automotive Photo Pipeline

## Vision
A fully autonomous, 24/7 cloud-based pipeline for processing automotive dealership photos at scale (28,000+ files/month). The system eliminates manual photo editing by automatically applying client-specific XMP presets to Sony ARW RAW files and managing the end-to-end file lifecycle.

## Core Goals
- **Zero Human Involvement:** From upload to delivery, the process is fully automated.
- **Reliability at Scale:** Handles high volumes and bursts of uploads using parallel processing.
- **Accuracy:** Applies the correct color presets per client using a centralized configuration.

## Features
### 1. Automated Ingestion & Detection
- Monitors Dropbox folders for new Sony ARW RAW files.
- Triggers processing immediately upon file detection.

### 2. Intelligent Preset Application
- Utilizes a **Centralized Configuration** to map clients to their respective XMP color presets.
- Applies presets accurately to maintain brand consistency for each dealership.

### 3. High-Performance Processing
- **Parallel Processing:** Executes multiple editing tasks simultaneously to ensure timely delivery during peak upload periods.
- **Quality Control:** Exports high-quality JPEGs optimized for the automotive marketing industry.

### 4. Automated File Lifecycle Management
- **Output:** Saves processed JPEGs to designated Dropbox output folders.
- **Archiving:** Moves original RAW files to an archive folder after successful processing.
- **Cleanup:** Ensures the input directory remains clean and ready for new uploads.

### 5. Robust Error Handling
- **Retry Mechanism:** Automatically retries processing in case of transient failures.
- **Quarantine Folder:** Moves corrupted or problematic files to a dedicated folder for manual review.
- **Admin Notifications:** Alerts agency staff immediately if a critical error occurs.

## Technical Scope
- Support for Sony ARW RAW format.
- Integration with Dropbox API.
- Cloud-hosted (24/7 availability).
- XMP preset application (compatible with Lightroom/Adobe standards).
