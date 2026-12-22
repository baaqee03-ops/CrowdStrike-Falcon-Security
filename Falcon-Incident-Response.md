
# CrowdStrike Falcon Incident Response

## Detection Sources

- Falcon Insight XDR
- Falcon Prevent
- SIEM alerts
- Threat intelligence
- User-reported incidents

## Investigation

1. Review the detection severity.
2. Identify the affected endpoint and user.
3. Examine process execution details.
4. Review parent and child process relationships.
5. Analyze file hashes and network activity.
6. Review relevant MITRE ATT&CK techniques.
7. Hunt for related activity across other endpoints.
8. Preserve relevant forensic evidence.

## Containment

- Assess incident scope and business impact.
- Obtain required containment authorization.
- Isolate affected endpoints when appropriate.
- Restrict confirmed compromised accounts.
- Block confirmed malicious indicators.
- Coordinate with incident response leadership.

## Eradication

- Remove confirmed malicious artifacts.
- Remediate exploited vulnerabilities.
- Remove unauthorized persistence mechanisms.
- Reimage affected systems when necessary.

## Recovery

- Validate endpoint security controls.
- Verify sensor connectivity.
- Confirm remediation effectiveness.
- Restore approved network access.
- Monitor for additional suspicious activity.

## Closure

- Document incident findings.
- Complete root cause analysis.
- Record indicators of compromise.
- Update detection and prevention controls.
- Conduct a lessons-learned review.
