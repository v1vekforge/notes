# Feature implementation tracker

One row per master checklist entry. IDs use PRD section and ordinal; duplicate names retain independent IDs. **Tested** applies only to the named requirement, **Partial** records a working subset, and **Planned** is not implemented or proven. Phase is the primary delivery phase; infrastructure/security gates apply earlier where required.

22 tested · 5 partial · 1079 planned · 1106 total.

## 1. Authentication and user accounts

| ID | Phase | Requirement | Status | Evidence / scope |
|---|---:|---|---|---|
| 1.01 | 1 | User registration | Tested | registration flow |
| 1.02 | 1 | Email and password login | Tested | login/session flow |
| 1.03 | 1 | Passwordless email login | Planned | — |
| 1.04 | 1 | Google sign-in | Planned | — |
| 1.05 | 1 | Apple sign-in | Planned | — |
| 1.06 | 1 | Passkey authentication | Planned | — |
| 1.07 | 1 | Email verification | Tested | email-link flow, expiry, replay, CSRF and workspace gate tests |
| 1.08 | 1 | Password reset | Tested | recovery link, password rotation, session and token invalidation tests |
| 1.09 | 1 | Two-factor authentication | Planned | — |
| 1.10 | 1 | User profile picture | Planned | — |
| 1.11 | 1 | Display name customization | Planned | — |
| 1.12 | 1 | Email address modification | Planned | — |
| 1.13 | 1 | Password modification | Tested | old-password check and session rotation tests |
| 1.14 | 1 | Account deletion | Planned | — |
| 1.15 | 1 | Multiple account support | Planned | — |
| 1.16 | 1 | Account switching | Planned | — |
| 1.17 | 1 | Session management | Planned | — |
| 1.18 | 1 | Connected device management | Planned | — |
| 1.19 | 1 | Remote session logout | Planned | — |
| 1.20 | 1 | Personal preferences | Planned | — |
| 1.21 | 1 | Language settings | Planned | — |

## 2. Workspace management

| ID | Phase | Requirement | Status | Evidence / scope |
|---|---:|---|---|---|
| 2.01 | 1 | Create workspaces | Tested | create/switch/rename flow |
| 2.02 | 1 | Multiple workspaces | Tested | create/switch/rename flow |
| 2.03 | 1 | Switch between workspaces | Tested | create/switch/rename flow |
| 2.04 | 1 | Rename workspaces | Tested | create/switch/rename flow |
| 2.05 | 1 | Workspace icons | Planned | — |
| 2.06 | 1 | Workspace descriptions | Tested | workspace form and display |
| 2.07 | 1 | Personal workspaces | Tested | registration and ownership test |
| 2.08 | 1 | Collaborative workspaces | Planned | — |
| 2.09 | 1 | Workspace member invitations | Planned | — |
| 2.10 | 1 | Workspace ownership transfer | Planned | — |
| 2.11 | 1 | Workspace deletion | Planned | — |
| 2.12 | 1 | Workspace-wide search | Tested | workspace search and tenant-boundary tests |
| 2.13 | 1 | Workspace settings | Planned | — |
| 2.14 | 1 | Workspace data export | Planned | — |
| 2.15 | 1 | Workspace usage statistics | Planned | — |
| 2.16 | 1 | Workspace subscription management | Planned | — |
| 2.17 | 1 | Teamspaces | Planned | — |
| 2.18 | 1 | Private teamspaces | Planned | — |
| 2.19 | 1 | Open teamspaces | Planned | — |
| 2.20 | 1 | Closed teamspaces | Planned | — |
| 2.21 | 1 | Teamspace permissions | Planned | — |
| 2.22 | 1 | Teamspace archiving | Planned | — |

## 3. Page management

| ID | Phase | Requirement | Status | Evidence / scope |
|---|---:|---|---|---|
| 3.01 | 1 | Unlimited personal pages | Planned | — |
| 3.02 | 1 | Nested pages | Tested | nested-page flow and move test |
| 3.03 | 1 | Subpages | Tested | nested-page flow |
| 3.04 | 1 | Create blank pages | Planned | — |
| 3.05 | 1 | Create pages from templates | Planned | — |
| 3.06 | 1 | Rename pages | Tested | page-edit flow |
| 3.07 | 1 | Duplicate pages | Planned | — |
| 3.08 | 1 | Delete pages | Partial | soft-delete leaf pages; parent deletion remains partial |
| 3.09 | 1 | Archive pages | Planned | — |
| 3.10 | 1 | Move pages | Tested | move and cycle/cross-tenant tests |
| 3.11 | 1 | Restore deleted pages | Tested | restore flow |
| 3.12 | 1 | Favourite pages | Tested | favourite flow |
| 3.13 | 1 | Recently visited pages | Partial | tracked when opened from navigation buttons; direct links are not tracked |
| 3.14 | 1 | Page icons | Planned | — |
| 3.15 | 1 | Custom emoji icons | Planned | — |
| 3.16 | 1 | Uploaded image icons | Planned | — |
| 3.17 | 1 | Page cover images | Planned | — |
| 3.18 | 1 | Custom cover uploads | Planned | — |
| 3.19 | 1 | Cover image repositioning | Planned | — |
| 3.20 | 1 | Page descriptions | Planned | — |
| 3.21 | 1 | Full-width page layout | Planned | — |
| 3.22 | 1 | Small-text mode | Planned | — |
| 3.23 | 1 | Page locking | Planned | — |
| 3.24 | 1 | Page links | Planned | — |
| 3.25 | 1 | Page backlinks | Planned | — |
| 3.26 | 1 | Page breadcrumbs | Tested | nested-page flow |
| 3.27 | 1 | Page ownership | Planned | — |
| 3.28 | 1 | Page verification | Planned | — |
| 3.29 | 1 | Verification expiration | Planned | — |
| 3.30 | 1 | Page analytics | Planned | — |
| 3.31 | 1 | Page version history | Planned | — |
| 3.32 | 1 | Page sharing | Planned | — |
| 3.33 | 1 | Page export | Planned | — |
| 3.34 | 1 | Page comments | Planned | — |
| 3.35 | 1 | Page-level notifications | Planned | — |
| 3.36 | 1 | Trash management | Partial | trash and restore flow |
| 3.37 | 1 | Permanent deletion | Planned | — |

## 4. Block-based editor

| ID | Phase | Requirement | Status | Evidence / scope |
|---|---:|---|---|---|
| 4.01 | 2 | Block-based content architecture | Planned | — |
| 4.02 | 2 | Unique block identifiers | Planned | — |
| 4.03 | 2 | Insert blocks | Planned | — |
| 4.04 | 2 | Delete blocks | Planned | — |
| 4.05 | 2 | Duplicate blocks | Planned | — |
| 4.06 | 2 | Move blocks | Planned | — |
| 4.07 | 2 | Drag-and-drop blocks | Planned | — |
| 4.08 | 2 | Nested blocks | Planned | — |
| 4.09 | 2 | Multi-block selection | Planned | — |
| 4.10 | 2 | Block indentation | Planned | — |
| 4.11 | 2 | Block outdentation | Planned | — |
| 4.12 | 2 | Block conversion | Planned | — |
| 4.13 | 2 | Block contextual menus | Planned | — |
| 4.14 | 2 | Block-level links | Planned | — |
| 4.15 | 2 | Block-level comments | Planned | — |
| 4.16 | 2 | Block background colours | Planned | — |
| 4.17 | 2 | Block text colours | Planned | — |
| 4.18 | 2 | Slash-command menu | Planned | — |
| 4.19 | 2 | Keyboard shortcuts | Planned | — |
| 4.20 | 2 | Markdown shortcuts | Planned | — |
| 4.21 | 2 | Undo | Planned | — |
| 4.22 | 2 | Redo | Planned | — |
| 4.23 | 2 | Automatic saving | Planned | — |
| 4.24 | 2 | Copy and paste | Planned | — |
| 4.25 | 2 | Paste formatted content | Planned | — |
| 4.26 | 2 | Paste plain text | Planned | — |
| 4.27 | 2 | Synced blocks | Planned | — |
| 4.28 | 2 | Unsync blocks | Planned | — |
| 4.29 | 2 | Multi-column layouts | Planned | — |
| 4.30 | 2 | Resizable columns | Planned | — |

## 5. Text formatting

| ID | Phase | Requirement | Status | Evidence / scope |
|---|---:|---|---|---|
| 5.01 | 2 | Bold | Planned | — |
| 5.02 | 2 | Italic | Planned | — |
| 5.03 | 2 | Underline | Planned | — |
| 5.04 | 2 | Strikethrough | Planned | — |
| 5.05 | 2 | Inline code | Planned | — |
| 5.06 | 2 | Hyperlinks | Planned | — |
| 5.07 | 2 | Text colours | Planned | — |
| 5.08 | 2 | Text highlighting | Planned | — |
| 5.09 | 2 | Default font | Planned | — |
| 5.10 | 2 | Serif font | Planned | — |
| 5.11 | 2 | Monospace font | Planned | — |
| 5.12 | 2 | Inline mathematical equations | Planned | — |
| 5.13 | 2 | Emoji insertion | Planned | — |
| 5.14 | 2 | User mentions | Planned | — |
| 5.15 | 2 | Page mentions | Planned | — |
| 5.16 | 2 | Date mentions | Planned | — |
| 5.17 | 2 | Reminder mentions | Planned | — |
| 5.18 | 2 | Link previews | Planned | — |
| 5.19 | 2 | Floating formatting toolbar | Planned | — |

