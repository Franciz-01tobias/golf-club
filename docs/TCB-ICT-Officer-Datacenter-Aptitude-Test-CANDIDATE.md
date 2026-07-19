# Tanzania Commercial Bank
## ICT Officer (Datacentre & Server Administrator) — Aptitude Test
### Candidate Paper (No Answer Key)

**Position:** ICT Officer I — Datacentre & Server Administrator  
**Department:** Network & Infrastructure  
**Duration:** 90 minutes  
**Total marks:** 100  

**Instructions**
1. Answer all questions.
2. Section A: circle/tick one option per question.
3. Section B: short answers (bullet points acceptable).
4. Section C: answer all parts of each scenario.
5. Write clearly. Marks are awarded for correct technical reasoning, not length.
6. Mobile phones and external notes are not allowed unless the invigilator permits reference materials.

---

# SECTION A — Multiple Choice (30 × 1 = 30 marks)

**Q1.** Which storage type attaches disks directly to a single server, typically via SAS/SATA/SCSI?

- A) SAN  
- B) NAS  
- C) DAS  
- D) Object storage  

**Q2.** A business user needs a shared folder accessible as `\\fileserver\finance`. Which protocol is most commonly used on Windows?

- A) NFS  
- B) CIFS/SMB  
- C) iSCSI  
- D) Fibre Channel  

**Q3.** What is the primary difference between SAN and NAS?

- A) SAN is cheaper; NAS is always faster  
- B) SAN presents block storage; NAS presents file-level shares  
- C) SAN only works on Windows; NAS only on Linux  
- D) SAN cannot be used for backups  

**Q4.** In a Fibre Channel SAN, what is a LUN?

- A) A logical unit of storage presented to a host  
- B) A backup tape label  
- C) A Windows domain controller role  
- D) A Kubernetes namespace  

**Q5.** After installing Windows Server, which service is typically required before the host can join Active Directory and serve domain resources?

- A) DNS resolution to a domain controller  
- B) DHCP on the same server only  
- C) IIS must be installed first  
- D) Exchange mailbox role  

**Q6.** On Linux, which command commonly shows disk usage by directory?

- A) `ip addr`  
- B) `du -sh *`  
- C) `systemctl status`  
- D) `chmod -R`  

**Q7.** Which statement about UNIX system administration is correct?

- A) UNIX and Linux share many admin concepts (users, permissions, processes, filesystems)  
- B) UNIX cannot host databases  
- C) UNIX does not support networking  
- D) UNIX replaces the need for backups  

**Q8.** A Windows File Server migration is planned. What is the safest first technical step?

- A) Delete the old shares immediately  
- B) Inventory shares, permissions, and data size; then plan cutover  
- C) Disable antivirus permanently  
- D) Turn off all backups during migration  

**Q9.** VMware vSphere primarily provides:

- A) Email routing  
- B) Server hardware virtualization and cluster management  
- C) Only desktop antivirus  
- D) Tape library firmware  

**Q10.** What does VMware HA (High Availability) do when a host fails?

- A) Automatically restarts affected VMs on surviving hosts  
- B) Deletes orphaned VMs  
- C) Converts VMs to containers  
- D) Disables backups  

**Q11.** Kubernetes is best described as:

- A) A container orchestration platform  
- B) A SAN switch operating system  
- C) An Exchange anti-spam agent  
- D) A tape encryption standard  

**Q12.** SUSE Rancher is mainly used to:

- A) Replace Active Directory  
- B) Manage Kubernetes clusters at scale  
- C) Configure Fibre Channel zoning  
- D) Author Exchange mail flow rules  

**Q13.** A VM must be moved to another host with zero downtime. Which VMware feature is appropriate?

- A) Cold migration after shutdown only  
- B) vMotion  
- C) Snapshot deletion  
- D) Storage vMotion is the only option and always requires downtime  

**Q14.** Veeam Backup & Replication is primarily used for:

