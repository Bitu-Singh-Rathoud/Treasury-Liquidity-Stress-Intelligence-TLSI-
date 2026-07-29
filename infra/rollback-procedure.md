# Rollback Procedure

1. Stop traffic to the latest deployment slot.
2. Redeploy the previously known-good backend and frontend artifacts.
3. Repoint load balancer routing to the stable slot.
4. If a migration caused impact, restore from backup and re-apply last stable migration state.
5. Run smoke tests for health, forecast, stress, and anomaly endpoints.
6. Confirm dashboard pages recover and incident status is resolved.
