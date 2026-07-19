# Tanzania Commercial Bank
## ICT Officer (Datacentre & Server Administrator) — Aptitude Test

**Position:** ICT Officer I — Datacentre & Server Administrator  
**Department:** Network & Infrastructure  
**Level:** COBSS 5 (Officer Level I)  
**Based on advert dated:** 11 May 2026  

---

### Test instructions

| Item | Detail |
|------|--------|
| Duration | 90 minutes |
| Total questions | 60 |
| Total marks | 100 |
| Pass mark (suggested) | 70% |
| Format | Multiple choice (1 mark), Short answer (2 marks), Scenario (3–5 marks) |

**Coverage map (aligned to the advert)**

1. Server OS — Windows, Linux, UNIX  
2. Storage — NAS, DAS, SAN, CIFS  
3. Microsoft Exchange  
4. Backup, replication & disaster recovery  
5. Virtualization — VMware, containers, Kubernetes, SUSE Rancher  
6. Monitoring, availability & performance  
7. Information security  
8. System management tools, patching & firmware  
9. Documentation & 2nd-line support  
10. ITIL, project skills & TCB behavioural competencies  

---

# SECTION A — Multiple Choice (30 questions × 1 mark = 30 marks)

*Choose the best answer.*

---

### A1. Storage fundamentals

**Q1.** Which storage type attaches disks directly to a single server, typically via SAS/SATA/SCSI?

- A) SAN  
- B) NAS  
- C) DAS  
- D) Object storage  

**Answer:** C  

**Explanation:** Direct Attached Storage (DAS) is local to one host. SAN is shared block storage over a fabric; NAS is shared file storage over the network.

---

**Q2.** A business user needs a shared folder accessible as `\\fileserver\finance`. Which protocol is most commonly used on Windows?

- A) NFS  
- B) CIFS/SMB  
- C) iSCSI  
- D) Fibre Channel  

**Answer:** B  

**Explanation:** CIFS/SMB provides Windows file shares. NFS is mainly for UNIX/Linux; iSCSI and Fibre Channel are block protocols, not file-share protocols.

---

**Q3.** What is the primary difference between SAN and NAS?

- A) SAN is cheaper; NAS is always faster  
- B) SAN presents block storage; NAS presents file-level shares  
- C) SAN only works on Windows; NAS only on Linux  
- D) SAN cannot be used for backups  

**Answer:** B  

**Explanation:** SAN (Storage Area Network) delivers LUNs at block level. NAS (Network Attached Storage) delivers files via SMB/NFS. The advert requires operational management of both plus CIFS shares.

---

**Q4.** In a Fibre Channel SAN, what is a LUN?

- A) A logical unit of storage presented to a host  
- B) A backup tape label  
- C) A Windows domain controller role  
- D) A Kubernetes namespace  

**Answer:** A  

**Explanation:** A Logical Unit Number (LUN) is a slice of SAN capacity that a server mounts as a disk. Datacentre admins size, map, and mask LUNs as part of daily storage support.

---

### A2. Server operating systems

**Q5.** After installing Windows Server, which service is typically required before the host can join Active Directory and serve domain resources?

- A) DNS resolution to a domain controller  
- B) DHCP on the same server only  
- C) IIS must be installed first  
- D) Exchange mailbox role  

**Answer:** A  

**Explanation:** Domain join depends on correct DNS pointing to AD DNS. Without it, authentication and Group Policy fail. This is core Windows Server administration knowledge desired in the advert.

---

**Q6.** On Linux, which command commonly shows disk usage by directory?

- A) `ip addr`  
- B) `du -sh *`  
- C) `systemctl status`  
- D) `chmod -R`  

**Answer:** B  

**Explanation:** `du` reports disk usage. Capacity troubleshooting on file servers and backup targets frequently starts with identifying which directories consume space.

---

**Q7.** Which statement about UNIX system administration (listed as an added advantage) is correct?