## 6. Content block types

| ID | Phase | Requirement | Status | Evidence / scope |
|---|---:|---|---|---|
| 6.01 | 2 | Paragraph block | Planned | — |
| 6.02 | 2 | Heading 1 | Planned | — |
| 6.03 | 2 | Heading 2 | Planned | — |
| 6.04 | 2 | Heading 3 | Planned | — |
| 6.05 | 2 | Bulleted list | Planned | — |
| 6.06 | 2 | Numbered list | Planned | — |
| 6.07 | 2 | Checklist | Planned | — |
| 6.08 | 2 | Toggle list | Planned | — |
| 6.09 | 2 | Toggle heading 1 | Planned | — |
| 6.10 | 2 | Toggle heading 2 | Planned | — |
| 6.11 | 2 | Toggle heading 3 | Planned | — |
| 6.12 | 2 | Quote block | Planned | — |
| 6.13 | 2 | Callout block | Planned | — |
| 6.14 | 2 | Divider | Planned | — |
| 6.15 | 2 | Code block | Planned | — |
| 6.16 | 2 | Mathematical equation block | Planned | — |
| 6.17 | 2 | Table of contents | Planned | — |
| 6.18 | 2 | Breadcrumb block | Planned | — |
| 6.19 | 2 | Simple table | Planned | — |
| 6.20 | 2 | Image block | Planned | — |
| 6.21 | 2 | Video block | Planned | — |
| 6.22 | 2 | Audio block | Planned | — |
| 6.23 | 2 | File attachment block | Planned | — |
| 6.24 | 2 | PDF block | Planned | — |
| 6.25 | 2 | Bookmark block | Planned | — |
| 6.26 | 2 | Embed block | Planned | — |
| 6.27 | 2 | Page block | Planned | — |
| 6.28 | 2 | Link-to-page block | Planned | — |
| 6.29 | 2 | Synced block | Planned | — |
| 6.30 | 2 | Button block | Planned | — |
| 6.31 | 2 | Database block | Planned | — |
| 6.32 | 2 | Linked database block | Planned | — |
| 6.33 | 2 | Column block | Planned | — |
| 6.34 | 2 | Table row block | Planned | — |
| 6.35 | 2 | Meeting notes block | Planned | — |

## 7. Code editor

| ID | Phase | Requirement | Status | Evidence / scope |
|---|---:|---|---|---|
| 7.01 | 2 | Syntax highlighting | Planned | — |
| 7.02 | 2 | Programming language selection | Planned | — |
| 7.03 | 2 | Code copying | Planned | — |
| 7.04 | 2 | Line wrapping | Planned | — |
| 7.05 | 2 | Code captions | Planned | — |
| 7.06 | 2 | Plain-text code | Planned | — |
| 7.07 | 2 | Mermaid diagrams | Planned | — |
| 7.08 | 2 | Flowchart rendering | Planned | — |
| 7.09 | 2 | Sequence diagram rendering | Planned | — |
| 7.10 | 2 | Class diagram rendering | Planned | — |
| 7.11 | 2 | Entity relationship diagrams | Planned | — |
| 7.12 | 2 | Gantt diagram rendering | Planned | — |

## 8. Media and file management

| ID | Phase | Requirement | Status | Evidence / scope |
|---|---:|---|---|---|
| 8.01 | 2 | Image uploads | Planned | — |
| 8.02 | 2 | Multiple file uploads | Planned | — |
| 8.03 | 2 | Video uploads | Planned | — |
| 8.04 | 2 | Audio uploads | Planned | — |
| 8.05 | 2 | PDF uploads | Planned | — |
| 8.06 | 2 | Document attachments | Planned | — |
| 8.07 | 2 | Drag-and-drop uploads | Planned | — |
| 8.08 | 2 | Clipboard image pasting | Planned | — |
| 8.09 | 2 | External media URLs | Planned | — |
| 8.10 | 2 | Image resizing | Planned | — |
| 8.11 | 2 | Media captions | Planned | — |
| 8.12 | 2 | Image alignment | Planned | — |
| 8.13 | 2 | Full-screen image preview | Planned | — |
| 8.14 | 2 | Image replacement | Planned | — |
| 8.15 | 2 | File downloading | Planned | — |
| 8.16 | 2 | Embedded video player | Planned | — |
| 8.17 | 2 | Embedded audio player | Planned | — |
| 8.18 | 2 | PDF viewer | Planned | — |
| 8.19 | 2 | Image search integration | Planned | — |
| 8.20 | 2 | Cloud file storage | Planned | — |
| 8.21 | 2 | Upload progress indicators | Planned | — |
| 8.22 | 2 | Plan-based upload limits | Planned | — |

## 9. Database fundamentals

| ID | Phase | Requirement | Status | Evidence / scope |
|---|---:|---|---|---|
| 9.01 | 3 | Create databases | Planned | — |
| 9.02 | 3 | Full-page databases | Planned | — |
| 9.03 | 3 | Inline databases | Planned | — |
| 9.04 | 3 | Linked database views | Planned | — |
| 9.05 | 3 | Multiple data sources | Planned | — |
| 9.06 | 3 | Database duplication | Planned | — |
| 9.07 | 3 | Database deletion | Planned | — |
| 9.08 | 3 | Database locking | Planned | — |
| 9.09 | 3 | Database templates | Planned | — |
| 9.10 | 3 | Recurring database templates | Planned | — |
| 9.11 | 3 | Database descriptions | Planned | — |
| 9.12 | 3 | Database search | Planned | — |
| 9.13 | 3 | Database entry creation | Planned | — |
| 9.14 | 3 | Database entry deletion | Planned | — |
| 9.15 | 3 | Database entry duplication | Planned | — |
| 9.16 | 3 | Bulk editing | Planned | — |
| 9.17 | 3 | Bulk deletion | Planned | — |
| 9.18 | 3 | Bulk property updates | Planned | — |
| 9.19 | 3 | Drag-and-drop row reordering | Planned | — |
| 9.20 | 3 | Database relations | Planned | — |
| 9.21 | 3 | Database rollups | Planned | — |
| 9.22 | 3 | Formula engine | Planned | — |
| 9.23 | 3 | CSV import | Planned | — |
| 9.24 | 3 | CSV export | Planned | — |
| 9.25 | 3 | Database automations | Planned | — |
| 9.26 | 3 | Database permissions | Planned | — |
| 9.27 | 3 | Database property permissions | Planned | — |
| 9.28 | 3 | Database page-level access | Planned | — |
| 9.29 | 3 | Database entries as editable pages | Planned | — |

## 10. Database property types

| ID | Phase | Requirement | Status | Evidence / scope |
|---|---:|---|---|---|
| 10.01 | 3 | Title | Planned | — |
| 10.02 | 3 | Text | Planned | — |
| 10.03 | 3 | Number | Planned | — |
| 10.04 | 3 | Select | Planned | — |
| 10.05 | 3 | Multi-select | Planned | — |
| 10.06 | 3 | Status | Planned | — |
| 10.07 | 3 | Date | Planned | — |
| 10.08 | 3 | Date range | Planned | — |
| 10.09 | 3 | Person | Planned | — |
| 10.10 | 3 | Files and media | Planned | — |
| 10.11 | 3 | Checkbox | Planned | — |
| 10.12 | 3 | URL | Planned | — |
| 10.13 | 3 | Email | Planned | — |
| 10.14 | 3 | Phone number | Planned | — |
| 10.15 | 3 | Formula | Planned | — |
| 10.16 | 3 | Relation | Planned | — |
| 10.17 | 3 | Rollup | Planned | — |
| 10.18 | 3 | Created time | Planned | — |
| 10.19 | 3 | Created by | Planned | — |
| 10.20 | 3 | Last edited time | Planned | — |
| 10.21 | 3 | Last edited by | Planned | — |
| 10.22 | 3 | Unique ID | Planned | — |
| 10.23 | 3 | Button | Planned | — |
| 10.24 | 3 | Place/location | Planned | — |
| 10.25 | 3 | Verification | Planned | — |
| 10.26 | 3 | AI-generated properties | Planned | — |

## 11. Property customization

| ID | Phase | Requirement | Status | Evidence / scope |
|---|---:|---|---|---|
| 11.01 | 3 | Property renaming | Planned | — |
| 11.02 | 3 | Property descriptions | Planned | — |
| 11.03 | 3 | Property type conversion | Planned | — |
| 11.04 | 3 | Property duplication | Planned | — |
| 11.05 | 3 | Property deletion | Planned | — |
| 11.06 | 3 | Property visibility | Planned | — |
| 11.07 | 3 | Property reordering | Planned | — |
| 11.08 | 3 | Custom select options | Planned | — |
| 11.09 | 3 | Custom option colours | Planned | — |
| 11.10 | 3 | Custom status groups | Planned | — |
| 11.11 | 3 | Currency formatting | Planned | — |
| 11.12 | 3 | Percentage formatting | Planned | — |
| 11.13 | 3 | Decimal formatting | Planned | — |
| 11.14 | 3 | Number formatting | Planned | — |
| 11.15 | 3 | Progress bars | Planned | — |
| 11.16 | 3 | Progress rings | Planned | — |
| 11.17 | 3 | Date formatting | Planned | — |
| 11.18 | 3 | Time formatting | Planned | — |
| 11.19 | 3 | Time zone selection | Planned | — |
| 11.20 | 3 | Unique ID prefixes | Planned | — |

## 12. Database views

