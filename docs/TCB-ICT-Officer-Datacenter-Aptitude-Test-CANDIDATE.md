# Tanzania Commercial Bank
## ICT Officer (Datacentre & Server Administrator) — Aptitude Test
### Candidate Paper — VM / VMware Focus (No Answer Key)

**Position:** ICT Officer I — Datacentre & Server Administrator  
**Duration:** 120 minutes  
**Questions:** 100  
**Marks:** 100 (1 mark each)  

**Instructions**
1. Answer all questions.
2. Choose **one** best answer for each question.
3. Write clearly on the answer sheet (Q-number + letter).
4. No phones or external notes unless permitted by the invigilator.

Candidate name: _______________________  
Date: _______________  
Score (marker): _______ / 100

---

## Part 1 — VMware architecture & ESXi / vCenter (Q1–Q15)

**Q1.** VMware vSphere primarily provides:  
A) Email routing only  
B) Server hardware virtualization and cluster management  
C) Only desktop wallpaper management  
D) Core banking interest calculation  

**Q2.** ESXi is best described as:  
A) The VMware hypervisor that runs virtual machines on physical hosts  
B) A Windows domain controller role  
C) A Fibre Channel switch OS  
D) A backup tape format  

**Q3.** vCenter Server is used mainly to:  
A) Centrally manage ESXi hosts, VMs, clusters, and related features  
B) Replace Active Directory entirely  
C) Route SMTP mail  
D) Print cheques  

**Q4.** A cluster in vSphere is:  
A) A group of ESXi hosts managed together for HA/DRS and resource pooling  
B) A single USB disk  
C) Only one powered-off VM  
D) A Kubernetes Pod  

**Q5.** Which statement about management plane vs data plane is correct?  
A) If vCenter is down, running VMs on ESXi usually keep running  
B) If vCenter is down, all VMs always power off immediately  
C) ESXi cannot run without Outlook  
D) vCenter stores all VM disk blocks inside AD  

**Q6.** VMware Tools on a guest VM provide:  
A) Better drivers, time sync, graceful shutdown, and improved management  
B) Automatic SAN zoning  
C) Free Exchange licenses  
D) Replacement for backups  

**Q7.** A VM’s virtual hardware version mainly affects:  
A) Which ESXi features/compatibility the VM can use  
B) The bank’s interest rate  
C) The physical rack colour  
D) DNS TTL only  

**Q8.** Lockdown Mode on ESXi is used to:  
A) Restrict direct host access and force management via vCenter (security hardening)  
B) Disable all VMs permanently  
C) Turn off SANs  
D) Delete datastores  

**Q9.** DCUI on an ESXi host is:  
A) The Direct Console User Interface on the host console  
B) A Veeam repository type  
C) An Exchange DAG member  
D) A Rancher node pool  

**Q10.** Which inventory object represents a VM’s files location?  
A) Datastore  
B) Distributed Port Group only  
C) AD Site  
D) MX record  

**Q11.** Content Libraries are useful to:  
A) Store and distribute templates/ISOs/OVAs consistently  
B) Replace firewalls  
C) Configure FC zoning  
D) Issue bank cards  

**Q12.** An OVF/OVA package is used to:  
A) Export/import a VM or vApp as a portable template package  
B) Format a LUN  
C) Reset BIOS only  
D) Create a CIFS share ACL  

**Q13.** VCTA certification primarily validates:  
A) Foundational VMware technical associate-level skills  
B) Branch teller operations  
C) Credit scoring models  
D) Physical security guard duties  

**Q14.** Host profiles help:  
A) Standardize and check ESXi configuration compliance  
B) Backup Exchange mailboxes directly  
C) Deduplicate tapes  
D) Create AD users  

**Q15.** Image Builder / Auto Deploy concepts relate to:  
A) Scalable/stateless or standardized ESXi deployment methods  
B) Creating loan products  
C) Printing statements  
D) Mobile money USSD codes  

---

## Part 2 — VM lifecycle, compute, HA, DRS, vMotion (Q16–Q30)

**Q16.** Creating a VM from a template is preferred because it:  
A) Deploys a consistent golden build quickly  
B) Always deletes old VMs  
C) Bypasses security forever  
D) Removes the need for IP addresses  

**Q17.** vMotion is used to:  
A) Live-migrate a running VM between hosts with no downtime  
B) Cold-copy only after shutdown always  
C) Delete snapshots  
D) Format datastores  

**Q18.** Storage vMotion moves:  
A) VM disks between datastores, typically without downtime  
B) Users between AD OUs only  
C) Physical SAN switches between racks automatically  
D) DNS zones only  

