# Migration

1. List the consumers and contracts, the order things deploy in, who owns each part, and whether rollback is possible.
2. Preparing a migration is not permission to run it. Get approval before changing live data or schemas, deploying, or making a breaking transition. State the exact operation, the evidence, the risks and the limits on recovery.
3. Match the deployment order to the actual consumers. Use expand, migrate, contract when old and new versions must coexist. Add dual reads or writes only when needed, and say when they will be removed.
4. Check forward and backward compatibility, partial failure, retries and the migrated data itself, using representative existing data.
5. Never claim that rollback is possible once a destructive step has made it impossible, or that a fallback works unless it was tested.
