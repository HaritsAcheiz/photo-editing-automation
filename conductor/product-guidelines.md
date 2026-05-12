# Product Guidelines - Automotive Photo Pipeline

## Performance Standards
- **Turnaround Time:** Target processing speed is **Near Real-time** (ideally under 1 minute per photo). The system must prioritize rapid delivery to ensure marketing materials are available almost immediately after upload.
- **Scalability:** Must support parallel processing to maintain performance during peak upload periods of up to 28,000 files per month.

## Observability & Monitoring
- **Monitoring Dashboard:** A central dashboard (e.g., CloudWatch, Grafana, or a custom web UI) must be implemented to track system health, processing throughput, and error rates.
- **Logging:** Detailed execution logs must be maintained for troubleshooting and auditing automated decisions.
- **Alerting:** Real-time notifications for critical system failures or high error rates.

## Data & Archival Management
- **Indefinite Archiving:** Original Sony ARW RAW files must be moved to a dedicated archive folder and preserved indefinitely. The system should manage these archives efficiently to prevent storage bloat in the active processing zone.
- **File Integrity:** Ensure that the original metadata is preserved throughout the processing lifecycle.

## Security & Privacy
- **Credential Management:** All API keys (Dropbox), cloud credentials, and sensitive configurations must be **encrypted at rest** and managed using secure secret managers.
- **Access Control:** System access and configuration updates must be restricted to authorized users/IPs to prevent unauthorized modifications to the automation logic or client presets.
- **Zero-Trust for Uploads:** The system should validate all incoming files to ensure they are valid Sony ARW files before processing.

## Maintenance & Documentation
- **Technical Documentation:** Provide clear documentation for managing the centralized configuration and updating client-preset mappings.
- **Automated Workflows:** The system should be designed for "zero-touch" operation, requiring manual intervention only for configuration changes or error resolution.