**Q19.** VMware HA primarily:  
A) Restarts VMs on other hosts if a host fails  
B) Prevents all CPU usage  
C) Replaces backups  
D) Encrypts Outlook  

**Q20.** Admission Control in an HA cluster:  
A) Reserves capacity so failover restarts are feasible  
B) Disables vMotion  
C) Deletes idle VMs  
D) Turns off logging  

**Q21.** DRS is used to:  
A) Balance VM CPU/memory load across hosts  
B) Backup to tape only  
C) Create mailboxes  
D) Zone FC switches  

**Q22.** An anti-affinity rule might be used to:  
A) Keep primary and secondary app VMs on different hosts  
B) Force both domain controllers onto one host always  
C) Disable HA  
D) Remove networking  

**Q23.** A VM snapshot is:  
A) A point-in-time capture of VM state/disks for short-term rollback  
B) A full DR strategy by itself  
C) An offsite immutable backup automatically  
D) A SAN zone  

**Q24.** Leaving many snapshots for weeks commonly causes:  
A) Datastore space growth and performance degradation  
B) Faster vMotion always  
C) Free licenses  
D) Automatic patching  

**Q25.** Resource shares/limits/reservations control:  
A) How VMs compete for CPU and memory  
B) Only printer priority  
C) Tape barcodes  
D) MX preference only  

**Q26.** Ballooning / memory reclamation may occur when:  
A) Host memory is under contention  
B) Datastore is on NFS only  
C) VM has no NIC  
D) vCenter is upgraded  

**Q27.** Cold migration differs from vMotion because cold migration:  
A) Requires the VM to be powered off (for host/storage moves without live migrate)  
B) Is always faster than vMotion for powered-on VMs  
C) Deletes the VM  
D) Needs no datastore  

**Q28.** Fault Tolerance (FT) differs from HA because FT:  
A) Maintains a live secondary VM for continuous availability (limited use cases)  
B) Only restarts after crash like classic HA  
C) Is a backup product  
D) Replaces SAN multipathing  

**Q29.** During ESXi host patching, best practice is:  
A) Place host in maintenance mode, evacuate VMs (vMotion), patch, then exit and verify  
B) Patch all hosts simultaneously at peak with VMs running unmanaged  
C) Delete the cluster first  
D) Disable backups for a month  

**Q30.** If some VMs do not restart after host failure, check first:  
A) HA settings, admission control, datastore heartbeats, VM overrides, affinity rules, resources  
B) Only the office coffee machine  
C) Only keyboard layout  
D) Only desk numbers  

---

## Part 3 — VM storage: datastores, SAN/NAS, snapshots (Q31–Q45)

**Q31.** A VMFS datastore is typically presented from:  
A) Block storage LUN (SAN/iSCSI/FC) formatted with VMFS  
B) Only a USB mouse  
C) An MX record  
D) A printer queue  

**Q32.** An NFS datastore is an example of:  
A) NAS file storage used as a VMware datastore  
B) Local DAS only always  
C) Fibre Channel zoning  
D) Exchange transport  

**Q33.** DAS for a hypervisor typically means:  
A) Disks local to that host (not shared cluster storage)  
B) Always shared across 32 hosts  
C) Cloud object storage only  
D) Tape library  

**Q34.** Primary difference: SAN vs NAS for virtualization:  
A) SAN presents block (often VMFS); NAS presents files (often NFS)  
B) SAN is Windows-only  
C) NAS cannot store VMDKs  
D) SAN cannot be monitored  

**Q35.** A LUN in a VMware context is often:  
A) The SAN volume presented to ESXi and used as a datastore (or RDM)  
B) A vCenter tag only  
C) A Linux user  
D) A Veeam license key  

**Q36.** Multipathing (NMP/MPIO) on ESXi provides:  
A) Redundant storage paths and failover/load balance policies  
B) Email encryption  
C) AD replication  
D) Container networking only  

**Q37.** RDM (Raw Device Mapping) is used when:  
A) A VM needs direct access to a SAN LUN (specific app/clustering cases)  
B) You want to disable all disks  
C) You only use ISO files  
D) You delete VMFS  

**Q38.** Thin-provisioned VMDK means:  
A) Space is allocated as data is written (monitor datastore free space)  
B) The VMDK is always fully pre-allocated  
C) Backup is disabled  
D) HA is off  

**Q39.** Datastore at 100% used commonly causes:  
A) VMs to pause/fail and snapshot/backup problems  
B) Instant free vMotion licenses  
C) Faster Exchange  
D) Automatic DR success  

