# Bug report template

```markdown
**Title:** [Area] Action/condition → wrong result (expected result)

**Environment**
- Build / commit: 
- URL / app version: https://staging.example.com
- Browser + version / OS / device: 
- Account role / test user: (name of test account, never a password)
- Feature flags / locale / time zone: 

**Preconditions**
- 

**Steps to reproduce**
1. 
2. 
3. 

**Expected result** (source: REQ-__ / design / spec link)

**Actual result**

**Reproduction rate:** x / y attempts
**Regression?** yes (last good build: ___) / no / unknown

**Evidence**
- Screenshot / recording:
- Console errors:
- Network: request, status, response excerpt (secrets redacted)
- Logs (timestamp, request ID):
- Trace (automation):

**Severity:** S1 / S2 / S3 / S4 (why)
**Suggested priority:** P1 / P2 / P3 / P4 (PO decides)
**Notes / workaround:**
```

## Filled example
**Title:** [Profile] Saving a display name containing an emoji in Safari → Save button does nothing (should save and show "Profile updated")
- Environment: build 2.8.0-rc.2 (`a1b2c3d`), https://staging.example.com, Safari 19 on macOS, role: standard user, flags: new-profile=on
- Preconditions: logged in as test user `qa-standard-01`
- Steps: 1. Open `/settings/profile` 2. Set Display name to `Sam 🚀` 3. Select "Save"
- Expected: name saved, status message "Profile updated" (REQ-41)
- Actual: no message, no network request sent; console: `TypeError: … normalize …`
- Rate: 5/5 in Safari; 0/5 in Chrome and Firefox
- Regression: yes, last good build 2.7.4
- Evidence: `profile-emoji-safari.mp4`, console screenshot
- Severity: S2 (feature unusable for a browser segment, workaround: remove emoji)
- Suggested priority: P2

## Evidence checklist
- [ ] Problem visible in the screenshot, marked
- [ ] Recording for multi-step or timing issues (≤ 60 s)
- [ ] Console and network captured for web
- [ ] Logs with timestamp/request ID for back-end
- [ ] Redacted: tokens, passwords, personal data