| ID | Phase | Requirement | Status | Evidence / scope |
|---|---:|---|---|---|
| 12.01 | 3 | Table view | Planned | — |
| 12.02 | 3 | Kanban board view | Planned | — |
| 12.03 | 3 | List view | Planned | — |
| 12.04 | 3 | Gallery view | Planned | — |
| 12.05 | 3 | Calendar view | Planned | — |
| 12.06 | 3 | Timeline view | Planned | — |
| 12.07 | 3 | Chart view | Planned | — |
| 12.08 | 3 | Form view | Planned | — |
| 12.09 | 3 | Map view | Planned | — |
| 12.10 | 3 | Dashboard view | Planned | — |
| 12.11 | 3 | Multiple views per database | Planned | — |
| 12.12 | 3 | View renaming | Planned | — |
| 12.13 | 3 | View duplication | Planned | — |
| 12.14 | 3 | View deletion | Planned | — |
| 12.15 | 3 | View reordering | Planned | — |
| 12.16 | 3 | View-specific settings | Planned | — |
| 12.17 | 3 | View-specific filtering | Planned | — |
| 12.18 | 3 | View-specific sorting | Planned | — |
| 12.19 | 3 | View-specific property visibility | Planned | — |
| 12.20 | 3 | Side-peek page opening | Planned | — |
| 12.21 | 3 | Centre-peek page opening | Planned | — |
| 12.22 | 3 | Full-page opening | Planned | — |

## 13. Filtering, sorting and grouping

| ID | Phase | Requirement | Status | Evidence / scope |
|---|---:|---|---|---|
| 13.01 | 3 | Text filtering | Planned | — |
| 13.02 | 3 | Number filtering | Planned | — |
| 13.03 | 3 | Date filtering | Planned | — |
| 13.04 | 3 | Status filtering | Planned | — |
| 13.05 | 3 | Checkbox filtering | Planned | — |
| 13.06 | 3 | Person filtering | Planned | — |
| 13.07 | 3 | Relation filtering | Planned | — |
| 13.08 | 3 | Empty-value filtering | Planned | — |
| 13.09 | 3 | Non-empty-value filtering | Planned | — |
| 13.10 | 3 | Relative date filtering | Planned | — |
| 13.11 | 3 | Dynamic user filtering | Planned | — |
| 13.12 | 3 | AND conditions | Planned | — |
| 13.13 | 3 | OR conditions | Planned | — |
| 13.14 | 3 | Nested filter groups | Planned | — |
| 13.15 | 3 | Ascending sorting | Planned | — |
| 13.16 | 3 | Descending sorting | Planned | — |
| 13.17 | 3 | Multi-property sorting | Planned | — |
| 13.18 | 3 | Property grouping | Planned | — |
| 13.19 | 3 | Subgrouping | Planned | — |
| 13.20 | 3 | Hide empty groups | Planned | — |
| 13.21 | 3 | Collapse groups | Planned | — |
| 13.22 | 3 | Group reordering | Planned | — |
| 13.23 | 3 | Persistent view configurations | Planned | — |

## 14. Database calculations

| ID | Phase | Requirement | Status | Evidence / scope |
|---|---:|---|---|---|
| 14.01 | 4 | Count all | Planned | — |
| 14.02 | 4 | Count values | Planned | — |
| 14.03 | 4 | Count unique values | Planned | — |
| 14.04 | 4 | Count empty values | Planned | — |
| 14.05 | 4 | Count non-empty values | Planned | — |
| 14.06 | 4 | Percentage empty | Planned | — |
| 14.07 | 4 | Percentage non-empty | Planned | — |
| 14.08 | 4 | Sum | Planned | — |
| 14.09 | 4 | Average | Planned | — |
| 14.10 | 4 | Median | Planned | — |
| 14.11 | 4 | Minimum | Planned | — |
| 14.12 | 4 | Maximum | Planned | — |
| 14.13 | 4 | Range | Planned | — |
| 14.14 | 4 | Earliest date | Planned | — |
| 14.15 | 4 | Latest date | Planned | — |
| 14.16 | 4 | Date range calculation | Planned | — |
| 14.17 | 4 | Checked count | Planned | — |
| 14.18 | 4 | Unchecked count | Planned | — |
| 14.19 | 4 | Checked percentage | Planned | — |
| 14.20 | 4 | Unchecked percentage | Planned | — |

## 15. Formula engine

| ID | Phase | Requirement | Status | Evidence / scope |
|---|---:|---|---|---|
| 15.01 | 4 | Arithmetic operators | Planned | — |
| 15.02 | 4 | Comparison operators | Planned | — |
| 15.03 | 4 | Logical operators | Planned | — |
| 15.04 | 4 | Conditional expressions | Planned | — |
| 15.05 | 4 | Nested conditions | Planned | — |
| 15.06 | 4 | Mathematical functions | Planned | — |
| 15.07 | 4 | Text functions | Planned | — |
| 15.08 | 4 | String manipulation | Planned | — |
| 15.09 | 4 | Date functions | Planned | — |
| 15.10 | 4 | Time functions | Planned | — |
| 15.11 | 4 | Boolean functions | Planned | — |
| 15.12 | 4 | List functions | Planned | — |
| 15.13 | 4 | Regular expressions | Planned | — |
| 15.14 | 4 | Type conversion | Planned | — |
| 15.15 | 4 | Property references | Planned | — |
| 15.16 | 4 | Relation references | Planned | — |
| 15.17 | 4 | Rollup references | Planned | — |
| 15.18 | 4 | Variable declarations | Planned | — |
| 15.19 | 4 | Multiple variable declarations | Planned | — |
| 15.20 | 4 | List mapping | Planned | — |
| 15.21 | 4 | List filtering | Planned | — |
| 15.22 | 4 | List sorting | Planned | — |
| 15.23 | 4 | Formula autocomplete | Planned | — |
| 15.24 | 4 | Formula syntax highlighting | Planned | — |
| 15.25 | 4 | Formula error detection | Planned | — |
| 15.26 | 4 | Formula result preview | Planned | — |

## 16. Relational databases

| ID | Phase | Requirement | Status | Evidence / scope |
|---|---:|---|---|---|
| 16.01 | 4 | One-way relations | Planned | — |
| 16.02 | 4 | Two-way relations | Planned | — |
| 16.03 | 4 | Self-referencing relations | Planned | — |
| 16.04 | 4 | Single-page relations | Planned | — |
| 16.05 | 4 | Multiple-page relations | Planned | — |
| 16.06 | 4 | Related record selection | Planned | — |
| 16.07 | 4 | Related record creation | Planned | — |
| 16.08 | 4 | Related property aggregation | Planned | — |
| 16.09 | 4 | Rollup calculations | Planned | — |
| 16.10 | 4 | Cross-database references | Planned | — |
| 16.11 | 4 | Parent-child relationships | Planned | — |
| 16.12 | 4 | Relationship navigation | Planned | — |

## 17. Charts and dashboards

| ID | Phase | Requirement | Status | Evidence / scope |
|---|---:|---|---|---|
| 17.01 | 4 | Vertical bar charts | Planned | — |
| 17.02 | 4 | Horizontal bar charts | Planned | — |
| 17.03 | 4 | Line charts | Planned | — |
| 17.04 | 4 | Donut charts | Planned | — |
| 17.05 | 4 | Number charts | Planned | — |
| 17.06 | 4 | Chart aggregation | Planned | — |
| 17.07 | 4 | Chart filtering | Planned | — |
| 17.08 | 4 | Chart grouping | Planned | — |
| 17.09 | 4 | Chart sorting | Planned | — |
| 17.10 | 4 | Chart colour customization | Planned | — |
| 17.11 | 4 | Axis configuration | Planned | — |
| 17.12 | 4 | Chart legends | Planned | — |
| 17.13 | 4 | Data labels | Planned | — |
| 17.14 | 4 | Interactive chart tooltips | Planned | — |
| 17.15 | 4 | Chart image export | Planned | — |
| 17.16 | 4 | Multiple charts per database | Planned | — |
| 17.17 | 4 | Live dashboard updates | Planned | — |
| 17.18 | 4 | Multiple database views in dashboards | Planned | — |

## 18. Task and project management

| ID | Phase | Requirement | Status | Evidence / scope |
|---|---:|---|---|---|
| 18.01 | 5 | Task creation | Planned | — |
| 18.02 | 5 | Task descriptions | Planned | — |
| 18.03 | 5 | Task completion | Planned | — |
| 18.04 | 5 | Task priorities | Planned | — |
| 18.05 | 5 | Task statuses | Planned | — |
| 18.06 | 5 | Task assignments | Planned | — |
| 18.07 | 5 | Start dates | Planned | — |
| 18.08 | 5 | Due dates | Planned | — |
| 18.09 | 5 | Subtasks | Planned | — |
| 18.10 | 5 | Parent tasks | Planned | — |
| 18.11 | 5 | Task dependencies | Planned | — |
| 18.12 | 5 | Blocking tasks | Planned | — |
| 18.13 | 5 | Blocked tasks | Planned | — |
| 18.14 | 5 | Recurring tasks | Planned | — |
| 18.15 | 5 | Project milestones | Planned | — |
| 18.16 | 5 | Project progress | Planned | — |
| 18.17 | 5 | Project timelines | Planned | — |
| 18.18 | 5 | Sprint planning | Planned | — |
| 18.19 | 5 | Sprint boards | Planned | — |
| 18.20 | 5 | Backlog management | Planned | — |
| 18.21 | 5 | Task reminders | Planned | — |
| 18.22 | 5 | My Tasks dashboard | Planned | — |
| 18.23 | 5 | Task templates | Planned | — |
| 18.24 | 5 | Dependency date shifting | Planned | — |
| 18.25 | 5 | Project and task relationships | Planned | — |