**Q40.** Storage I/O Control (SIOC) / I/O shares help:  
A) Manage contention when multiple VMs fight for datastore I/O  
B) Create CIFS users  
C) Patch vCenter plugins only  
D) Replace Veeam  

**Q41.** Zoning on FC switches for ESXi clusters should:  
A) Allow required host HBAs to see required storage targets  
B) Open all WWNs to everything always  
C) Be changed without documentation  
D) Be ignored if using vMotion  

**Q42.** CIFS/SMB shares in a VMware bank environment are commonly:  
A) Business file shares on NAS/file-server VMs (not the same as NFS datastores)  
B) The only way to boot ESXi  
C) Required for vMotion  
D) Used instead of VMX files  

**Q43.** Before Storage vMotion of a critical DB VM:  
A) Check datastore capacity/performance, paths, snapshots, and change window  
B) Delete the VM first  
C) Disable all monitoring permanently  
D) Format both datastores  

**Q44.** Array snapshots vs VMware snapshots:  
A) Both are point-in-time, but different layers; neither alone replaces offsite backup policy  
B) They are identical always  
C) Array snapshots delete VMs  
D) VMware snapshots are always immutable offsite copies  

**Q45.** vSAN (if used) is:  
A) VMware software-defined shared storage using host disks  
B) A Microsoft mail protocol  
C) A Linux package manager  
D) A tape encryption standard  

---

## Part 4 — VM networking (Q46–Q52)

**Q46.** A vSwitch / virtual switch connects:  
A) VM vNICs to physical NICs/uplinks and port groups  
B) SAN LUNs to tapes only  
C) AD sites to MX records only  
D) Backup repositories to printers  

**Q47.** A Port Group typically defines:  
A) Network policy/VLAN for VM connections  
B) Disk provisioning type only  
C) Snapshot size  
D) HA restart priority only  

**Q48.** A Distributed Switch (VDS) advantage is:  
A) Centralized network config across many hosts  
B) Automatic Exchange CU install  
C) Free SAN capacity  
D) Removal of firewalls  

**Q49.** VM network performance issues—useful checks include:  
A) vNIC type, packet loss, uplink health, VLAN tags, guest tools/drivers  
B) Only mouse DPI  
C) Only chair height  
D) Only logo colour  

**Q50.** Separating management, vMotion, and VM traffic is recommended to:  
A) Improve security and performance isolation  
B) Increase ransomware success  
C) Disable logging  
D) Reduce the need for DNS  

**Q51.** Jumbo frames for vMotion/storage networks require:  
A) End-to-end MTU consistency  
B) Disabling all NICs  
C) Turning off vCenter  
D) Deleting port groups  

**Q52.** If a VM cannot ping its gateway after vMotion:  
A) Check port group/VLAN consistency across hosts and uplink trunks  
B) Reformat the SAN  
C) Delete VMware Tools as first step  
D) Disable HA forever  

---

## Part 5 — VM backup, replication & DR / Veeam (Q53–Q68)

**Q53.** Veeam Backup & Replication is primarily used to:  
A) Back up and restore VMs/data and optionally replicate VMs  
B) Design bank products  
C) Replace core switches  
D) Manage HR leave  

**Q54.** Image-level VM backup typically captures:  
A) The VM disks/configuration at hypervisor level (often app-aware)  
B) Only the desktop shortcut  
C) Only DNS cache  
D) Only printer drivers  

**Q55.** Application-aware processing helps when backing up:  
A) VMs running Exchange/SQL/AD-like transactional apps  
B) Powered-off templates only  
C) Empty resource pools  
D) Distributed switches  

**Q56.** Backup vs replication for VMs:  
A) Backup retains recovery points; replication keeps a warm copy for faster failover  
B) They are the same setting  
C) Replication only works on printers  
D) Backup cannot restore files  

**Q57.** RPO means:  
A) Maximum acceptable data loss measured in time  
B) Maximum time to restore service  
C) Number of ESXi hosts  
D) vCPU count  

**Q58.** RTO means:  
A) Maximum acceptable time to restore service  
B) Maximum data loss only  
C) Datastore block size  
D) VLAN ID  

**Q59.** Bare-metal restore in a virtualized bank still matters for:  
A) Physical hosts/appliances and full-system recovery cases  
B) Only wallpapers  
C) Only mouse devices  
D) Only cables  

**Q60.** “Unable to snapshot VM” during Veeam job—first actions:  
A) Check existing snapshots, VMware Tools/VSS, datastore space, permissions, logs; fix and re-run  
B) Ignore until year-end  
C) Delete the VM from disk  
D) Disable all alerts permanently  

