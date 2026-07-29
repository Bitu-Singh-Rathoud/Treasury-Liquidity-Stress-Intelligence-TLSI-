# Release Checklist

- Confirm backend lint, test, and build checks are green.
- Confirm frontend lint, test, and build checks are green.
- Verify migration scripts are applied in target environment.
- Validate forecast, stress, and anomaly endpoints via smoke tests.
- Validate dashboard forecast, stress, and anomaly pages against target API.
- Confirm observability signals (health, metrics, logs) are visible.
- Confirm rollback package is available before deployment.