## 19. Knowledge management and wikis

| ID | Phase | Requirement | Status | Evidence / scope |
|---|---:|---|---|---|
| 19.01 | 5 | Personal knowledge base | Planned | — |
| 19.02 | 5 | Collaborative knowledge base | Planned | — |
| 19.03 | 5 | Wiki creation | Planned | — |
| 19.04 | 5 | Wiki homepages | Planned | — |
| 19.05 | 5 | Knowledge categorization | Planned | — |
| 19.06 | 5 | Page ownership | Planned | — |
| 19.07 | 5 | Verified content | Planned | — |
| 19.08 | 5 | Content verification expiration | Planned | — |
| 19.09 | 5 | Internal linking | Planned | — |
| 19.10 | 5 | Backlink discovery | Planned | — |
| 19.11 | 5 | Related content navigation | Planned | — |
| 19.12 | 5 | Documentation organization | Planned | — |
| 19.13 | 5 | Knowledge search | Planned | — |

## 20. Search and navigation

| ID | Phase | Requirement | Status | Evidence / scope |
|---|---:|---|---|---|
| 20.01 | 1 | Global search | Planned | — |
| 20.02 | 1 | Full-text search | Planned | — |
| 20.03 | 1 | Page-title search | Partial | title and body search implemented; separate title-only mode not yet available |
| 20.04 | 1 | Database search | Planned | — |
| 20.05 | 1 | Search filters | Planned | — |
| 20.06 | 1 | Search by creator | Planned | — |
| 20.07 | 1 | Search by location | Planned | — |
| 20.08 | 1 | Search by date | Planned | — |
| 20.09 | 1 | Recent searches | Planned | — |
| 20.10 | 1 | Search result highlighting | Planned | — |
| 20.11 | 1 | Search result previews | Planned | — |
| 20.12 | 1 | Quick page switching | Planned | — |
| 20.13 | 1 | Sidebar navigation | Tested | workspace and nested-page HTTP flows |
| 20.14 | 1 | Collapsible sidebar | Planned | — |
| 20.15 | 1 | Expandable page hierarchy | Planned | — |
| 20.16 | 1 | Sidebar drag-and-drop | Planned | — |
| 20.17 | 1 | Favourites section | Tested | favourite flow |
| 20.18 | 1 | Private pages section | Planned | — |
| 20.19 | 1 | Shared pages section | Planned | — |
| 20.20 | 1 | Teamspace section | Planned | — |
| 20.21 | 1 | Home dashboard | Planned | — |
| 20.22 | 1 | Recently visited pages | Partial | recent area verified with explicit open; direct links are not tracked |
| 20.23 | 1 | Back navigation | Planned | — |
| 20.24 | 1 | Forward navigation | Planned | — |
| 20.25 | 1 | Multiple desktop tabs | Planned | — |
| 20.26 | 1 | Multiple desktop windows | Planned | — |
| 20.27 | 1 | Command palette | Planned | — |

## 21. Templates

| ID | Phase | Requirement | Status | Evidence / scope |
|---|---:|---|---|---|
| 21.01 | 5 | Page templates | Planned | — |
| 21.02 | 5 | Database templates | Planned | — |
| 21.03 | 5 | Default database templates | Planned | — |
| 21.04 | 5 | Custom templates | Planned | — |
| 21.05 | 5 | Template duplication | Planned | — |
| 21.06 | 5 | Template editing | Planned | — |
| 21.07 | 5 | Recurring templates | Planned | — |
| 21.08 | 5 | Daily recurring templates | Planned | — |
| 21.09 | 5 | Weekly recurring templates | Planned | — |
| 21.10 | 5 | Monthly recurring templates | Planned | — |
| 21.11 | 5 | Annual recurring templates | Planned | — |
| 21.12 | 5 | Template gallery | Planned | — |
| 21.13 | 5 | Template previews | Planned | — |
| 21.14 | 5 | Template categories | Planned | — |
| 21.15 | 5 | Template search | Planned | — |
| 21.16 | 5 | Template sharing | Planned | — |
| 21.17 | 5 | Public template duplication | Planned | — |

## 22. Real-time collaboration

| ID | Phase | Requirement | Status | Evidence / scope |
|---|---:|---|---|---|
| 22.01 | 6 | Simultaneous document editing | Planned | — |
| 22.02 | 6 | Real-time content synchronization | Planned | — |
| 22.03 | 6 | Live user cursors | Planned | — |
| 22.04 | 6 | User presence indicators | Planned | — |
| 22.05 | 6 | Active editor avatars | Planned | — |
| 22.06 | 6 | Collaborative database editing | Planned | — |
| 22.07 | 6 | Conflict resolution | Planned | — |
| 22.08 | 6 | Page comments | Planned | — |
| 22.09 | 6 | Inline comments | Planned | — |
| 22.10 | 6 | Block comments | Planned | — |
| 22.11 | 6 | Comment threads | Planned | — |
| 22.12 | 6 | Comment replies | Planned | — |
| 22.13 | 6 | Comment reactions | Planned | — |
| 22.14 | 6 | Resolve comments | Planned | — |
| 22.15 | 6 | Reopen comments | Planned | — |
| 22.16 | 6 | Edit comments | Planned | — |
| 22.17 | 6 | Delete comments | Planned | — |
| 22.18 | 6 | User mentions | Planned | — |
| 22.19 | 6 | Page mentions | Planned | — |
| 22.20 | 6 | Suggested edits | Planned | — |
| 22.21 | 6 | Change tracking | Planned | — |
| 22.22 | 6 | Edit attribution | Planned | — |

## 23. Sharing and permissions

| ID | Phase | Requirement | Status | Evidence / scope |
|---|---:|---|---|---|
| 23.01 | 6 | Share by email | Planned | — |
| 23.02 | 6 | Share by link | Planned | — |
| 23.03 | 6 | Invite workspace members | Planned | — |
| 23.04 | 6 | Invite guests | Planned | — |
| 23.05 | 6 | Remove guests | Planned | — |
| 23.06 | 6 | Public page sharing | Planned | — |
| 23.07 | 6 | Private page sharing | Planned | — |
| 23.08 | 6 | Full-access permission | Planned | — |
| 23.09 | 6 | Edit permission | Planned | — |
| 23.10 | 6 | Edit-content-only permission | Planned | — |
| 23.11 | 6 | Comment permission | Planned | — |
| 23.12 | 6 | View-only permission | Planned | — |
| 23.13 | 6 | Restricted member accounts | Planned | — |
| 23.14 | 6 | User groups | Planned | — |
| 23.15 | 6 | Group-based permissions | Planned | — |
| 23.16 | 6 | Inherited permissions | Planned | — |
| 23.17 | 6 | Teamspace permissions | Planned | — |
| 23.18 | 6 | Page-level permissions | Planned | — |
| 23.19 | 6 | Database record permissions | Planned | — |
| 23.20 | 6 | Database column permissions | Planned | — |
| 23.21 | 6 | Public link expiration | Planned | — |
| 23.22 | 6 | Disable public sharing | Planned | — |
| 23.23 | 6 | Restrict page duplication | Planned | — |
| 23.24 | 6 | Restrict content exports | Planned | — |
| 23.25 | 6 | Ownership transfer | Planned | — |

## 24. Notifications and reminders

| ID | Phase | Requirement | Status | Evidence / scope |
|---|---:|---|---|---|
| 24.01 | 5 | In-app notification inbox | Planned | — |
| 24.02 | 5 | Push notifications | Planned | — |
| 24.03 | 5 | Email notifications | Planned | — |
| 24.04 | 5 | Comment notifications | Planned | — |
| 24.05 | 5 | Mention notifications | Planned | — |
| 24.06 | 5 | Task assignment notifications | Planned | — |
| 24.07 | 5 | Reminder notifications | Planned | — |
| 24.08 | 5 | Page update notifications | Planned | — |
| 24.09 | 5 | Notification preferences | Planned | — |
| 24.10 | 5 | Mark as read | Planned | — |
| 24.11 | 5 | Mark as unread | Planned | — |
| 24.12 | 5 | Archive notifications | Planned | — |
| 24.13 | 5 | Notification subscriptions | Planned | — |
| 24.14 | 5 | Follow pages | Planned | — |
| 24.15 | 5 | Unfollow pages | Planned | — |
| 24.16 | 5 | Date-based reminders | Planned | — |
| 24.17 | 5 | Time-based reminders | Planned | — |

## 25. Version history and recovery

| ID | Phase | Requirement | Status | Evidence / scope |
|---|---:|---|---|---|
| 25.01 | 6 | Automatic version snapshots | Planned | — |
| 25.02 | 6 | Version history timeline | Planned | — |
| 25.03 | 6 | Previous version preview | Planned | — |
| 25.04 | 6 | Version restoration | Planned | — |
| 25.05 | 6 | Version timestamps | Planned | — |
| 25.06 | 6 | Editor attribution | Planned | — |
| 25.07 | 6 | Deleted page recovery | Planned | — |
| 25.08 | 6 | Deleted block recovery | Planned | — |
| 25.09 | 6 | Workspace backups | Planned | — |
| 25.10 | 6 | Plan-based history retention | Planned | — |

## 26. Forms