- A) UNIX and Linux share many admin concepts (users, permissions, processes, filesystems)  
- B) UNIX cannot host databases  
- C) UNIX does not support networking  
- D) UNIX replaces the need for backups  

**Answer:** A  

**Explanation:** The advert values basic UNIX admin. Skills transfer: shells, permissions, daemons, storage mounts, and logs—useful across bank core and middleware hosts.

---

**Q8.** A Windows File Server migration is planned. What is the safest first technical step?

- A) Delete the old shares immediately  
- B) Inventory shares, permissions, and data size; then plan cutover  
- C) Disable antivirus permanently  
- D) Turn off all backups during migration  

**Answer:** B  

**Explanation:** The advert emphasizes Windows/File-Server sharing and data migrations. Discovery of ACLs, share names, open files, and size drives downtime windows and rollback plans.

---

### A3. Virtualization & containers

**Q9.** VMware vSphere primarily provides:

- A) Email routing  
- B) Server hardware virtualization and cluster management  
- C) Only desktop antivirus  
- D) Tape library firmware  

**Answer:** B  

**Explanation:** vSphere (ESXi + vCenter) is the enterprise hypervisor stack named in the advert (VCTA desired). It hosts VMs, clusters, HA, and DRS.

---

**Q10.** What does VMware HA (High Availability) do when a host fails?

- A) Automatically restarts affected VMs on surviving hosts  
- B) Deletes orphaned VMs  
- C) Converts VMs to containers  
- D) Disables backups  

**Answer:** A  

**Explanation:** HA protects availability by restarting VMs elsewhere in the cluster—directly supporting the advert’s “highest levels of systems and infrastructure availability.”

---

**Q11.** Kubernetes is best described as:

- A) A container orchestration platform  
- B) A SAN switch operating system  
- C) An Exchange anti-spam agent  
- D) A tape encryption standard  

**Answer:** A  

**Explanation:** The advert lists containers and Kubernetes (spelled “kurbenets” in the advert). Kubernetes schedules, scales, and heals containerized workloads—often managed via platforms such as SUSE Rancher.

---

**Q12.** SUSE Rancher is mainly used to:

- A) Replace Active Directory  
- B) Manage Kubernetes clusters at scale  
- C) Configure Fibre Channel zoning  
- D) Author Exchange mail flow rules  

**Answer:** B  

**Explanation:** Rancher is a Kubernetes management platform. Experience with it is explicitly “highly desired” for this role.

---

**Q13.** A VM must be moved to another host with zero downtime. Which VMware feature is appropriate?

- A) Cold migration after shutdown only  
- B) vMotion  
- C) Snapshot deletion  
- D) Storage vMotion is the only option and always requires downtime  

**Answer:** B  

**Explanation:** vMotion live-migrates a running VM between hosts. Storage vMotion moves disks between datastores (also typically without downtime). Both are daily virtualization skills.

---

### A4. Backup, replication & recovery

**Q14.** Veeam Backup & Replication is primarily used for:

- A) Designing bank products  
- B) Backing up and recovering VMs and data, with replication options  
- C) Replacing firewalls  
- D) Managing HR leave  

**Answer:** B  

**Explanation:** Veeam BR is named in the advert. It protects VMs/physical servers, supports restores, and can replicate for DR.

---

**Q15.** What is the difference between backup and replication?

- A) They are identical  
- B) Backup creates point-in-time copies (often to secondary media); replication maintains near-current copies at another site/system for failover  
- C) Replication only works on tapes  
- D) Backup never allows restore  

**Answer:** B  

**Explanation:** The position objective covers backup, replication, and recovery. Backups serve retention/recovery points; replication supports faster failover/RTO.

---

**Q16.** RPO (Recovery Point Objective) means:

- A) Maximum acceptable data loss measured in time  
- B) Maximum time to restore service  
- C) Number of SAN switches  
- D) CPU threshold for alerts  