**Q61.** A backup repository at 98% full risks:  
A) Failed VM backup jobs and unprotected workloads  
B) Faster HA restarts always  
C) Free vSphere licenses  
D) Automatic patch compliance  

**Q62.** Why test VM restores regularly?  
A) Backups are only proven when restores succeed  
B) Restores never fail  
C) Testing replaces firewalls  
D) Testing deletes clusters safely always  

**Q63.** Instant VM Recovery / similar features are used to:  
A) Run a VM from backup storage quickly to reduce RTO  
B) Permanently replace production SAN  
C) Disable replication  
D) Remove need for change control  

**Q64.** Replication lag rising on a critical VM means:  
A) Potential RPO breach if DR failover is required  
B) Guaranteed better performance  
C) Extra Exchange CALs  
D) Patches applied  

**Q65.** 3-2-1 rule for VM data protection:  
A) 3 copies, 2 media/types, 1 offsite/offline/immutable  
B) 3 hosts in one rack only  
C) Backup every 321 days  
D) Keep 321 snapshots forever  

**Q66.** Immutable VM backups help protect against:  
A) Ransomware deleting/encrypting backup copies  
B) Slow mouse scroll  
C) Font mismatch  
D) HDMI flicker  

**Q67.** Guest file-level restore is useful when:  
A) Only specific files/folders are needed from a VM backup  
B) The whole cluster must be rebuilt always  
C) You want to delete the datastore  
D) HA is disabled  

**Q68.** OEM and third-party backup tools on Windows/Linux/UNIX VMs require:  
A) Compatibility testing, credential hygiene, and monitored job success  
B) No updates ever  
C) Domain Admin for all staff  
D) Disabling logs  

---

## Part 6 — Guest OS on VMs (Windows / Linux / UNIX) (Q69–Q78)

**Q69.** Before a Windows Server VM joins AD it needs:  
A) Correct DNS to domain controllers  
B) Exchange installed first  
C) vSAN only  
D) Rancher installed  

**Q70.** Safest first step for Windows File-Server VM migration:  
A) Inventory shares, permissions, size, and dependencies; then plan cutover  
B) Delete shares immediately  
C) Disable backups permanently  
D) Remove VMware Tools forever  

**Q71.** On a Linux VM, `du -sh *` helps:  
A) Find which directories consume disk  
B) Create a vSwitch  
C) Zone a SAN  
D) Open vCenter  

**Q72.** UNIX admin skills help with VMs because:  
A) Many core/middleware systems are UNIX/Linux guests with similar admin concepts  
B) UNIX VMs cannot be backed up  
C) UNIX has no permissions model  
D) UNIX forbids virtualization  

**Q73.** After expanding a VMDK, you usually must also:  
A) Grow the partition/filesystem inside the guest OS  
B) Delete VMware Tools  
C) Disable NIC  
D) Remove the VM from inventory  

**Q74.** Time sync issues in Windows VMs can break:  
A) Kerberos/AD authentication and log correlation  
B) Only wallpaper themes  
C) Only cable labels  
D) Only rack doors  

**Q75.** Hardening a new VM image should include:  
A) Patching, disabling unused services, controlled admin access, logging, AV/EDR  
B) Open RDP to the internet with blank password  
C) Shared local admin for all departments  
D) No monitoring agents  

**Q76.** Installing backup and monitoring agents on new VMs ensures:  
A) Protection and visibility—avoid blind spots  
B) Automatic free SAN upgrade  
C) Elimination of change control  
D) Instant ISO creation  

**Q77.** Linux service restart example:  
A) `systemctl restart sshd`  
B) `vMotion --force-all`  
C) `esxcli exchange repair`  
D) `cifs-zone create`  

**Q78.** A golden VM template for the bank should be:  
A) Patched, hardened, tooled (VMware Tools/agents), and documented  
B) Unpatched and unique every time  
C) Domain Admin nested by default for everyone  
D) Excluded from backup forever  

---

## Part 7 — Exchange, apps, monitoring on VMs (Q79–Q86)

**Q79.** Microsoft Exchange on VMs still requires the admin to manage:  
A) Mailbox databases, mail flow, certificates, and consistent backups  
B) Only vMotion maps  
C) Only FC zones  
D) Only Rancher charts  

**Q80.** Slow Outlook with Exchange DB VMDKs on a contended datastore suggests:  
A) Storage latency/noisy neighbour—evidence via ESXi/SAN metrics  
B) Only keyboard colour issues  
C) Only mouse brand issues  
D) Only desk location  

**Q81.** Application-aware backup of an Exchange VM is preferred because:  
A) It improves transactional consistency of mail databases  
B) Exchange cannot use virtual disks  
C) SMTP forbids backups  
D) DAGs prohibit snapshots of any kind always  

