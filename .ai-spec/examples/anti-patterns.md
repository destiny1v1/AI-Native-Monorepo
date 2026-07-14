# Anti-Pattern Examples

## Duplicate Utility

Counterexample:

```text
src/utils/date.ts
src/common/date-helper.ts
src/billing/date.ts
```

Preferred:

```text
src/platform/date/
src/billing/settlement-calendar/
```

The platform module owns general date formatting. Billing owns settlement-specific business rules.

## God Service

Counterexample:

```text
src/services/AppService.ts
```

with methods for auth, billing, notifications, analytics, and users.

Preferred:

```text
src/auth/
src/billing/
src/notification/
src/analytics/
src/user-profile/
```

Each module owns one business capability and exposes explicit public APIs.