**Answer:** A  

**Explanation:** RPO = how much data you can afford to lose. RTO = how quickly you must recover. Backup/replication design for the bank must meet both.

---

**Q17.** Bare-metal restore means:

- A) Restoring only user documents  
- B) Recovering an entire system (OS + apps + data) onto hardware or equivalent  
- C) Restoring a single email  
- D) Formatting all SAN LUNs  

**Answer:** B  

**Explanation:** The advert requires backup infrastructure for bare-metal and virtual machines—full system recovery capability, not only file restore.

---

**Q18.** A nightly backup job fails with “unable to snapshot VM.” What should you do first?

- A) Ignore it until month-end  
- B) Investigate snapshot/VSS issues, free space, and Veeam logs; fix root cause and re-run  
- C) Delete the VM  
- D) Disable all alerts permanently  

**Answer:** B  

**Explanation:** The role must “monitor and correct critical backup issues” and configure alerts for proactive response. Failed backups are P1/P2 risk in a bank.

---

### A5. Microsoft Exchange

**Q19.** Microsoft Exchange Server’s primary function is:

- A) File-level SAN zoning  
- B) Enterprise messaging (mail, calendaring, related services)  
- C) Container orchestration  
- D) Tape robotics  

**Answer:** B  

**Explanation:** The advert includes installing, configuring, testing, maintaining, and daily support of Microsoft Exchange Servers.

---

**Q20.** Mail is stuck in a queue on Exchange. A useful first check is:

- A) Queue Viewer / transport logs and disk space on the transport/mailbox volumes  
- B) Only the SAN zoning map  
- C) Kubernetes pod count  
- D) Printer spooler  

**Answer:** A  

**Explanation:** Exchange transport depends on healthy queues, connectors, DNS/MX, and free disk. Datacentre admins supporting Exchange triage these daily.

---

**Q21.** Why is Exchange often protected with application-aware backups?

- A) To ensure transactional consistency of mail databases  
- B) Because Exchange cannot use disks  
- C) Because SMTP forbids backups  
- D) To avoid using Active Directory  

**Answer:** A  

**Explanation:** Mailbox databases need consistent backup (VSS/application-aware). Restores must preserve integrity—critical for bank communications.

---

### A6. Availability, monitoring & performance

**Q22.** Which set best matches “availability, performance, scalability and security” monitoring for servers/storage?

- A) Uptime/latency/IOPS/capacity + patch/vulnerability posture  
- B) Only wallpaper colour  
- C) Only number of mice connected  
- D) Only printer toner levels  

**Answer:** A  

**Explanation:** Directly from key responsibilities: manage and monitor availability, performance, scalability, and security of storage and server infrastructure.

---

**Q23.** Replication lag between primary and DR storage suddenly increases. Risk?

- A) Higher RPO / more data loss if failover is needed  
- B) Faster logins always  
- C) Free Exchange CALs  
- D) Automatic license compliance  

**Answer:** A  

**Explanation:** The advert requires verification of replication, failover copies, and redundant data sets. Lag threatens DR readiness.

---

**Q24.** An application is slow. Infrastructure checks that often help before blaming code are:

- A) CPU, memory, disk latency/IOPS, network, and datastore contention  
- B) Only font size on the desktop  
- C) Only the brand of keyboard  
- D) Changing the bank logo  

**Answer:** A  

**Explanation:** The role includes monitoring application performance for bottlenecks and working with developers on fixes—classic 2nd-line infra collaboration.

---

### A7. Security, patching & tooling

**Q25.** “Maintain information security throughout the servers’ infrastructure space” most clearly includes:

- A) Hardening, patching, access control, logging, and malware protection  
- B) Sharing Domain Admin with all staff  
- C) Disabling audit logs  
- D) Using one password for all systems  

**Answer:** A  

