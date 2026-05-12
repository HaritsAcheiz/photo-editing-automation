# Tech Stack - Automotive Photo Pipeline

## Core Backend
- **Language:** **Python 3.11+**
  - *Rationale:* Robust ecosystem for image processing, cloud SDKs, and automation.
- **Task Queue:** **Celery** with **Redis**
  - *Rationale:* Enables parallel processing of photo batches and reliable retry mechanisms for failed tasks.

## Image Processing & Automation
- **RAW Processing Engine:** **Darktable-CLI** or **RawPy**
  - *Rationale:* Required for high-fidelity Sony ARW (RAW) decoding and applying XMP color presets via command-line automation.
- **Image Manipulation:** **Pillow (PIL)**
  - *Rationale:* Efficient handling of JPEG exports, quality control, and potential watermarking.

## Infrastructure & Cloud
- **Cloud Provider:** **AWS (Amazon Web Services)**
  - **EC2 (Graviton/T-series):** High-performance compute for image rendering.
  - **Secrets Manager:** Secure storage for storage for Dropbox API keys and credentials.
- **Integration:** **Dropbox Python SDK**
  - *Rationale:* Official support for monitoring folders and managing file transfers.

## Observability & Security
- **Monitoring:** **Grafana + Prometheus**
  - *Rationale:* Real-time visualization of processing throughput and system health.
- **Error Tracking:** **Sentry**
  - *Rationale:* Automated alerting for code exceptions or processing failures.
- **Security:** **IAM Roles & VPC**
  - *Rationale:* Restricts system access and ensures secure communication between cloud components.

## Configuration Management
- **Centralized Config:** **YAML or JSON** stored in a secure S3 bucket or environment variables.
  - *Rationale:* Simple and versionable way to manage client-to-preset mappings.