| ID | Phase | Requirement | Status | Evidence / scope |
|---|---:|---|---|---|
| 26.01 | 7 | Form builder | Planned | — |
| 26.02 | 7 | Database-connected forms | Planned | — |
| 26.03 | 7 | Public forms | Planned | — |
| 26.04 | 7 | Private forms | Planned | — |
| 26.05 | 7 | Form titles | Planned | — |
| 26.06 | 7 | Form descriptions | Planned | — |
| 26.07 | 7 | Short-text questions | Planned | — |
| 26.08 | 7 | Long-text questions | Planned | — |
| 26.09 | 7 | Number questions | Planned | — |
| 26.10 | 7 | Multiple-choice questions | Planned | — |
| 26.11 | 7 | Multi-select questions | Planned | — |
| 26.12 | 7 | Checkbox questions | Planned | — |
| 26.13 | 7 | Date questions | Planned | — |
| 26.14 | 7 | Email questions | Planned | — |
| 26.15 | 7 | Phone number questions | Planned | — |
| 26.16 | 7 | File upload questions | Planned | — |
| 26.17 | 7 | Required questions | Planned | — |
| 26.18 | 7 | Optional questions | Planned | — |
| 26.19 | 7 | Conditional question logic | Planned | — |
| 26.20 | 7 | Anonymous responses | Planned | — |
| 26.21 | 7 | Identified responses | Planned | — |
| 26.22 | 7 | Custom confirmation messages | Planned | — |
| 26.23 | 7 | Form branding | Planned | — |
| 26.24 | 7 | Remove platform branding | Planned | — |
| 26.25 | 7 | Form previews | Planned | — |
| 26.26 | 7 | Form sharing links | Planned | — |
| 26.27 | 7 | Response storage | Planned | — |
| 26.28 | 7 | Response analytics | Planned | — |
| 26.29 | 7 | Form closure | Planned | — |
| 26.30 | 7 | Form duplication | Planned | — |

## 27. Buttons

| ID | Phase | Requirement | Status | Evidence / scope |
|---|---:|---|---|---|
| 27.01 | 7 | Custom button creation | Planned | — |
| 27.02 | 7 | Button labels | Planned | — |
| 27.03 | 7 | Button icons | Planned | — |
| 27.04 | 7 | Database button properties | Planned | — |
| 27.05 | 7 | Page button blocks | Planned | — |
| 27.06 | 7 | Insert predefined blocks | Planned | — |
| 27.07 | 7 | Create database entries | Planned | — |
| 27.08 | 7 | Edit database entries | Planned | — |
| 27.09 | 7 | Update properties | Planned | — |
| 27.10 | 7 | Open pages | Planned | — |
| 27.11 | 7 | Open external URLs | Planned | — |
| 27.12 | 7 | Open forms | Planned | — |
| 27.13 | 7 | Send notifications | Planned | — |
| 27.14 | 7 | Confirmation dialogs | Planned | — |
| 27.15 | 7 | Multi-action buttons | Planned | — |
| 27.16 | 7 | Button variables | Planned | — |
| 27.17 | 7 | Formula-based button actions | Planned | — |

## 28. Database automations

| ID | Phase | Requirement | Status | Evidence / scope |
|---|---:|---|---|---|
| 28.01 | 7 | Automation builder | Planned | — |
| 28.02 | 7 | Page-created triggers | Planned | — |
| 28.03 | 7 | Property-edited triggers | Planned | — |
| 28.04 | 7 | Scheduled triggers | Planned | — |
| 28.05 | 7 | Button triggers | Planned | — |
| 28.06 | 7 | Conditional execution | Planned | — |
| 28.07 | 7 | Multiple triggers | Planned | — |
| 28.08 | 7 | Multiple actions | Planned | — |
| 28.09 | 7 | Create pages automatically | Planned | — |
| 28.10 | 7 | Edit pages automatically | Planned | — |
| 28.11 | 7 | Update properties automatically | Planned | — |
| 28.12 | 7 | Define automation variables | Planned | — |
| 28.13 | 7 | Formula-based actions | Planned | — |
| 28.14 | 7 | Send email | Planned | — |
| 28.15 | 7 | Send in-app notifications | Planned | — |
| 28.16 | 7 | Send Slack notifications | Planned | — |
| 28.17 | 7 | Webhook actions | Planned | — |
| 28.18 | 7 | Recurring automation | Planned | — |
| 28.19 | 7 | Automation enable/disable controls | Planned | — |
| 28.20 | 7 | Automation editing | Planned | — |
| 28.21 | 7 | Automation deletion | Planned | — |
| 28.22 | 7 | Automation error handling | Planned | — |

## 29. AI writing assistant

| ID | Phase | Requirement | Status | Evidence / scope |
|---|---:|---|---|---|
| 29.01 | 8 | Generate text | Planned | — |
| 29.02 | 8 | Continue writing | Planned | — |
| 29.03 | 8 | Brainstorm ideas | Planned | — |
| 29.04 | 8 | Generate outlines | Planned | — |
| 29.05 | 8 | Generate blog posts | Planned | — |
| 29.06 | 8 | Generate emails | Planned | — |
| 29.07 | 8 | Generate reports | Planned | — |
| 29.08 | 8 | Generate meeting agendas | Planned | — |
| 29.09 | 8 | Generate social media posts | Planned | — |
| 29.10 | 8 | Summarize documents | Planned | — |
| 29.11 | 8 | Summarize selected text | Planned | — |
| 29.12 | 8 | Rewrite content | Planned | — |
| 29.13 | 8 | Improve writing | Planned | — |
| 29.14 | 8 | Correct spelling | Planned | — |
| 29.15 | 8 | Correct grammar | Planned | — |
| 29.16 | 8 | Simplify language | Planned | — |
| 29.17 | 8 | Shorten text | Planned | — |
| 29.18 | 8 | Expand text | Planned | — |
| 29.19 | 8 | Change writing tone | Planned | — |
| 29.20 | 8 | Translate text | Planned | — |
| 29.21 | 8 | Translate entire pages | Planned | — |
| 29.22 | 8 | Extract action items | Planned | — |
| 29.23 | 8 | Extract key information | Planned | — |
| 29.24 | 8 | Explain selected content | Planned | — |
| 29.25 | 8 | Custom AI prompts | Planned | — |
| 29.26 | 8 | Insert AI-generated content | Planned | — |
| 29.27 | 8 | Replace selected content | Planned | — |
| 29.28 | 8 | AI image generation | Planned | — |
| 29.29 | 8 | AI image editing | Planned | — |

## 30. AI assistant and enterprise search

| ID | Phase | Requirement | Status | Evidence / scope |
|---|---:|---|---|---|
| 30.01 | 8 | Conversational AI assistant | Planned | — |
| 30.02 | 8 | Workspace-aware conversations | Planned | — |
| 30.03 | 8 | Page-aware conversations | Planned | — |
| 30.04 | 8 | Database-aware conversations | Planned | — |
| 30.05 | 8 | Chat history | Planned | — |
| 30.06 | 8 | Resume conversations | Planned | — |
| 30.07 | 8 | AI model selection | Planned | — |
| 30.08 | 8 | Custom AI instructions | Planned | — |
| 30.09 | 8 | AI memory | Planned | — |
| 30.10 | 8 | Personalized responses | Planned | — |
| 30.11 | 8 | Semantic search | Planned | — |
| 30.12 | 8 | Natural-language search | Planned | — |
| 30.13 | 8 | Workspace question answering | Planned | — |
| 30.14 | 8 | Connected-app question answering | Planned | — |
| 30.15 | 8 | Source citations | Planned | — |
| 30.16 | 8 | Web search | Planned | — |
| 30.17 | 8 | Multi-source research | Planned | — |
| 30.18 | 8 | Research report generation | Planned | — |
| 30.19 | 8 | Permission-aware retrieval | Planned | — |
| 30.20 | 8 | AI-generated tables | Planned | — |
| 30.21 | 8 | AI-generated databases | Planned | — |

## 31. AI database features

| ID | Phase | Requirement | Status | Evidence / scope |
|---|---:|---|---|---|
| 31.01 | 8 | AI autofill | Planned | — |
| 31.02 | 8 | Automatic summaries | Planned | — |
| 31.03 | 8 | Automatic categorization | Planned | — |
| 31.04 | 8 | Automatic tagging | Planned | — |
| 31.05 | 8 | Information extraction | Planned | — |
| 31.06 | 8 | Custom AI property prompts | Planned | — |
| 31.07 | 8 | Automatic action-item generation | Planned | — |
| 31.08 | 8 | Automatic content classification | Planned | — |
| 31.09 | 8 | AI-generated descriptions | Planned | — |
| 31.10 | 8 | AI property regeneration | Planned | — |
| 31.11 | 8 | Bulk AI property generation | Planned | — |

## 32. AI meeting notes

| ID | Phase | Requirement | Status | Evidence / scope |
|---|---:|---|---|---|
| 32.01 | 8 | Meeting audio capture | Planned | — |
| 32.02 | 8 | Meeting transcription | Planned | — |
| 32.03 | 8 | Automatic meeting summaries | Planned | — |
| 32.04 | 8 | Action-item extraction | Planned | — |
| 32.05 | 8 | Decision extraction | Planned | — |
| 32.06 | 8 | Meeting note templates | Planned | — |
| 32.07 | 8 | Searchable transcripts | Planned | — |
| 32.08 | 8 | Meeting note sharing | Planned | — |
| 32.09 | 8 | Calendar-linked meeting notes | Planned | — |
| 32.10 | 8 | Recording consent controls | Planned | — |
| 32.11 | 8 | Transcript retention settings | Planned | — |