**Explanation:** Security is an explicit responsibility. In banking, this also aligns with confidentiality and controlled privileged access.

---

**Q26.** Why keep SAN, tape infrastructure, and server plugins on latest supported firmware/patches?

- A) Stability, security fixes, and vendor supportability  
- B) Firmware updates always delete data by design  
- C) Patches are only cosmetic  
- D) Banks forbid patching  

**Answer:** A  

**Explanation:** The advert requires install/configure/test/maintain with latest hardware/software patch and firmware versions—controlled change management applies.

---

**Q27.** A system management tool agent fails on several hosts. Best practice?

- A) Treat as monitoring blind spots; restore agents; validate alerting  
- B) Assume systems are healthy forever  
- C) Unplug the SAN  
- D) Reset the entire bank network without change control  

**Answer:** A  

**Explanation:** Without agents/plugins, you lose proactive alerts the advert expects for backup and infrastructure health.

---

### A8. ITIL, support & professional practice

**Q28.** In ITIL terms, restoring a failed backup service overnight is primarily:

- A) Incident management (restore service) with possible Problem management (root cause)  
- B) Only financial accounting  
- C) Marketing campaign design  
- D) Branch teller training  

**Answer:** A  

**Explanation:** ITIL certification is highly desired. Incidents restore service quickly; problems address recurring root causes—e.g., repeated backup snapshot failures.

---

**Q29.** Why must technical documentation stay current?

- A) Enables consistent support, DR, audits, and knowledge transfer  
- B) Documentation replaces monitoring  
- C) Banks never audit infra  
- D) Runbooks are illegal  

**Answer:** A  

**Explanation:** The advert: “Ensure technical documentation exists and current for supported environments.” Critical for 2nd-level support and DR.

---

**Q30.** Presenting a capacity report to management should be:

- A) Comprehensive yet clear (trends, risks, recommendations)  
- B) Only raw unlabelled hex dumps  
- C) Verbal only with no evidence  
- D) Delayed until after an outage  

**Answer:** A  

**Explanation:** The advert requires ability to present technical data comprehensively yet clearly—bridging engineering and business stakeholders.

---

# SECTION B — Short Answer (15 questions × 2 marks = 30 marks)

*Write 3–6 sentences or bullet points.*

---

**Q31.** Define NAS, DAS, and SAN in one line each, and give one banking use case for each.

**Model answer:**  
- **DAS:** Disks local to one server — e.g., boot/OS disk on a branch utility server.  
- **NAS:** File storage over network (SMB/NFS) — e.g., departmental shared drives.  
- **SAN:** Shared block storage over FC/iSCSI — e.g., VM datastores or Exchange DB volumes.  

**Explanation:** Daily business support for NAS/DAS/SAN and CIFS is a core responsibility; clear definitions show role readiness.

---

**Q32.** List four tasks you would perform when onboarding a new Windows Server into the bank datacentre.

**Model answer:**  
1. Install OS per standard build; apply patches/firmware.  
2. Join domain, configure monitoring/backup agents.  
3. Harden security (local policy, AV, firewall, admin access).  
4. Document config, hand over to operations, verify backups.  

**Explanation:** Matches install/configure/test/troubleshoot/maintain Server OS and security/documentation duties.

---

**Q33.** Explain CIFS share operational management when Finance requests a new shared folder with restricted access.

**Model answer:**  
Create the share on the NAS/file server; set NTFS + share permissions using AD groups; apply naming standards; enable auditing if required; notify requestors; document the share; ensure the path is covered by backup.  

**Explanation:** The advert specifically calls out operational management of CIFS shares and interaction with business representatives.

---

**Q34.** What is the purpose of VCTA, and how does it relate to this job?

**Model answer:**  
VMware Certified Technical Associate validates foundational vSphere skills (VMs, hosts, storage networking concepts). The advert lists VCTA as highly desired because virtualization is central to datacentre server administration.  

