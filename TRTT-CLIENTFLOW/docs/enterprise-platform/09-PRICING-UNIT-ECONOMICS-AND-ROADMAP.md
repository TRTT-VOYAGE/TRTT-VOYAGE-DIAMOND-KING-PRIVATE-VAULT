# Fair Pricing, Unit Economics and Delivery Roadmap

**Status:** Commercial hypothesis; market research and cost data pending.  
**Pricing:** NOT SET.  
**Production cost:** NOT MEASURED.

## Equal quality principle

Every customer receives the same baseline security, tenant isolation, data export, correct calculations, account protection and privacy controls. A lower price must not mean weaker security or hidden data use.

## Possible plan structure

- Free: personal/small workspace with clearly disclosed capacity limits.
- Starter: affordable entry for individuals and micro-businesses.
- Professional: collaboration and workflow capacity for growing teams.
- Business: multi-team administration and advanced reporting.
- Enterprise: advanced governance, support and negotiated scale.

These are product hypotheses, not published plans or prices.

## Cost model before pricing

For each active workspace, estimate and measure:
- compute and database usage;
- storage, attachments and backups;
- network and egress;
- email, SMS and notification delivery;
- payment processing and taxes;
- support and abuse handling;
- monitoring, security updates and incident response;
- recovery capacity and operational staffing.

Calculate contribution margin by customer segment and usage percentile. Include heavy users and abuse scenarios; do not price solely from average usage.

## Low-price strategy

1. Keep the initial architecture simple and avoid unnecessary microservices.
2. Prefer open standards and portable components.
3. Avoid paid AI calls in core workflows.
4. Use transparent quotas and warnings before overage.
5. Do not sell customer data or conceal processor use.
6. Test real willingness-to-pay and support cost with pilot customers.
7. Publish competitor comparisons only with dated, sourced evidence.

Do not claim "cheapest in market" until a current, comparable competitor survey and sustainable cost model support it.

## Roadmap and exit criteria

### Stage A — discovery
Interview representative users and map one high-frequency workflow. Exit: evidence-backed first segment and prioritized jobs-to-be-done.

### Stage B — secure vertical slice
Build one complete workflow from sign-in through record creation, permission check, audit and export using synthetic data. Exit: tests pass, tenant isolation demonstrated, no paid dependency without approval.

### Stage C — CRM core
Deliver client, lead, opportunity, task and activity lifecycle. Exit: functional, security, accessibility and data lifecycle acceptance.

### Stage D — invoice and ERP foundations
Deliver correct invoice lifecycle and independently scoped ERP operations. Exit: arithmetic, stock/finance invariants and specialist reviews where required.

### Stage E — platform expansion
Add integrations, analytics and AI only where user demand, permissions, reliability and unit economics are demonstrated.

### Stage F — launch readiness
Complete legal/privacy review, support, backup/restore drill, security review, load tests and five-gate evidence.

## Risks

| Risk | Mitigation |
|---|---|
| Price below sustainable cost | Measure unit economics before launch |
| Overbuilding for an unvalidated market | Ship one validated vertical slice |
| 1M LOC target encourages bloat | LOC is a report, never a quality gate |
| AI provider costs grow unpredictably | Opt-in adapters, budgets and disable switch |
| Multi-tenant data leakage | Server-side isolation and negative tests |
| Regulatory/accounting errors | Jurisdiction-specific qualified review |
| Dependency/license surprise | Per-resource rights and supply-chain gates |

**Truth status:** no prices, market leadership, user validation or production costs have been established.