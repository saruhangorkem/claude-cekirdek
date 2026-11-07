# Context Usage Snapshot

Captured with `/context` on 2026-11-08 in the Claude desktop app (Code tab), at the start of a session in `claude_gelisim`.

**Model:** claude-opus-5-5
**Tokens:** 53.9k / 1m (5%)

## Estimated usage by category

| Category | Tokens | Percentage |
|----------|--------|------------|
| System prompt | 10.6k | 1.1% |
| System tools | 17.6k | 1.8% |
| MCP tools | 17.2k | 1.7% |
| MCP server instructions | 1.1k | 0.1% |
| MCP tools (deferred) | 166.1k | 16.6% |
| System tools (deferred) | 23k | 2.3% |
| Custom agents | 206 | 0.0% |
| Memory files | 688 | 0.1% |
| Skills | 6.5k | 0.7% |
| Messages | 10 | 0.0% |
| Free space | 913.1k | 91.3% |
| Autocompact buffer | 33k | 3.3% |

## MCP tools

Server IDs in the original output map to these connectors:
- `1a59c906-…` → Claude Docs
- `7cc75c78-…` → Notion
- `c6ff2c6b-…` → Google Drive

| Tool | Server | Tokens |
|------|--------|--------|
| batch | Claude Docs | 154 |
| create | Claude Docs | 235 |
| delete | Claude Docs | 301 |
| export | Claude Docs | 456 |
| guide | Claude Docs | 193 |
| query | Claude Docs | 167 |
| read | Claude Docs | 295 |
| update | Claude Docs | 271 |
| notion-calendar-cancel-events | Notion | 754 |
| notion-calendar-create-events | Notion | 2.3k |
| notion-calendar-list-calendar-resources | Notion | 1.1k |
| notion-calendar-list-calendars | Notion | 581 |
| notion-calendar-list-contacts | Notion | 539 |
| notion-calendar-list-coworkers-events | Notion | 652 |
| notion-calendar-list-events | Notion | 643 |
| notion-calendar-update-events | Notion | 3k |
| notion-complete-mcp-setup | Notion | 510 |
| notion-convert-page-to-skill | Notion | 566 |
| notion-convert-to-meetings-database | Notion | 685 |
| notion-create-attachment | Notion | 1.7k |
| notion-create-comment | Notion | 4.2k |
| notion-create-database | Notion | 1.9k |
| notion-create-file-upload | Notion | 928 |
| notion-create-folder | Notion | 771 |
| notion-create-meeting-note | Notion | 1.5k |
| notion-create-pages | Notion | 3.9k |
| notion-create-suggested-edit | Notion | 891 |
| notion-create-view | Notion | 2.1k |
| notion-delete-comment | Notion | 595 |
| notion-delete-databases | Notion | 866 |
| notion-delete-pages | Notion | 815 |
| notion-download-attachment | Notion | 839 |
| notion-download-skill | Notion | 538 |
| notion-duplicate-page | Notion | 617 |
| notion-fetch | Notion | 1.7k |
| notion-get-async-task | Notion | 703 |
| notion-get-comments | Notion | 1.4k |
| notion-get-enabled-skills | Notion | 521 |
| notion-get-file-download-urls | Notion | 757 |
| notion-get-groups | Notion | 750 |
| notion-get-self | Notion | 491 |
| notion-get-session-status | Notion | 613 |
| notion-get-setup-guide | Notion | 497 |
| notion-get-sidebar-tabs | Notion | 557 |
| notion-get-suggested-edit | Notion | 589 |
| notion-get-teams | Notion | 614 |
| notion-get-tool-access | Notion | 1.1k |
| notion-get-users | Notion | 855 |
| notion-get-version-changes | Notion | 1.3k |
| notion-link-meeting-note-to-calendar-event | Notion | 858 |
| notion-list-favorite-pages | Notion | 551 |
| notion-list-page-backlinks | Notion | 807 |
| notion-list-private-pages | Notion | 595 |
| notion-list-recent-pages | Notion | 629 |
| notion-list-session-events | Notion | 777 |
| notion-list-shared-pages | Notion | 592 |
| notion-memory-search | Notion | 663 |
| notion-move-pages | Notion | 1.2k |
| notion-query-data-sources | Notion | 11k |
| notion-query-meeting-notes | Notion | 5.7k |
| notion-query-multiple-data-sources | Notion | 1.6k |
| notion-query-sessions | Notion | 2.3k |
| notion-read-session-event | Notion | 664 |
| notion-resolve-suggested-edit | Notion | 651 |
| notion-restore-pages | Notion | 620 |
| notion-restore-version | Notion | 1.3k |
| notion-search | Notion | 3k |
| notion-search-agents | Notion | 833 |
| notion-search-sessions | Notion | 629 |
| notion-send-message-to-session | Notion | 649 |
| notion-set-comment-reaction | Notion | 614 |
| notion-set-discussion-resolved | Notion | 660 |
| notion-spawn-session | Notion | 613 |
| notion-stop-session | Notion | 604 |
| notion-update-comment | Notion | 706 |
| notion-update-data-source | Notion | 3.7k |
| notion-update-folder | Notion | 893 |
| notion-update-page | Notion | 4.4k |
| notion-update-page-favorites | Notion | 1.1k |
| notion-update-sidebar-tabs | Notion | 3.7k |
| notion-update-skill-settings | Notion | 1.1k |
| notion-update-view | Notion | 1.5k |
| notion-upload-skill | Notion | 1.3k |
| notion-view-version | Notion | 875 |
| notion-wait-session | Notion | 652 |
| add_comment_reply | Google Drive | 254 |
| copy_file | Google Drive | 548 |
| create_file | Google Drive | 1.2k |
| download_file_content | Google Drive | 462 |
| get_file_metadata | Google Drive | 599 |
| get_file_permissions | Google Drive | 136 |
| get_shared_drive_metadata | Google Drive | 194 |
| list_recent_files | Google Drive | 687 |
| list_shared_drives | Google Drive | 355 |
| read_file_content | Google Drive | 964 |
| request_access | Google Drive | 261 |
| resolve_comment_thread | Google Drive | 273 |
| search_files | Google Drive | 1.6k |
| share_file | Google Drive | 884 |
| trash_file | Google Drive | 157 |
| update_file | Google Drive | 1.4k |
| reconnect_session_connector | ccd_connectors | 330 |
| session_connectors_status | ccd_connectors | 461 |
| set_session_connector_enabled | ccd_connectors | 509 |
| change_directory | ccd_directory | 348 |
| request_directory | ccd_directory | 270 |
| clean_up_worktrees | ccd_host | 663 |
| discard_kept_worktree | ccd_host | 599 |
| get_storage_usage | ccd_host | 420 |
| open_in_editor | ccd_host | 625 |
| request_keep_awake | ccd_host | 637 |
| reveal_path | ccd_host | 340 |
| sync_with_base_branch | ccd_host | 1.2k |
| bind_pr | ccd_pr | 321 |
| get_status | ccd_pr | 248 |
| set_auto_merge | ccd_pr | 352 |
| set_monitor | ccd_pr | 479 |
| unbind_pr | ccd_pr | 194 |
| dismiss_task | ccd_session | 330 |
| hand_off_to_session | ccd_session | 352 |
| list_start_targets | ccd_session | 322 |
| mark_chapter | ccd_session | 438 |
| move_to_cloud | ccd_session | 854 |
| read_widget_context | ccd_session | 185 |
| start_session | ccd_session | 3.8k |
| archive_session | ccd_session_mgmt | 846 |
| clear_session | ccd_session_mgmt | 513 |
| delete_session | ccd_session_mgmt | 870 |
| detach_session | ccd_session_mgmt | 405 |
| export_transcript | ccd_session_mgmt | 437 |
| get_session | ccd_session_mgmt | 803 |
| get_usage | ccd_session_mgmt | 434 |
| list_events | ccd_session_mgmt | 378 |
| list_sessions | ccd_session_mgmt | 986 |
| search_session_transcripts | ccd_session_mgmt | 327 |
| send_message | ccd_session_mgmt | 524 |
| set_remote_control | ccd_session_mgmt | 461 |
| set_session_effort | ccd_session_mgmt | 369 |
| set_session_fast_mode | ccd_session_mgmt | 450 |
| set_session_model | ccd_session_mgmt | 479 |
| set_session_output_style | ccd_session_mgmt | 574 |
| set_session_permission_mode | ccd_session_mgmt | 515 |
| set_session_title | ccd_session_mgmt | 431 |
| stop_session | ccd_session_mgmt | 411 |
| unarchive_session | ccd_session_mgmt | 431 |
| get_settings | ccd_settings | 324 |
| set_setting | ccd_settings | 667 |
| create_group | ccd_sidebar | 200 |
| create_section | ccd_sidebar | 239 |
| delete_group | ccd_sidebar | 208 |
| delete_section | ccd_sidebar | 200 |
| list_groups | ccd_sidebar | 217 |
| list_sections | ccd_sidebar | 274 |
| mark_completed | ccd_sidebar | 247 |
| move_sessions | ccd_sidebar | 462 |
| rename_group | ccd_sidebar | 197 |
| rename_section | ccd_sidebar | 193 |
| set_pinned | ccd_sidebar | 218 |
| set_unread | ccd_sidebar | 206 |
| set_view | ccd_sidebar | 774 |
| update_plan | ccd_turn | 1.1k |
| wrap_up | ccd_turn | 1.8k |
| close_pane | ccd_view | 187 |
| get_layout | ccd_view | 229 |
| set_transcript_view | ccd_view | 568 |
| show_pane | ccd_view | 914 |
| close_split | ccd_window | 226 |
| get_window_layout | ccd_window | 190 |
| open_session_in | ccd_window | 616 |
| set_sidebar_collapsed | ccd_window | 232 |
| browser_batch | Claude_Browser | 860 |
| computer | Claude_Browser | 2k |
| find | Claude_Browser | 262 |
| form_input | Claude_Browser | 389 |
| get_page_text | Claude_Browser | 190 |
| javascript_tool | Claude_Browser | 370 |
| navigate | Claude_Browser | 321 |
| preview_list | Claude_Browser | 96 |
| preview_logs | Claude_Browser | 309 |
| preview_start | Claude_Browser | 705 |
| preview_stop | Claude_Browser | 108 |
| read_console_messages | Claude_Browser | 236 |
| read_network_requests | Claude_Browser | 271 |
| read_page | Claude_Browser | 434 |
| resize_window | Claude_Browser | 638 |
| tabs_close | Claude_Browser | 131 |
| tabs_context | Claude_Browser | 262 |
| tabs_create | Claude_Browser | 221 |
| tabs_select | Claude_Browser | 164 |
| build | Claude_Code_iOS_Simulator | 809 |
| control | Claude_Code_iOS_Simulator | 2.5k |
| browser_batch | claude-in-chrome | 714 |
| computer | claude-in-chrome | 2.3k |
| file_upload | claude-in-chrome | 648 |
| find | claude-in-chrome | 358 |
| form_input | claude-in-chrome | 417 |
| get_page_text | claude-in-chrome | 232 |
| gif_creator | claude-in-chrome | 943 |
| javascript_tool | claude-in-chrome | 447 |
| list_connected_browsers | claude-in-chrome | 235 |
| navigate | claude-in-chrome | 599 |
| read_console_messages | claude-in-chrome | 601 |
| read_network_requests | claude-in-chrome | 517 |
| read_page | claude-in-chrome | 584 |
| resize_window | claude-in-chrome | 277 |
| select_browser | claude-in-chrome | 176 |
| switch_browser | claude-in-chrome | 206 |
| tabs_close_mcp | claude-in-chrome | 238 |
| tabs_context_mcp | claude-in-chrome | 313 |
| tabs_create_mcp | claude-in-chrome | 223 |
| upload_image | claude-in-chrome | 697 |
| list_connectors | mcp-registry | 196 |
| search_mcp_registry | mcp-registry | 396 |
| suggest_connectors | mcp-registry | 539 |
| create_scheduled_task | scheduled-tasks | 1.5k |
| delete_scheduled_task | scheduled-tasks | 235 |
| list_scheduled_tasks | scheduled-tasks | 373 |
| list_task_runs | scheduled-tasks | 360 |
| run_scheduled_task | scheduled-tasks | 399 |
| update_scheduled_task | scheduled-tasks | 947 |
| list_terminal_tabs | terminal | 143 |
| open_terminal_tab | terminal | 432 |
| read_terminal | terminal | 407 |
| run_in_terminal | terminal | 2k |
| stop_terminal_tab | terminal | 473 |
| read_me | visualize | 390 |
| show_widget | visualize | 1.1k |