**Explanation:** Certifications signal baseline competence for VMware environments used at scale.

---

**Q35.** Describe a simple 3-2-1 backup rule and why it matters for a bank.

**Model answer:**  
Keep at least **3** copies of data, on **2** different media/types, with **1** offsite/offline/immutable copy. Banks need resilience against hardware failure, ransomware, and site disaster while meeting regulatory recovery expectations.  

**Explanation:** Aligns with backup infrastructure support, OEM/third-party tools, and recovery process design.

---

**Q36.** Differentiate failover and failback in a DR context.

**Model answer:**  
**Failover:** Shift production services to DR copies when primary fails/tests.  
**Failback:** Controlled return of services to the primary site after recovery, with data synchronization and cutover planning.  

**Explanation:** The role must verify replication and failover copies—understanding both directions is essential.

---

**Q37.** Give three causes of SAN performance bottlenecks and one mitigation for each.

**Model answer:**  
1. Oversubscribed disks/RAID — migrate hot LUNs / add spindles/flash.  
2. Multipath misconfig — fix MPIO/path policies.  
3. High latency fabric/queue depth — review zoning, HBA settings, and noisy neighbours.  

**Explanation:** Monitoring performance/scalability and fixing bottlenecks (including with developers/apps) is in the job description.

---

**Q38.** What logs/tools would you check for a failing Veeam job protecting Linux and Windows VMs?

**Model answer:**  
Veeam job/session logs; vSphere events/snapshot status; guest VSS/fsfreeze issues; repository free space; network path to repo; proxy health; permission/credential errors.  

**Explanation:** Covers OEM/third-party backup tools across Windows/Linux/UNIX environments as stated in the advert.

---

**Q39.** Outline Exchange mailbox database maintenance responsibilities for an ICT Officer.

**Model answer:**  
Monitor DB mount status and disk space; ensure backups succeed; apply cumulative updates in change windows; manage DAG/replication health if used; coordinate with messaging/security teams on certificates and mail flow.  

**Explanation:** Daily management of Exchange is an explicit responsibility.

---

**Q40.** How do containers differ from VMs, and when might a bank use Kubernetes/Rancher?

**Model answer:**  
VMs virtualize hardware (full OS per workload); containers share a host OS kernel and package apps lightly. Banks may use Kubernetes/Rancher for scalable internal apps/microservices with controlled deployments—while classic core systems often remain on VMs.  

**Explanation:** Advert desires VMware plus containers/Kubernetes/Rancher experience.

---

**Q41.** List five items that belong in a datacentre server/storage runbook.

**Model answer:**  
Architecture diagram; IP/DNS inventory; backup/restore procedures; failover steps; escalation matrix/vendor contacts; patch baselines; known error list.  

**Explanation:** Current technical documentation is mandatory for supported environments.

---

**Q42.** A patch for ESXi is released addressing a critical vulnerability. Describe a safe rollout approach.

**Model answer:**  
Review release notes/impact → test in non-prod → change request/CAB approval → place hosts in maintenance (vMotion VMs) → remediate → exit maintenance → verify cluster health/backups → document.  

**Explanation:** Combines security, patching, virtualization HA skills, and planning/organizing competencies.

---

**Q43.** What does “2nd level support” mean in this role?

**Model answer:**  
Handling escalations from service desk/1st line for server, storage, backup, and related infra issues; performing deeper diagnosis; implementing fixes or escalating to vendors/3rd line; updating tickets and knowledge articles.  

**Explanation:** Advert: participate in design of support systems and provide 2nd level support.

---

**Q44.** Name Tanzania Commercial Bank’s core values listed in the advert and give one infra example for “Customer Focus.”

**Model answer:**  
Values: **Customer Focus, Trustworthy, Creativity, Teamwork, Excellence**.  
Customer Focus example: prioritizing restore of a critical customer-facing service within SLA and communicating status clearly to stakeholders.  

