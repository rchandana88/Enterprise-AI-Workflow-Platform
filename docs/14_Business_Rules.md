# Business Rules

## Authentication Rules

- Username must be unique.
- Password must contain at least 8 characters.
- JWT is mandatory for secured APIs.

---

## Tenant Rules

- Every tenant has isolated data.
- Tenant branding is configurable.
- Tenant users cannot access other tenant data.

---

## Workflow Rules

- Only published workflows can execute.
- Draft workflows cannot execute.
- Every workflow maintains version history.

---

## Rule Engine Rules

- Rules must be validated before publishing.
- Rule execution should be logged.

---

## Form Rules

- Draft forms cannot be submitted.
- Published forms are available to users.

---

## Security Rules

- RBAC must be enforced.
- Passwords are hashed.
- Refresh Tokens are supported.
- MFA is available.