## 33. Personal AI agents

| ID | Phase | Requirement | Status | Evidence / scope |
|---|---:|---|---|---|
| 33.01 | 8 | Create pages through AI | Planned | — |
| 33.02 | 8 | Edit pages through AI | Planned | — |
| 33.03 | 8 | Organize workspace content | Planned | — |
| 33.04 | 8 | Create databases through AI | Planned | — |
| 33.05 | 8 | Modify database properties | Planned | — |
| 33.06 | 8 | Create database views | Planned | — |
| 33.07 | 8 | Populate database records | Planned | — |
| 33.08 | 8 | Update database records | Planned | — |
| 33.09 | 8 | Multi-step task execution | Planned | — |
| 33.10 | 8 | Workspace research | Planned | — |
| 33.11 | 8 | Persistent agent instructions | Planned | — |
| 33.12 | 8 | Agent tool access | Planned | — |
| 33.13 | 8 | Connected-app actions | Planned | — |
| 33.14 | 8 | Reusable agent skills | Planned | — |

## 34. Custom autonomous agents

| ID | Phase | Requirement | Status | Evidence / scope |
|---|---:|---|---|---|
| 34.01 | 8 | Custom agent creation | Planned | — |
| 34.02 | 8 | Agent naming | Planned | — |
| 34.03 | 8 | Agent icons | Planned | — |
| 34.04 | 8 | Agent instructions | Planned | — |
| 34.05 | 8 | Agent knowledge sources | Planned | — |
| 34.06 | 8 | Agent permissions | Planned | — |
| 34.07 | 8 | Scheduled agent execution | Planned | — |
| 34.08 | 8 | Event-triggered agent execution | Planned | — |
| 34.09 | 8 | Always-on workflows | Planned | — |
| 34.10 | 8 | Agent templates | Planned | — |
| 34.11 | 8 | Agent sharing | Planned | — |
| 34.12 | 8 | Agent duplication | Planned | — |
| 34.13 | 8 | Agent run history | Planned | — |
| 34.14 | 8 | Agent execution logs | Planned | — |
| 34.15 | 8 | Agent error handling | Planned | — |
| 34.16 | 8 | Agent usage monitoring | Planned | — |
| 34.17 | 8 | AI credit tracking | Planned | — |
| 34.18 | 8 | Agent MCP tools | Planned | — |
| 34.19 | 8 | External agent integration | Planned | — |
| 34.20 | 8 | Agent orchestration | Planned | — |
| 34.21 | 8 | Coding agent integration | Planned | — |

## 35. Website builder

| ID | Phase | Requirement | Status | Evidence / scope |
|---|---:|---|---|---|
| 35.01 | 9 | Publish pages as websites | Planned | — |
| 35.02 | 9 | Website hosting | Planned | — |
| 35.03 | 9 | Public website URLs | Planned | — |
| 35.04 | 9 | Custom subdomains | Planned | — |
| 35.05 | 9 | Custom domains | Planned | — |
| 35.06 | 9 | Multiple published websites | Planned | — |
| 35.07 | 9 | Website unpublishing | Planned | — |
| 35.08 | 9 | Publish nested pages | Planned | — |
| 35.09 | 9 | Automatic website updates | Planned | — |
| 35.10 | 9 | Website navigation | Planned | — |
| 35.11 | 9 | Navigation menus | Planned | — |
| 35.12 | 9 | Website breadcrumbs | Planned | — |
| 35.13 | 9 | Website search | Planned | — |
| 35.14 | 9 | Light website theme | Planned | — |
| 35.15 | 9 | Dark website theme | Planned | — |
| 35.16 | 9 | System-based website theme | Planned | — |
| 35.17 | 9 | Custom favicons | Planned | — |
| 35.18 | 9 | Website header customization | Planned | — |
| 35.19 | 9 | Website branding | Planned | — |
| 35.20 | 9 | Remove platform branding | Planned | — |
| 35.21 | 9 | SEO titles | Planned | — |
| 35.22 | 9 | SEO descriptions | Planned | — |
| 35.23 | 9 | Search engine indexing | Planned | — |
| 35.24 | 9 | Social sharing previews | Planned | — |
| 35.25 | 9 | Google Analytics integration | Planned | — |
| 35.26 | 9 | Website visitor analytics | Planned | — |
| 35.27 | 9 | Responsive website layouts | Planned | — |
| 35.28 | 9 | Allow visitors to duplicate pages | Planned | — |

## 36. Calendar system

| ID | Phase | Requirement | Status | Evidence / scope |
|---|---:|---|---|---|
| 36.01 | 5 | Daily calendar view | Planned | — |
| 36.02 | 5 | Weekly calendar view | Planned | — |
| 36.03 | 5 | Monthly calendar view | Planned | — |
| 36.04 | 5 | Multiple calendar support | Planned | — |
| 36.05 | 5 | External calendar synchronization | Planned | — |
| 36.06 | 5 | Google Calendar integration | Planned | — |
| 36.07 | 5 | Database calendar integration | Planned | — |
| 36.08 | 5 | Event creation | Planned | — |
| 36.09 | 5 | Event editing | Planned | — |
| 36.10 | 5 | Event deletion | Planned | — |
| 36.11 | 5 | Event duplication | Planned | — |
| 36.12 | 5 | Recurring events | Planned | — |
| 36.13 | 5 | All-day events | Planned | — |
| 36.14 | 5 | Event descriptions | Planned | — |
| 36.15 | 5 | Event locations | Planned | — |
| 36.16 | 5 | Event attendees | Planned | — |
| 36.17 | 5 | Event reminders | Planned | — |
| 36.18 | 5 | Event colours | Planned | — |
| 36.19 | 5 | Time zone support | Planned | — |
| 36.20 | 5 | Drag-and-drop scheduling | Planned | — |
| 36.21 | 5 | Event duration resizing | Planned | — |
| 36.22 | 5 | Calendar keyboard shortcuts | Planned | — |
| 36.23 | 5 | Calendar command menu | Planned | — |
| 36.24 | 5 | Video meeting links | Planned | — |
| 36.25 | 5 | Join video meetings | Planned | — |
| 36.26 | 5 | Availability sharing | Planned | — |
| 36.27 | 5 | Booking links | Planned | — |
| 36.28 | 5 | Appointment scheduling | Planned | — |
| 36.29 | 5 | Calendar conflict detection | Planned | — |
| 36.30 | 5 | Link events to documents | Planned | — |

## 37. External application connections

| ID | Phase | Requirement | Status | Evidence / scope |
|---|---:|---|---|---|
| 37.01 | 9 | Google Drive integration | Planned | — |
| 37.02 | 9 | Google Docs integration | Planned | — |
| 37.03 | 9 | Google Sheets integration | Planned | — |
| 37.04 | 9 | Google Calendar integration | Planned | — |
| 37.05 | 9 | Gmail integration | Planned | — |
| 37.06 | 9 | Slack integration | Planned | — |
| 37.07 | 9 | GitHub integration | Planned | — |
| 37.08 | 9 | GitLab integration | Planned | — |
| 37.09 | 9 | Jira integration | Planned | — |
| 37.10 | 9 | Asana integration | Planned | — |
| 37.11 | 9 | Trello integration | Planned | — |
| 37.12 | 9 | Linear integration | Planned | — |
| 37.13 | 9 | Figma integration | Planned | — |
| 37.14 | 9 | FigJam integration | Planned | — |
| 37.15 | 9 | Dropbox integration | Planned | — |
| 37.16 | 9 | OneDrive integration | Planned | — |
| 37.17 | 9 | SharePoint integration | Planned | — |
| 37.18 | 9 | Microsoft Teams integration | Planned | — |
| 37.19 | 9 | Salesforce integration | Planned | — |
| 37.20 | 9 | Zoom integration | Planned | — |
| 37.21 | 9 | Miro integration | Planned | — |
| 37.22 | 9 | Zapier integration | Planned | — |
| 37.23 | 9 | Make integration | Planned | — |
| 37.24 | 9 | External link previews | Planned | — |
| 37.25 | 9 | Authenticated link previews | Planned | — |
| 37.26 | 9 | OAuth connection management | Planned | — |
| 37.27 | 9 | Disconnect integrations | Planned | — |
| 37.28 | 9 | Synchronized external databases | Planned | — |
| 37.29 | 9 | AI connectors | Planned | — |

## 38. Embeds

| ID | Phase | Requirement | Status | Evidence / scope |
|---|---:|---|---|---|
| 38.01 | 9 | YouTube embeds | Planned | — |
| 38.02 | 9 | Vimeo embeds | Planned | — |
| 38.03 | 9 | Spotify embeds | Planned | — |
| 38.04 | 9 | SoundCloud embeds | Planned | — |
| 38.05 | 9 | Google Maps embeds | Planned | — |
| 38.06 | 9 | Google Drive embeds | Planned | — |
| 38.07 | 9 | Figma embeds | Planned | — |
| 38.08 | 9 | CodePen embeds | Planned | — |
| 38.09 | 9 | Loom embeds | Planned | — |
| 38.10 | 9 | Miro embeds | Planned | — |
| 38.11 | 9 | External website embeds | Planned | — |
| 38.12 | 9 | Generic URL embeds | Planned | — |
| 38.13 | 9 | Bookmark previews | Planned | — |
| 38.14 | 9 | Resizable embed containers | Planned | — |
| 38.15 | 9 | Embedded content authentication | Planned | — |

## 39. Import functionality