**Explanation:** Personal attributes require demonstrating TCB core values—not only technical skill.

---

**Q45.** Why are planning, organizing, and project management skills required for this officer role?

**Model answer:**  
Storage upgrades, migrations, DR tests, and Exchange/server projects need sequenced tasks, change windows, resource coordination, risk management, and clear communication with business units—beyond reactive break/fix.  

**Explanation:** Advert lists strong planning/organizing and project management skills alongside commanding knowledge of virtualization, OS, backup, and SAN.

---

# SECTION C — Scenario Questions (5 scenarios = 40 marks)

---

### Scenario 1 — Failed backups & proactive alerting (8 marks)

**Situation:**  
For three nights, Veeam jobs for critical Windows and Linux VMs fail between 01:00–03:00. Repository disk shows 98% full. No SMS/email alerts were received by the on-call engineer. Business month-end is in two days.

**Questions:**  
C1a. Immediate actions (tonight)? (3)  
C1b. Root-cause / preventive actions? (3)  
C1c. What do you communicate to management? (2)

**Model answers:**

**C1a:**  
Declare incident; free/expand repository or fail over to alternate repo; re-run priority jobs for tier-1 systems; validate successful restore test of a sample VM; escalate if capacity cannot be recovered quickly.

**C1b:**  
Capacity management/thresholds; fix alert channels (SMTP/SNMP/Pager); retention policy review; capacity forecasting; document known error; consider immutability/offsite targets so repos do not silently fill.

**C1c:**  
State impact (unprotected systems, RPO risk), actions taken, current protection status, residual risk until month-end, and request for urgent capacity/change approval if needed—clear and comprehensive.

**Explanation:** Maps to backup support, correcting critical backup issues, recovery processes for failures/bottlenecks, and configuring alerts for proactive response.

---

### Scenario 2 — SAN / CIFS operational request (8 marks)

**Situation:**  
Retail Banking requests a 2 TB CIFS share for loan files, accessible only by two AD groups, audited, and available by Friday. Existing NAS is at 85% capacity; snapshots are enabled; antivirus on-access scanning is required.

**Questions:**  
C2a. Technical design checklist before creation? (3)  
C2b. Steps to implement securely? (3)  
C2c. What operational follow-up is needed? (2)

**Model answers:**

**C2a:**  
Confirm capacity headroom; performance tier; backup/snapshot inclusion; naming/quota standards; authentication via AD; compliance/audit requirements; change window.

**C2b:**  
Expand/provision capacity if approved → create export/share → NTFS + share permissions via groups (least privilege) → enable auditing/AV exclusions only if approved by security → mount test with pilot users → document.

**C2c:**  
Monitor growth/performance; ensure backup jobs cover the share; ticket closure with access matrix; schedule review after 30 days.

**Explanation:** Directly tests NAS/SAN operational management, CIFS shares, business interaction, security, and backup coverage.

---

### Scenario 3 — VMware cluster host failure (8 marks)

**Situation:**  
One ESXi host in a 4-host cluster fails. VMs on other hosts are fine. Some VMs that were on the failed host are not restarting. vCenter is up. Datastores are on SAN and still visible to surviving hosts.

**Questions:**  
C3a. What should HA have done, and what will you verify first? (3)  
C3b. Likely reasons VMs did not restart? (3)  
C3c. Post-incident hardening? (2)

**Model answers:**

**C3a:**  
HA should restart VMs on healthy hosts. Verify cluster HA enabled, host isolation response, datastore heartbeats, VM monitoring overrides, and whether VMs were disabled for HA / had insufficient failover capacity reserved.

**C3b:**  
Admission control blocking restarts; ISO/CD locks; VM-host affinity rules; corrupted VMX; datastore path issues for those VMs; VMs powered off previously and not protected; resource constraints.

**C3c:**  
Review HA/admission control; test HA in maintenance window; ensure monitoring alerts for host down; update runbooks; confirm backup/replica currency for failed host’s VMs.