## Custom agents

| Agent Type | Source | Tokens |
|------------|--------|--------|
| arastirmaci | Project | 40 |
| hafif-isci | Project | 53 |
| kod-inceleyici | Project | 41 |
| kod-yazici | Project | 39 |
| mimar | Project | 33 |

## Memory files

| Type | Path | Tokens |
|------|------|--------|
| Project | .claude/rules/cekirdek.md | 688 |

## Skills

| Skill | Source | Tokens |
|-------|--------|--------|
| impeccable | User | ~200 |
| commit-commands:clean_gone | Plugin (commit-commands) | ~60 |
| commit-commands:commit-push-pr | Plugin (commit-commands) | ~20 |
| commit-commands:commit | Plugin (commit-commands) | < 20 |
| claude-md-management:revise-claude-md | Plugin (claude-md-management) | ~30 |
| anthropic-skills:artifact-emulator | Plugin (anthropic-skills) | ~240 |
| anthropic-skills:built-in-browser | Plugin (anthropic-skills) | ~290 |
| anthropic-skills:chrome-browser | Plugin (anthropic-skills) | ~260 |
| anthropic-skills:computer-use | Plugin (anthropic-skills) | ~320 |
| anthropic-skills:consolidate-memory | Plugin (anthropic-skills) | ~40 |
| anthropic-skills:deep-research | Plugin (anthropic-skills) | ~200 |
| anthropic-skills:docs | Plugin (anthropic-skills) | ~340 |
| anthropic-skills:docx | Plugin (anthropic-skills) | ~320 |
| anthropic-skills:explain-usage | Plugin (anthropic-skills) | ~80 |
| anthropic-skills:import-memory | Plugin (anthropic-skills) | ~60 |
| anthropic-skills:müh101 | Plugin (anthropic-skills) | ~90 |
| anthropic-skills:morning | Plugin (anthropic-skills) | ~120 |
| anthropic-skills:pdf | Plugin (anthropic-skills) | ~150 |
| anthropic-skills:pptx | Plugin (anthropic-skills) | ~330 |
| anthropic-skills:setup-claude | Plugin (anthropic-skills) | ~40 |
| anthropic-skills:skill-creator | Plugin (anthropic-skills) | ~120 |
| anthropic-skills:tasarım | Plugin (anthropic-skills) | ~180 |
| anthropic-skills:xlsx | Plugin (anthropic-skills) | ~320 |
| claude-md-management:claude-md-improver | Plugin (claude-md-management) | ~130 |
| dataviz | Built-in | ~480 |
| artifact-design | Built-in | ~70 |
| artifact-diagramming | Built-in | ~70 |
| artifact-capabilities | Built-in | ~250 |
| update-config | Built-in | ~240 |
| keybindings-help | Built-in | ~80 |
| code-review | Built-in | ~400 |
| simplify | Built-in | ~60 |
| fewer-permission-prompts | Built-in | ~60 |
| loop | Built-in | ~120 |
| schedule | Built-in | ~130 |
| claude-api | Built-in | ~360 |
| run | Built-in | ~120 |
| plugin-authoring | Built-in | ~90 |
| init | Built-in | ~20 |
| security-review | Built-in | ~30 |
