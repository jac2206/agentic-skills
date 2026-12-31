# Illustrative strategy scenarios

These are unexecuted decision examples, not provider prescriptions, cost quotes,
deployment evidence or authorization to create resources. Apply the Skill's
inspection, selection and effect boundaries to each real project.

## Enterprise application on AWS

An application with an existing AWS account, availability targets and an
operations team may use its established deployment platform; ECS and managed
services are candidates if requirements justify them. Compare existing CI,
networking, access controls, artifact promotion, monitoring and recovery against
targets. Estimate region-specific service, traffic, storage and operations costs
from current pricing. Require evidence of backup restoration and rollback before
claiming those capabilities work. AWS resources and release remain proposals
until separately authorized.

## Economical PaaS

A small web project with limited operations capacity may compare Railway, Render
or Vercel as appropriate to its runtime and workload, with Supabase only if its
data services fit. Compare service limits, sleep behavior, egress, data storage,
secrets, rollback and expected monthly usage; verify current plan terms and
pricing. Recommend the smallest viable combination rather than assuming a free
tier or that all named products are needed.

## Self-hosted Docker

A team already operating a Linux server may retain Docker Compose and existing
ingress. Inspect host maintenance, persistent volumes, access, TLS, resource
limits, logs, health checks and off-host backups. Document tested restore and
rollback procedures or mark them unverified. Compare server, backup and staff
costs with managed alternatives. No remote login or container deployment is
implied by this illustration.

## Mobile and automated handoff

For an Expo mobile app, consider existing EAS configuration, signing ownership,
distribution channels and store approval; never request signing secrets. A
workflow may pass the project evidence, chosen platform, scope, permissions and
expected outputs to `skill/devops-deployment`, then consume the report and
validation status. A host must actually support and authorize that handoff;
the example is not a workflow execution or permission to publish.