**Q82.** Monitoring VM infrastructure should track:  
A) Host/VM CPU, memory, datastore latency/free space, network, snapshots, backup success  
B) Only icon themes  
C) Only chair height  
D) Only mug counts  

**Q83.** Proactive alerts for VM backup failures should be:  
A) Actionable and delivered to on-call with low noise  
B) Disabled to reduce email  
C) Sent to no one  
D) Generated only yearly  

**Q84.** Verifying failover copies for critical VMs means:  
A) Testing that replicas/DR VMs actually start and serve data within RPO/RTO  
B) Assuming replication is fine if primary is up  
C) Never documenting results  
D) Only pinging vCenter  

**Q85.** Working with developers on a slow app VM includes:  
A) Sharing infra metrics (CPU ready, memory balloon, disk latency) and testing fixes  
B) Refusing all data  
C) Rebooting SAN blind daily  
D) Removing monitoring  

**Q86.** Right-sizing a VM means:  
A) Allocating vCPU/RAM/disk appropriate to demand—avoid chronic overcommit waste  
B) Giving every VM 64 vCPU by default  
C) Removing all limits forever  
D) Disabling Tools  

---

## Part 8 — Containers, Kubernetes, Rancher (Q87–Q92)

**Q87.** Containers differ from VMs mainly because containers:  
A) Share the host OS kernel and package apps more lightly  
B) Always include a full hardware BIOS each  
C) Cannot be networked  
D) Need no security controls  

**Q88.** Kubernetes is:  
A) A container orchestration platform  
B) A VMware snapshot type  
C) An Exchange connector  
D) A tape library firmware  

**Q89.** A Pod in Kubernetes is:  
A) Smallest deployable unit (one or more containers)  
B) An ESXi host profile  
C) A VMX file  
D) A CIFS ACL  

**Q90.** SUSE Rancher is mainly used to:  
A) Manage Kubernetes clusters at scale  
B) Replace vCenter for ESXi HA  
C) Configure FC zoning  
D) Author Outlook rules  

**Q91.** In many banks, VMs and Kubernetes coexist because:  
A) Classic systems stay on VMs while newer apps may run in containers  
B) Kubernetes deletes the need for ESXi always  
C) VMs cannot run on SAN  
D) Rancher replaces Veeam  

**Q92.** Protecting containerized apps still requires:  
A) Cluster backup/DR strategy, registry security, and underlying VM/host protection  
B) No backups because containers are ephemeral always enough  
C) Disabling RBAC  
D) Sharing kubeconfig publicly  

---

## Part 9 — Security, ITIL, documentation, TCB behaviour (Q93–Q100)

**Q93.** Securing the VM platform includes:  
A) ESXi/vCenter hardening, RBAC, patching, logging, segmented networks  
B) One shared administrator@vsphere.local password on a whiteboard  
C) Disabling audit events  
D) Exposing DCUI to the internet  

**Q94.** Patching VMware Tools and guest OS is important because:  
A) Security fixes and compatibility/performance improvements  
B) It only changes wallpaper  
C) It removes the need for backups  
D) It disables HA  

**Q95.** In ITIL terms, a VM host outage restored via HA is primarily:  
A) An Incident (service impact/restore); recurring root cause may be a Problem  
B) A marketing campaign  
C) A loan product launch  
D) A teller training module  

**Q96.** Technical documentation for a VM cluster should include:  
A) Diagrams, host/datastore inventory, network design, backup/DR steps, escalations  
B) Nothing—memory is enough  
C) Only the cluster name  
D) Only a screenshot of wallpaper  

**Q97.** 2nd-level support for a VM performance ticket means:  
A) Deep-dive host/VM metrics, identify constraint, remediate or escalate with evidence  
B) Only reset the user password every time  
C) Close without analysis  
D) Blame the user always  

**Q98.** Tanzania Commercial Bank core values include:  
A) Customer Focus, Trustworthy, Creativity, Teamwork, Excellence  
B) Delay, Blame, Secrecy, Chaos  
C) Speed only  
D) Hardware brand loyalty only  

**Q99.** Under P1 pressure (many VMs down), best practice is:  
A) Methodical triage, protect data, communicate clearly, escalate early with facts  
B) Randomly reboot every SAN and switch at once  
C) Hide the incident  
D) Leave without handover  

**Q100.** Prioritizing work when VM backups failed and a new CIFS share is requested:  
A) Fix backup/protection risk first; communicate timeline for the share request  
B) Always do the newest email first ignoring risk  
C) Ignore failed backups  
D) Do neither until month-end  

---

**End of paper**