**Explanation:** Tests commanding knowledge of virtualization and availability/failover verification from the advert.

---

### Scenario 4 — Exchange + storage performance (8 marks)

**Situation:**  
Users report slow Outlook. Exchange mailbox DB volumes on SAN show high read latency. CPU on Exchange servers is moderate. Recent change: another department’s analytics VM was moved onto the same datastore.

**Questions:**  
C4a. Hypothesis and evidence to collect? (3)  
C4b. Short-term mitigation? (3)  
C4c. Longer-term design improvement? (2)

**Model answers:**

**C4a:**  
Noisy neighbour / datastore contention. Collect SAN IOPS/latency per LUN, ESXi disk charts, Exchange Performance Monitor (RPC latency, DB read latency), and identify top consumers on that datastore.

**C4b:**  
Storage vMotion analytics VM to another datastore/tier; ensure Exchange DBs on appropriate performance tier; restart/rebalance as needed; communicate workaround to service desk.

**C4c:**  
Separate tiers for messaging vs heavy analytics; IOPS limits/shares; capacity-performance standards; monitoring thresholds; change rules for colocating workloads.

**Explanation:** Combines Exchange support, SAN performance, bottleneck analysis, and working with other teams—exactly the cross-functional infra role described.

---

### Scenario 5 — DR replication & documentation gap (8 marks)

**Situation:**  
During a DR drill, failover of a critical file server VM succeeds, but data is 6 hours stale (policy is RPO ≤ 15 minutes). Runbooks reference old IP addresses. Tape backup of the same system succeeded last night.

**Questions:**  
C5a. Why can backup succeed while replication miss RPO? (2)  
C5b. Technical corrective plan? (3)  
C5c. Process/documentation corrective plan? (3)

**Model answers:**

**C5a:**  
Backup and replication are different protection paths. Backup may meet nightly RPO while replication lag, paused jobs, broken pairing, or mis-selected VMs cause DR copy staleness.

**C5b:**  
Investigate replication job health/lag; fix network/storage bandwidth; reseed if required; validate successful failover test to RPO/RTO; align Veeam/array replication schedules with policy.

**C5c:**  
Update runbooks (IPs, DNS, dependencies); schedule periodic DR tests; assign document owners; include replication verification in daily health checks; report drill results with actions.

**Explanation:** Hits position objective (backup, replication, recovery adapting to business needs), verification of replication/failover copies, and current documentation.

---

# SECTION D — Quick True/False (10 × 1 mark = 10 marks)  
*(Optional booster / screening set; can replace 10 MCQs if a shorter paper is needed.)*

| # | Statement | Answer | Explanation |
|---|-----------|--------|-------------|
| T1 | NAS typically provides file-level access protocols such as SMB/NFS. | **True** | Defining trait of NAS vs SAN. |
| T2 | SAN LUNs are usually mounted by hosts as block disks. | **True** | Block storage presentation. |
| T3 | Veeam can only back up physical machines, not VMs. | **False** | Veeam is widely used for VM backup/replication. |
| T4 | Kubernetes orchestrates containers; Rancher can manage K8s clusters. | **True** | Matches advert tech stack. |
| T5 | RTO measures maximum acceptable data loss. | **False** | That is RPO; RTO is time to restore. |
| T6 | Exchange application-aware backups help database consistency. | **True** | VSS/app-aware backup importance. |
| T7 | Firmware upgrades on SAN gear should skip change control in banks. | **False** | Change control is essential. |
| T8 | ITIL distinguishes incidents (restore service) from problems (root cause). | **True** | Core ITIL concept. |
| T9 | Documentation is optional if the engineer “knows the system.” | **False** | Advert requires current docs. |
| T10 | TCB values include Customer Focus and Teamwork. | **True** | Listed core values. |

---

# MARKING SCHEME SUMMARY