- A) Designing bank products  
- B) Backing up and recovering VMs and data, with replication options  
- C) Replacing firewalls  
- D) Managing HR leave  

**Q15.** What is the difference between backup and replication?

- A) They are identical  
- B) Backup creates point-in-time copies (often to secondary media); replication maintains near-current copies at another site/system for failover  
- C) Replication only works on tapes  
- D) Backup never allows restore  

**Q16.** RPO (Recovery Point Objective) means:

- A) Maximum acceptable data loss measured in time  
- B) Maximum time to restore service  
- C) Number of SAN switches  
- D) CPU threshold for alerts  

**Q17.** Bare-metal restore means:

- A) Restoring only user documents  
- B) Recovering an entire system (OS + apps + data) onto hardware or equivalent  
- C) Restoring a single email  
- D) Formatting all SAN LUNs  

**Q18.** A nightly backup job fails with “unable to snapshot VM.” What should you do first?

- A) Ignore it until month-end  
- B) Investigate snapshot/VSS issues, free space, and Veeam logs; fix root cause and re-run  
- C) Delete the VM  
- D) Disable all alerts permanently  

**Q19.** Microsoft Exchange Server’s primary function is:

- A) File-level SAN zoning  
- B) Enterprise messaging (mail, calendaring, related services)  
- C) Container orchestration  
- D) Tape robotics  

**Q20.** Mail is stuck in a queue on Exchange. A useful first check is:

- A) Queue Viewer / transport logs and disk space on the transport/mailbox volumes  
- B) Only the SAN zoning map  
- C) Kubernetes pod count  
- D) Printer spooler  

**Q21.** Why is Exchange often protected with application-aware backups?

- A) To ensure transactional consistency of mail databases  
- B) Because Exchange cannot use disks  
- C) Because SMTP forbids backups  
- D) To avoid using Active Directory  

**Q22.** Which set best matches “availability, performance, scalability and security” monitoring for servers/storage?

- A) Uptime/latency/IOPS/capacity + patch/vulnerability posture  
- B) Only wallpaper colour  
- C) Only number of mice connected  
- D) Only printer toner levels  

**Q23.** Replication lag between primary and DR storage suddenly increases. Risk?

- A) Higher RPO / more data loss if failover is needed  
- B) Faster logins always  
- C) Free Exchange CALs  
- D) Automatic license compliance  

**Q24.** An application is slow. Infrastructure checks that often help before blaming code are:

- A) CPU, memory, disk latency/IOPS, network, and datastore contention  
- B) Only font size on the desktop  
- C) Only the brand of keyboard  
- D) Changing the bank logo  

**Q25.** “Maintain information security throughout the servers’ infrastructure space” most clearly includes:

- A) Hardening, patching, access control, logging, and malware protection  
- B) Sharing Domain Admin with all staff  
- C) Disabling audit logs  
- D) Using one password for all systems  

**Q26.** Why keep SAN, tape infrastructure, and server plugins on latest supported firmware/patches?

- A) Stability, security fixes, and vendor supportability  
- B) Firmware updates always delete data by design  
- C) Patches are only cosmetic  
- D) Banks forbid patching  

**Q27.** A system management tool agent fails on several hosts. Best practice?

- A) Treat as monitoring blind spots; restore agents; validate alerting  
- B) Assume systems are healthy forever  
- C) Unplug the SAN  
- D) Reset the entire bank network without change control  

**Q28.** In ITIL terms, restoring a failed backup service overnight is primarily:

- A) Incident management (restore service) with possible Problem management (root cause)  
- B) Only financial accounting  
- C) Marketing campaign design  
- D) Branch teller training  

**Q29.** Why must technical documentation stay current?

- A) Enables consistent support, DR, audits, and knowledge transfer  
- B) Documentation replaces monitoring  
- C) Banks never audit infra  
- D) Runbooks are illegal  

**Q30.** Presenting a capacity report to management should be:

