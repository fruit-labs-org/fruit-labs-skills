# AWS basics and account hygiene

## New AWS account baseline (AWS docs: root user best practices, admin best practices)
1. **Root user:**
   - Turn on MFA right away. Prefer phishing-resistant MFA (passkey or security key). Up to 8 MFA devices can be registered.
   - Enrolling more than one root MFA device disables the lost-MFA recovery flow, so plan for that.
   - Don't create root access keys. Use root only for the tasks that require it.
2. **Humans:** use **IAM Identity Center** for workforce access, with MFA, instead of long-lived IAM users.
3. **Workloads and CI:** use **IAM roles** with temporary credentials. For GitHub Actions, use OIDC federation, not access keys in secrets.
4. **Least privilege:** start from AWS managed job-function policies, then tighten with IAM Access Analyzer findings.
5. **Cost guardrails:**
   - Create an AWS Budgets budget with email alerts at 50/80/100% of the expected spend, and turn on Cost Anomaly Detection.
   - Tag resources with `project` and `env`.
6. **Audit:** keep CloudTrail on (an organisation trail if you use AWS Organizations) and route the logs to a protected bucket.
7. **Region:** pick one home region and disable or ignore the others. Clean-up gets hard when resources are scattered.

## Static site on AWS
- A **private** S3 bucket (Block Public Access on), served by **CloudFront with Origin Access Control (OAC)**. Don't use public-bucket website hosting for production.
- The **ACM certificate for CloudFront must be in us-east-1.**
- Deploy: `aws s3 sync ./dist s3://<bucket> --delete` (dry-run with `--dryrun` first), then `aws cloudfront create-invalidation --distribution-id <id> --paths "/*"`. Or use hashed filenames and invalidate only `index.html`.
- Set the security headers with a CloudFront response headers policy.

## Apps on AWS (simple to complex)
- **Lightsail:** a VPS with simple pricing. Good for one small app.
- **EC2 + Compose:** a VPS-like setup with full AWS IAM and VPC control. Apply the same hardening as `vps-baseline.md`, and use Systems Manager Session Manager instead of an open SSH port where possible.
- **ECS Fargate / App Runner:** managed containers. More setup, less patching.
- **Cost traps:** NAT gateways, cross-AZ and internet egress, idle load balancers, unattached EBS volumes and Elastic IPs, forgotten snapshots. Review them monthly.

## Cloudflare account hygiene
- Owner accounts use 2FA. Invite team members with roles instead of sharing logins.
- API tokens are scoped to one account or zone and the minimum permissions, with a TTL or IP filter where possible. Use a separate token for CI.
- Several accounts on one machine: always `wrangler whoami`, and set `account_id` in `wrangler.jsonc`.

## Secrets
- Names only in docs and repos (`DATABASE_URL`, `CLOUDFLARE_API_TOKEN`). Values live in the platform's secret store, the CI secrets, or a password manager.
- If a secret leaks into git history: revoke and rotate it first. History rewriting is secondary, because forks and caches keep the old value.
