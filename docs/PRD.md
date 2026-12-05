# ChangeRadar - Product Requirements Document

**Status:** Initial draft  
**Last updated:** 2026-12-05

## 1. Summary

ChangeRadar is intended to help teams notice, understand, and act on meaningful changes across their work and connected services. This draft establishes a starting point for product discovery; the target users, initial integrations, and release scope still need stakeholder confirmation.

## 2. Problem

Changes to projects and connected tools can be difficult to track across separate sources. Teams may miss relevant updates or spend time checking multiple places to understand what changed and whether it needs attention.

## 3. Goals

- Provide a consolidated view of relevant changes.
- Make each change understandable through its source, time, and context.
- Help users focus on changes that require follow-up.
- Establish a foundation for integrations, initially considering Atlassian products.

## 4. Non-goals for the initial release

- Replacing the source systems where changes originate.
- Automatically modifying or approving changes on a user's behalf.
- Supporting every possible integration at launch.

## 5. Users

**Primary user (working assumption):** A team member or project lead who needs to monitor activity across projects and tools.

This persona and its specific workflows require validation.

## 6. Proposed initial capabilities

1. **Change feed:** Show a chronological list of changes from configured sources.
2. **Change details:** Display the source, timestamp, summary, and a link to the original item when available.
3. **Filtering:** Allow users to narrow the feed by source and relevant project or workspace.
4. **Atlassian integration discovery:** Validate which Atlassian products and change events are needed before choosing an implementation.

These are candidate capabilities, not a finalized release commitment.

## 7. User stories

- As a team member, I want to see recent changes in one place so I do not have to check each source separately.
- As a project lead, I want to understand where a change came from and open its original record so I can follow up.
- As a user, I want to filter changes by project or source so I can focus on the work relevant to me.

## 8. Success measures

Targets will be set after baseline discovery. Candidate measures:

- Time required to find a relevant change across connected sources.
- Percentage of users who can identify a change's source and original record.
- Adoption and repeat usage of the consolidated change feed.

## 9. Open questions

- Which user segment and primary workflow should the first release serve?
- Which Atlassian products and event types are in scope?
- Are non-Atlassian sources required for the initial release?
- What authentication, authorization, and tenant-isolation requirements apply?
- Should users receive notifications, or is an in-product feed sufficient?
- What are the deployment, data-retention, and compliance constraints?

## 10. Assumptions and risks

- The working product concept is a cross-tool change feed; confirm this with stakeholders.
- Access to source data must respect each source's permissions and security model.
- Integration availability and event freshness depend on the selected source APIs.