| ID | Phase | Requirement | Status | Evidence / scope |
|---|---:|---|---|---|
| 39.01 | 9 | Plain-text import | Planned | — |
| 39.02 | 9 | Markdown import | Planned | — |
| 39.03 | 9 | HTML import | Planned | — |
| 39.04 | 9 | CSV import | Planned | — |
| 39.05 | 9 | Microsoft Word import | Planned | — |
| 39.06 | 9 | PDF import | Planned | — |
| 39.07 | 9 | ZIP archive import | Planned | — |
| 39.08 | 9 | Evernote import | Planned | — |
| 39.09 | 9 | Trello import | Planned | — |
| 39.10 | 9 | Asana import | Planned | — |
| 39.11 | 9 | Confluence import | Planned | — |
| 39.12 | 9 | Google Docs import | Planned | — |
| 39.13 | 9 | Quip import | Planned | — |
| 39.14 | 9 | Workflowy import | Planned | — |
| 39.15 | 9 | Import nested documents | Planned | — |
| 39.16 | 9 | Import attachments | Planned | — |
| 39.17 | 9 | Import database records | Planned | — |
| 39.18 | 9 | Import progress tracking | Planned | — |
| 39.19 | 9 | Import error reporting | Planned | — |

## 40. Export functionality

| ID | Phase | Requirement | Status | Evidence / scope |
|---|---:|---|---|---|
| 40.01 | 9 | PDF export | Planned | — |
| 40.02 | 9 | HTML export | Planned | — |
| 40.03 | 9 | Markdown export | Planned | — |
| 40.04 | 9 | CSV export | Planned | — |
| 40.05 | 9 | Single-page export | Planned | — |
| 40.06 | 9 | Database export | Planned | — |
| 40.07 | 9 | Subpage export | Planned | — |
| 40.08 | 9 | Complete workspace export | Planned | — |
| 40.09 | 9 | Export with attachments | Planned | — |
| 40.10 | 9 | ZIP archive generation | Planned | — |
| 40.11 | 9 | Export page-size settings | Planned | — |
| 40.12 | 9 | Export scaling | Planned | — |
| 40.13 | 9 | Export permission controls | Planned | — |

## 41. Developer API

| ID | Phase | Requirement | Status | Evidence / scope |
|---|---:|---|---|---|
| 41.01 | 9 | REST API | Planned | — |
| 41.02 | 9 | API authentication | Planned | — |
| 41.03 | 9 | Integration access tokens | Planned | — |
| 41.04 | 9 | OAuth authorization | Planned | — |
| 41.05 | 9 | Public integrations | Planned | — |
| 41.06 | 9 | Private integrations | Planned | — |
| 41.07 | 9 | Create pages through API | Planned | — |
| 41.08 | 9 | Retrieve pages through API | Planned | — |
| 41.09 | 9 | Update pages through API | Planned | — |
| 41.10 | 9 | Archive pages through API | Planned | — |
| 41.11 | 9 | Retrieve blocks | Planned | — |
| 41.12 | 9 | Create blocks | Planned | — |
| 41.13 | 9 | Update blocks | Planned | — |
| 41.14 | 9 | Delete blocks | Planned | — |
| 41.15 | 9 | Database management API | Planned | — |
| 41.16 | 9 | Data source API | Planned | — |
| 41.17 | 9 | Database query API | Planned | — |
| 41.18 | 9 | User API | Planned | — |
| 41.19 | 9 | Comment API | Planned | — |
| 41.20 | 9 | File upload API | Planned | — |
| 41.21 | 9 | Search API | Planned | — |
| 41.22 | 9 | Webhooks | Planned | — |
| 41.23 | 9 | Webhook event subscriptions | Planned | — |
| 41.24 | 9 | Pagination | Planned | — |
| 41.25 | 9 | API rate limiting | Planned | — |
| 41.26 | 9 | API versioning | Planned | — |
| 41.27 | 9 | API documentation | Planned | — |
| 41.28 | 9 | Developer integration settings | Planned | — |
| 41.29 | 9 | Model Context Protocol (MCP) server | Planned | — |
| 41.30 | 9 | MCP authentication | Planned | — |
| 41.31 | 9 | MCP tool permissions | Planned | — |

## 42. User interface customization

| ID | Phase | Requirement | Status | Evidence / scope |
|---|---:|---|---|---|
| 42.01 | 9 | Light mode | Planned | — |
| 42.02 | 9 | Dark mode | Planned | — |
| 42.03 | 9 | Follow system theme | Planned | — |
| 42.04 | 1 | Responsive layout | Planned | — |
| 42.05 | 9 | Resizable sidebar | Planned | — |
| 42.06 | 9 | Collapsible sidebar | Planned | — |
| 42.07 | 9 | Page font customization | Planned | — |
| 42.08 | 9 | Page width customization | Planned | — |
| 42.09 | 9 | Compact text mode | Planned | — |
| 42.10 | 9 | Custom page icons | Planned | — |
| 42.11 | 9 | Custom workspace icons | Planned | — |
| 42.12 | 9 | Custom emoji | Planned | — |
| 42.13 | 9 | Custom page covers | Planned | — |
| 42.14 | 1 | Keyboard navigation | Planned | — |
| 42.15 | 1 | Accessible interface controls | Planned | — |
| 42.16 | 9 | Screen reader support | Planned | — |
| 42.17 | 9 | Multilingual interface | Planned | — |
| 42.18 | 9 | Contextual menus | Planned | — |
| 42.19 | 9 | Tooltips | Planned | — |
| 42.20 | 1 | Loading indicators | Planned | — |
| 42.21 | 1 | Empty states | Planned | — |
| 42.22 | 1 | Error states | Planned | — |

## 43. Cross-platform support

| ID | Phase | Requirement | Status | Evidence / scope |
|---|---:|---|---|---|
| 43.01 | 9 | Web application | Tested | seven Django HTTP integration tests |
| 43.02 | 9 | Windows desktop application | Planned | — |
| 43.03 | 9 | macOS desktop application | Planned | — |
| 43.04 | 9 | Android application | Planned | — |
| 43.05 | 9 | iOS application | Planned | — |
| 43.06 | 9 | Tablet optimization | Planned | — |
| 43.07 | 9 | Cross-device synchronization | Planned | — |
| 43.08 | 9 | Desktop notifications | Planned | — |
| 43.09 | 9 | Mobile notifications | Planned | — |
| 43.10 | 9 | Mobile home-screen widgets | Planned | — |
| 43.11 | 9 | Quick note capture | Planned | — |
| 43.12 | 9 | Mobile share extension | Planned | — |
| 43.13 | 9 | Mobile camera uploads | Planned | — |
| 43.14 | 9 | Touch-friendly editing | Planned | — |
| 43.15 | 9 | Desktop keyboard shortcuts | Planned | — |
| 43.16 | 9 | Desktop tabs | Planned | — |
| 43.17 | 9 | Deep links | Planned | — |
| 43.18 | 9 | Native file handling | Planned | — |

## 44. Offline functionality

| ID | Phase | Requirement | Status | Evidence / scope |
|---|---:|---|---|---|
| 44.01 | 9 | Offline page downloading | Planned | — |
| 44.02 | 9 | Offline page viewing | Planned | — |
| 44.03 | 9 | Offline text editing | Planned | — |
| 44.04 | 9 | Offline content creation | Planned | — |
| 44.05 | 9 | Local content storage | Planned | — |
| 44.06 | 9 | Offline availability indicators | Planned | — |
| 44.07 | 9 | Automatic synchronization after reconnection | Planned | — |
| 44.08 | 9 | Offline edit conflict resolution | Planned | — |
| 44.09 | 9 | Automatic favourite-page downloading | Planned | — |
| 44.10 | 9 | Automatic recent-page downloading | Planned | — |
| 44.11 | 9 | Manage downloaded pages | Planned | — |
| 44.12 | 9 | Remove offline downloads | Planned | — |

## 45. Web clipper

| ID | Phase | Requirement | Status | Evidence / scope |
|---|---:|---|---|---|
| 45.01 | 9 | Browser extension | Planned | — |
| 45.02 | 9 | Save webpages | Planned | — |
| 45.03 | 9 | Save article content | Planned | — |
| 45.04 | 9 | Save webpage URLs | Planned | — |
| 45.05 | 9 | Save webpage titles | Planned | — |
| 45.06 | 9 | Save webpage metadata | Planned | — |
| 45.07 | 9 | Choose destination page | Planned | — |
| 45.08 | 9 | Choose destination database | Planned | — |
| 45.09 | 9 | Mobile web clipping | Planned | — |
| 45.10 | 9 | Quick capture from external applications | Planned | — |

## 46. Organization administration

| ID | Phase | Requirement | Status | Evidence / scope |
|---|---:|---|---|---|
| 46.01 | 10 | Organization management | Planned | — |
| 46.02 | 10 | Multiple workspace administration | Planned | — |
| 46.03 | 10 | Workspace owner role | Planned | — |
| 46.04 | 10 | Workspace administrator role | Planned | — |
| 46.05 | 10 | Member role | Planned | — |
| 46.06 | 10 | Guest role | Planned | — |
| 46.07 | 10 | Restricted member role | Planned | — |
| 46.08 | 10 | Custom user groups | Planned | — |
| 46.09 | 10 | Centralized member management | Planned | — |
| 46.10 | 10 | Centralized guest management | Planned | — |
| 46.11 | 10 | Teamspace administration | Planned | — |
| 46.12 | 10 | Workspace analytics | Planned | — |
| 46.13 | 10 | Content analytics | Planned | — |
| 46.14 | 10 | User activity analytics | Planned | — |
| 46.15 | 10 | Workspace domain management | Planned | — |
| 46.16 | 10 | Verified domains | Planned | — |
| 46.17 | 10 | Domain-based access controls | Planned | — |
| 46.18 | 10 | Managed workspace discovery | Planned | — |
| 46.19 | 10 | Content ownership reassignment | Planned | — |
| 46.20 | 10 | Member provisioning | Planned | — |
| 46.21 | 10 | Member deprovisioning | Planned | — |