- A) Comprehensive yet clear (trends, risks, recommendations)  
- B) Only raw unlabelled hex dumps  
- C) Verbal only with no evidence  
- D) Delayed until after an outage  

---

# SECTION B — Short Answer (15 × 2 = 30 marks)

**Q31.** Define NAS, DAS, and SAN in one line each, and give one banking use case for each.

**Q32.** List four tasks you would perform when onboarding a new Windows Server into the bank datacentre.

**Q33.** Explain CIFS share operational management when Finance requests a new shared folder with restricted access.

**Q34.** What is the purpose of VCTA, and how does it relate to this job?

**Q35.** Describe a simple 3-2-1 backup rule and why it matters for a bank.

**Q36.** Differentiate failover and failback in a DR context.

**Q37.** Give three causes of SAN performance bottlenecks and one mitigation for each.

**Q38.** What logs/tools would you check for a failing Veeam job protecting Linux and Windows VMs?

**Q39.** Outline Exchange mailbox database maintenance responsibilities for an ICT Officer.

**Q40.** How do containers differ from VMs, and when might a bank use Kubernetes/Rancher?

**Q41.** List five items that belong in a datacentre server/storage runbook.

**Q42.** A patch for ESXi is released addressing a critical vulnerability. Describe a safe rollout approach.

**Q43.** What does “2nd level support” mean in this role?

**Q44.** Name Tanzania Commercial Bank’s core values and give one infrastructure example for “Customer Focus.”

**Q45.** Why are planning, organizing, and project management skills required for this officer role?

---

# SECTION C — Scenarios (40 marks)

### Scenario 1 — Failed backups & proactive alerting (8 marks)

For three nights, Veeam jobs for critical Windows and Linux VMs fail between 01:00–03:00. Repository disk shows 98% full. No SMS/email alerts were received by the on-call engineer. Business month-end is in two days.

**C1a.** Immediate actions (tonight)? (3)  
**C1b.** Root-cause / preventive actions? (3)  
**C1c.** What do you communicate to management? (2)

### Scenario 2 — SAN / CIFS operational request (8 marks)

Retail Banking requests a 2 TB CIFS share for loan files, accessible only by two AD groups, audited, and available by Friday. Existing NAS is at 85% capacity; snapshots are enabled; antivirus on-access scanning is required.

**C2a.** Technical design checklist before creation? (3)  
**C2b.** Steps to implement securely? (3)  
**C2c.** What operational follow-up is needed? (2)

### Scenario 3 — VMware cluster host failure (8 marks)

One ESXi host in a 4-host cluster fails. VMs on other hosts are fine. Some VMs that were on the failed host are not restarting. vCenter is up. Datastores are on SAN and still visible to surviving hosts.

**C3a.** What should HA have done, and what will you verify first? (3)  
**C3b.** Likely reasons VMs did not restart? (3)  
**C3c.** Post-incident hardening? (2)

### Scenario 4 — Exchange + storage performance (8 marks)

Users report slow Outlook. Exchange mailbox DB volumes on SAN show high read latency. CPU on Exchange servers is moderate. Recent change: another department’s analytics VM was moved onto the same datastore.

**C4a.** Hypothesis and evidence to collect? (3)  
**C4b.** Short-term mitigation? (3)  
**C4c.** Longer-term design improvement? (2)

### Scenario 5 — DR replication & documentation gap (8 marks)

During a DR drill, failover of a critical file server VM succeeds, but data is 6 hours stale (policy is RPO ≤ 15 minutes). Runbooks reference old IP addresses. Tape backup of the same system succeeded last night.

**C5a.** Why can backup succeed while replication miss RPO? (2)  
**C5b.** Technical corrective plan? (3)  
**C5c.** Process/documentation corrective plan? (3)

---

**End of candidate paper**

Candidate name: _______________________  
Date: _______________  
Score (marker use): _______ / 100