| Section | Marks |
|---------|------:|
| A — Multiple choice | 30 |
| B — Short answer | 30 |
| C — Scenarios | 40 |
| **Total** | **100** |
| Optional Section D | +10 (if used as screener) |

### Suggested grade bands

| Score | Result |
|------:|--------|
| 85–100 | Excellent — strong hire signal for Officer Level I |
| 70–84 | Pass — competent; probe weak areas in interview |
| 55–69 | Borderline — practical lab recommended |
| < 55 | Fail — insufficient coverage of advert competencies |

---

# INTERVIEW FOLLOW-UP LAB IDEAS (practical competency)

Use after shortlisting (advert allows competency assessment):

1. **Windows:** Create AD group-based CIFS share; demonstrate permission model.  
2. **VMware:** Create VM, snapshot, vMotion (or describe step-by-step if lab limited).  
3. **Backup:** Configure a Veeam job; perform file-level and VM restore.  
4. **Linux:** Troubleshoot full disk; extend LVM; verify services with `systemctl`.  
5. **DR:** Interpret a replication lag graph and propose RPO recovery actions.  
6. **Exchange:** Read a queue/error screenshot and state next five checks.  
7. **Documentation:** Candidate updates a one-page runbook from a mock incident.

---

# TOPIC COVERAGE CHECKLIST (vs advert)

| Advert requirement | Covered in |
|--------------------|------------|
| Install/configure/troubleshoot Server OS | A5–A8, Q32, Lab 1/4 |
| Windows & file-server sharing, migrations, DR | A8, Q31–Q33, Scenarios 2 & 5 |
| NAS / DAS / SAN + CIFS operations | A1–A4, Q31, Q33, Scenario 2 |
| Microsoft Exchange | A19–A21, Q39, Scenario 4 |
| Storage projects / upgrades | Q37, Q42, Scenario 2 |
| Availability, performance, scalability, security | A22–A27, Scenarios 3–4 |
| Backup infrastructure (bare-metal & VM) | A14–A18, Q35–Q38, Scenario 1 |
| OEM & third-party tools on UNIX/Linux/Windows | A7, Q7, Q38 |
| Information security on servers | A25–A26, Q32, Q42 |
| Monitor/correct backup issues & alerts | A18, Scenario 1 |
| System tools, SAN, tape, plugins, patches/firmware | A26–A27, Q42 |
| Replication, failover, redundant data sets | A16, A23, Q36, Scenario 5 |
| App performance bottlenecks with developers | A24, Scenario 4 |
| 2nd-level support & design participation | Q43, Scenarios 1–5 |
| Current technical documentation | A29, Q41, Scenario 5 |
| Degree + 4 years relevance (screening, not scored) | HR pre-check |
| VCTA, ITIL, Linux Admin, Microsoft Admin | A28, Q34, Section D |
| VMware, Rancher, containers, Kubernetes | A9–A13, Q40, Scenario 3 |
| Veeam BR & storage products | A14–A18, Scenario 1 |
| UNIX admin advantage | A7, Q7 |
| Present technical data clearly | A30, Scenario 1 C1c |
| Planning, organizing, project management | Q42, Q45 |
| TCB values & behavioural competencies | Q44, marking guidance below |

---

# BEHAVIOURAL PROBES (oral; not in written 100 marks)

Ask for STAR examples (Situation–Task–Action–Result):

1. Working accurately under pressure during a P1 outage.  
2. Keeping confidentiality with privileged bank data.  
3. Prioritizing conflicting requests (backup failure vs new share request).  
4. Teamwork with network, security, and application teams.  
5. Stakeholder relationship when saying “no” to an unsafe change.

---

*Prepared as a recruitment assessment aid aligned to the Tanzania Commercial Bank ICT Officer (Datacentre & Server Administrator) advert (May 2026). Adapt difficulty and remove answer keys before candidate use.*