## 47. Security

| ID | Phase | Requirement | Status | Evidence / scope |
|---|---:|---|---|---|
| 47.01 | 1 | Encryption in transit | Planned | — |
| 47.02 | 10 | Encryption at rest | Planned | — |
| 47.03 | 1 | Secure password storage | Planned | — |
| 47.04 | 10 | Role-based access control | Planned | — |
| 47.05 | 10 | Resource-level authorization | Planned | — |
| 47.06 | 10 | Multi-factor authentication enforcement | Planned | — |
| 47.07 | 10 | SAML single sign-on | Planned | — |
| 47.08 | 10 | SCIM provisioning | Planned | — |
| 47.09 | 10 | Session revocation | Planned | — |
| 47.10 | 10 | Device management | Planned | — |
| 47.11 | 10 | IP address restrictions | Planned | — |
| 47.12 | 10 | Network access controls | Planned | — |
| 47.13 | 10 | Integration allowlists | Planned | — |
| 47.14 | 10 | Public sharing restrictions | Planned | — |
| 47.15 | 10 | Guest invitation restrictions | Planned | — |
| 47.16 | 10 | Export restrictions | Planned | — |
| 47.17 | 10 | Audit logs | Planned | — |
| 47.18 | 10 | Security event monitoring | Planned | — |
| 47.19 | 10 | Data loss prevention integrations | Planned | — |
| 47.20 | 10 | Customer-managed encryption keys | Planned | — |
| 47.21 | 10 | Secure file access | Planned | — |
| 47.22 | 1 | Tenant data isolation | Planned | — |
| 47.23 | 10 | Data residency controls | Planned | — |
| 47.24 | 10 | Data retention policies | Planned | — |
| 47.25 | 10 | Legal hold | Planned | — |
| 47.26 | 10 | Electronic discovery integrations | Planned | — |
| 47.27 | 10 | AI data privacy controls | Planned | — |
| 47.28 | 10 | AI training exclusion policies | Planned | — |

## 48. Compliance and governance

| ID | Phase | Requirement | Status | Evidence / scope |
|---|---:|---|---|---|
| 48.01 | 10 | GDPR compliance capabilities | Planned | — |
| 48.02 | 10 | CCPA compliance capabilities | Planned | — |
| 48.03 | 10 | HIPAA-related controls | Planned | — |
| 48.04 | 10 | SOC 2 security controls | Planned | — |
| 48.05 | 10 | ISO 27001 security controls | Planned | — |
| 48.06 | 10 | Privacy settings | Planned | — |
| 48.07 | 10 | Data access requests | Planned | — |
| 48.08 | 10 | Data deletion requests | Planned | — |
| 48.09 | 10 | Organizational retention policies | Planned | — |
| 48.10 | 10 | Compliance reporting | Planned | — |
| 48.11 | 10 | Security audit exports | Planned | — |
| 48.12 | 10 | AI data retention controls | Planned | — |

## 49. Subscription and billing

| ID | Phase | Requirement | Status | Evidence / scope |
|---|---:|---|---|---|
| 49.01 | 10 | Free plan | Planned | — |
| 49.02 | 10 | Plus-equivalent plan | Planned | — |
| 49.03 | 10 | Business-equivalent plan | Planned | — |
| 49.04 | 10 | Enterprise-equivalent plan | Planned | — |
| 49.05 | 10 | Education plan | Planned | — |
| 49.06 | 10 | Monthly subscriptions | Planned | — |
| 49.07 | 10 | Annual subscriptions | Planned | — |
| 49.08 | 10 | Free trials | Planned | — |
| 49.09 | 10 | Plan upgrades | Planned | — |
| 49.10 | 10 | Plan downgrades | Planned | — |
| 49.11 | 10 | Subscription cancellation | Planned | — |
| 49.12 | 10 | Automatic renewal | Planned | — |
| 49.13 | 10 | Seat-based billing | Planned | — |
| 49.14 | 10 | Payment method management | Planned | — |
| 49.15 | 10 | Invoice generation | Planned | — |
| 49.16 | 10 | Billing history | Planned | — |
| 49.17 | 10 | Tax calculations | Planned | — |
| 49.18 | 10 | Discount codes | Planned | — |
| 49.19 | 10 | Student eligibility verification | Planned | — |
| 49.20 | 10 | Feature entitlement management | Planned | — |
| 49.21 | 10 | Storage quota management | Planned | — |
| 49.22 | 10 | Upload limit management | Planned | — |
| 49.23 | 10 | Guest limit management | Planned | — |
| 49.24 | 10 | Version history limits | Planned | — |
| 49.25 | 10 | AI credit management | Planned | — |
| 49.26 | 10 | AI credit purchases | Planned | — |
| 49.27 | 10 | Usage-based billing | Planned | — |
| 49.28 | 10 | Usage monitoring | Planned | — |
| 49.29 | 10 | Premium add-ons | Planned | — |
| 49.30 | 10 | Custom domain billing | Planned | — |

## 50. Template marketplace

| ID | Phase | Requirement | Status | Evidence / scope |
|---|---:|---|---|---|
| 50.01 | 10 | Public marketplace | Planned | — |
| 50.02 | 10 | Free templates | Planned | — |
| 50.03 | 10 | Paid templates | Planned | — |
| 50.04 | 10 | Creator profiles | Planned | — |
| 50.05 | 10 | Template publishing | Planned | — |
| 50.06 | 10 | Template submissions | Planned | — |
| 50.07 | 10 | Template approval | Planned | — |
| 50.08 | 10 | Template categories | Planned | — |
| 50.09 | 10 | Template discovery | Planned | — |
| 50.10 | 10 | Template search | Planned | — |
| 50.11 | 10 | Template screenshots | Planned | — |
| 50.12 | 10 | Template descriptions | Planned | — |
| 50.13 | 10 | Template previews | Planned | — |
| 50.14 | 10 | Template purchases | Planned | — |
| 50.15 | 10 | Payment processing | Planned | — |
| 50.16 | 10 | Creator payouts | Planned | — |
| 50.17 | 10 | Purchase history | Planned | — |
| 50.18 | 10 | Template duplication | Planned | — |
| 50.19 | 10 | Template access protection | Planned | — |
| 50.20 | 10 | Marketplace moderation | Planned | — |
| 50.21 | 10 | Template reporting | Planned | — |
| 50.22 | 10 | Creator analytics | Planned | — |

## 51. Backend architecture

| ID | Phase | Requirement | Status | Evidence / scope |
|---|---:|---|---|---|
| 51.01 | 1 | User management service | Planned | — |
| 51.02 | 1 | Authentication service | Planned | — |
| 51.03 | 1 | Workspace management service | Planned | — |
| 51.04 | 1 | Page management service | Planned | — |
| 51.05 | 1 | Block management service | Planned | — |
| 51.06 | 3 | Database management service | Planned | — |
| 51.07 | 4 | Formula execution engine | Planned | — |
| 51.08 | 1 | File storage service | Planned | — |
| 51.09 | 1 | Search indexing service | Planned | — |
| 51.10 | 5 | Notification service | Planned | — |
| 51.11 | 6 | Real-time collaboration server | Planned | — |
| 51.12 | 6 | WebSocket connections | Planned | — |
| 51.13 | 6 | CRDT or operational transformation | Planned | — |
| 51.14 | 6 | Version control service | Planned | — |
| 51.15 | 5 | Background job processing | Planned | — |
| 51.16 | 5 | Task queues | Planned | — |
| 51.17 | 7 | Automation execution engine | Planned | — |
| 51.18 | 7 | Scheduled job execution | Planned | — |
| 51.19 | 5 | Email delivery service | Planned | — |
| 51.20 | 1 | API gateway | Planned | — |
| 51.21 | 1 | Caching | Planned | — |
| 51.22 | 1 | Database indexing | Planned | — |
| 51.23 | 1 | Database transactions | Planned | — |
| 51.24 | 1 | Object storage | Planned | — |
| 51.25 | 2 | Content delivery network | Planned | — |
| 51.26 | 1 | Rate limiting | Planned | — |
| 51.27 | 1 | Automatic backups | Planned | — |
| 51.28 | 1 | Disaster recovery | Planned | — |
| 51.29 | 1 | Error logging | Planned | — |
| 51.30 | 1 | Performance monitoring | Planned | — |
| 51.31 | 1 | Server health monitoring | Planned | — |
| 51.32 | 1 | Horizontal scaling | Planned | — |
| 51.33 | 8 | AI model gateway | Planned | — |
| 51.34 | 8 | Vector database | Planned | — |
| 51.35 | 8 | Embedding generation | Planned | — |
| 51.36 | 8 | Retrieval-augmented generation (RAG) | Planned | — |
| 51.37 | 8 | AI agent execution environment | Planned | — |
| 51.38 | 8 | Secure tool execution | Planned | — |
| 51.39 | 10 | Payment processing service | Planned | — |
| 51.40 | 10 | Subscription entitlement service | Planned | — |
