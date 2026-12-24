# CODEMAP — Stellio v1.4.6

Carte de navigation du code, **générée** par `tools/gen_codemap.py` (numéros de ligne exacts pour cette version). Ne pas la modifier à la main : relancer le script. L'ancienne carte rédigée à la main (jusqu'à la 1.0.7, numéros de ligne périmés) est conservée dans `docs/CODEMAP-historique.md`.

## 1. Vue d'ensemble

| Élément | Fichier | Lignes |
|---|---|---|
| Serveur Flask (routes, base SQLite, services) | `main.py` | 31330 |
| Interface (une seule page) | `interface/index.html` | 6111 |
| Logique de l'interface | `interface/script.js` | 30435 |
| Styles | `interface/style.css` | 11534 |

- Version : `CURRENT_VERSION = "1.4.6"` (`main.py` l.2224).
- Pas de framework front : les pages sont des `<div class="page" id="page-*">` affichées/masquées, les fenêtres ont l'id `modal-*`.
- Toutes les chaînes de l'interface passent par l'i18n (`languages/*.json`, `data-i18n` / `I18N.t`).

## 2. `main.py` — routes

| Ligne | Méthodes | Chemin | Fonction |
|---|---|---|---|
| 6188 | POST | `/api/csp-report` | `api_csp_report` |
| 9672 | POST | `/api/files/analyze` | `api_analyze_file` |
| 9764 | GET | `/` | `index` |
| 9764 | GET | `/index.html` | `index` |
| 9769 | GET | `/script.js` | `ui_script` |
| 9774 | GET | `/paged.js` | `ui_paged_script` |
| 9779 | GET | `/v113.js` | `ui_v113_script` |
| 9785 | GET | `/planning.js` | `ui_planning_script` |
| 9792 | GET | `/suite.js` | `suite_js` |
| 9797 | GET | `/assistant.js` | `ui_assistant_script` |
| 9802 | GET | `/api_tokens.js` | `ui_api_tokens_script` |
| 9807 | GET | `/loginlog.js` | `ui_loginlog_script` |
| 9812 | GET | `/trace.js` | `ui_trace_script` |
| 9816 | GET | `/management.js` | `ui_management_script` |
| 9820 | GET | `/filament_tags.js` | `ui_filament_tags_script` |
| 9825 | GET | `/style.css` | `ui_style` |
| 9830 | GET | `/sw.js` | `ui_service_worker` |
| 9890 | GET | `/api/auth/first-launch` | `api_first_launch` |
| 9946 | POST | `/api/auth/register` | `api_register` |
| 10002 | POST | `/api/auth/login` | `api_login` |
| 10050 | POST | `/api/auth/logout` | `api_logout` |
| 10057 | GET | `/api/auth/me` | `api_me` |
| 10077 | POST | `/api/auth/first-login` | `api_first_login` |
| 10115 | GET | `/api/auth/accounts` | `api_accounts_list` |
| 10131 | POST | `/api/auth/accounts` | `api_accounts_create` |
| 10168 | GET | `/api/auth/guests` | `api_guests_list` |
| 10183 | POST | `/api/auth/guests` | `api_guests_create` |
| 10207 | PUT | `/api/auth/guests/<int:guest_id>` | `api_guests_update` |
| 10228 | DELETE | `/api/auth/guests/<int:guest_id>` | `api_guests_delete` |
| 10244 | GET | `/api/auth/security-question` | `api_get_security_question` |
| 10262 | POST | `/api/auth/recovery-code/regenerate` | `api_regenerate_recovery_code` |
| 10282 | POST | `/api/auth/reset-with-recovery` | `api_reset_with_recovery` |
| 10329 | GET | `/api/app-config` | `api_app_config` |
| 10339 | GET | `/api/sources` | `api_get_sources` |
| 10418 | GET | `/api/sources/status` | `api_sources_status` |
| 10472 | GET | `/api/sources/suggestions` | `api_source_suggestions` |
| 10524 | POST | `/api/sources` | `api_add_source` |
| 10566 | POST | `/api/sources/drop` | `api_add_sources_from_drop` |
| 10637 | POST | `/api/files/upload-drop` | `api_upload_dropped_files` |
| 10717 | PUT | `/api/sources/<int:source_id>` | `api_update_source` |
| 10770 | DELETE | `/api/sources/<int:source_id>` | `api_delete_source` |
| 10844 | GET | `/api/accounts` | `api_get_accounts` |
| 10862 | GET | `/api/accounts/<platform>` | `api_get_account` |
| 10885 | GET | `/api/accounts/<platform>/key` | `api_get_account_key` |
| 10909 | POST | `/api/accounts/thingiverse/validate` | `validate_thingiverse_account` |
| 10996 | POST | `/api/accounts` | `api_save_account` |
| 11174 | POST | `/api/accounts/nexprint/browser-login` | `api_nexprint_browser_login` |
| 11257 | GET | `/api/accounts/nexprint/browser-login/status` | `api_nexprint_browser_login_status` |
| 11429 | POST | `/api/accounts/<platform>/browser-login` | `api_platform_browser_login` |
| 11536 | GET | `/api/accounts/<platform>/browser-login/status` | `api_platform_browser_login_status` |
| 11545 | POST | `/api/accounts/printables` | `api_save_printables_account` |
| 11569 | DELETE | `/api/accounts/<platform>` | `api_delete_account` |
| 11643 | GET | `/api/file/mesh` | `api_file_mesh` |
| 11782 | GET | `/api/file/plate-count` | `api_file_plate_count` |
| 12019 | POST | `/api/files/split-plates` | `api_split_plates` |
| 12098 | GET | `/api/files/split-plates/<job_id>` | `api_split_plates_status` |
| 12109 | POST | `/api/files/split-plates/<job_id>/cancel` | `api_split_plates_cancel` |
| 12267 | POST | `/api/ui/activity` | `api_ui_activity` |
| 12276 | GET | `/api/thumb` | `api_get_thumb` |
| 12451 | GET | `/api/thumb/failures` | `api_thumb_failures` |
| 12463 | POST | `/api/thumb/check` | `api_check_thumb` |
| 12606 | GET | `/api/journal` | `api_journal_list` |
| 12636 | POST | `/api/journal/undo` | `api_journal_undo` |
| 12679 | POST | `/api/thumb/cancel` | `api_thumb_cancel` |
| 12705 | GET | `/api/thumb/progress` | `api_thumb_progress` |
| 12744 | POST | `/api/thumb/pause` | `api_thumb_pause` |
| 12755 | GET | `/api/thumb/summary` | `api_thumb_summary` |
| 12765 | POST | `/api/thumb/generate-now` | `api_generate_thumb_now` |
| 12804 | POST | `/api/thumb/regen-batch` | `api_regen_thumb_batch` |
| 12845 | POST | `/api/analysis/run` | `api_analysis_run` |
| 12853 | POST | `/api/files/analyze-now` | `api_analyze_now` |
| 12865 | GET | `/api/tags` | `api_get_tags` |
| 12877 | POST | `/api/tags` | `api_create_tag` |
| 12901 | PUT | `/api/tags/<int:tag_id>` | `api_update_tag` |
| 12926 | DELETE | `/api/tags/<int:tag_id>` | `api_delete_tag` |
| 12944 | POST | `/api/tags/restore` | `api_restore_tag` |
| 12969 | POST | `/api/files/tags` | `api_assign_tags` |
| 12997 | POST | `/api/files/tags/bulk-add` | `api_assign_tags_bulk_add` |
| 13752 | GET | `/api/files/print-columns` | `api_file_print_columns` |
| 13874 | GET | `/api/files/summary` | `api_files_summary` |
| 13903 | POST | `/api/files/lookup` | `api_files_lookup` |
| 13935 | GET | `/api/files` | `api_get_files` |
| 14139 | GET | `/api/files/changes` | `api_check_changes` |
| 14179 | POST | `/api/files/invalidate-cache` | `api_invalidate_cache_route` |
| 14185 | GET | `/api/scan/status` | `api_scan_status` |
| 14191 | GET | `/api/scan/delta` | `scan_delta` |
| 14213 | POST | `/api/files/share` | `api_create_share_link` |
| 14249 | GET | `/api/slicer-fetch/<token>/<path:fname>` | `slicer_fetch_file` |
| 14281 | GET | `/share/<token>` | `download_shared_file` |
| 14328 | GET | `/api/peer/handshake` | `api_peer_handshake` |
| 14338 | POST | `/api/peer/receive-file` | `api_peer_receive_file` |
| 14577 | POST | `/api/files/open-with` | `api_open_file_with` |
| 14616 | GET | `/api/files/exists` | `api_file_exists` |
| 14674 | POST | `/api/files/restore-batch` | `api_restore_trash_batch` |
| 14755 | POST | `/api/files/rename` | `api_rename_file` |
| 14824 | GET | `/api/files/duplicates` | `api_find_duplicates` |
| 14938 | GET | `/api/files/duplicates/similar` | `api_find_similar_duplicates` |
| 15035 | GET | `/api/stats` | `api_get_stats` |
| 15177 | GET | `/api/print-history` | `api_get_print_history` |
| 15282 | DELETE | `/api/print-history/<int:entry_id>` | `api_delete_print_history` |
| 15300 | DELETE | `/api/print-history/clear` | `api_clear_print_history` |
| 15340 | POST | `/api/print-history/manual` | `api_manual_print_history` |
| 15440 | GET | `/api/printed-files` | `api_printed_files` |
| 15464 | DELETE | `/api/print-history/by-file` | `api_print_history_delete_by_file` |
| 15529 | POST | `/api/print-history/sent` | `api_print_history_mark_sent` |
| 15558 | GET | `/api/print-history/by-file` | `api_print_history_by_file` |
| 15590 | POST | `/api/print-history/<int:entry_id>/rate` | `api_rate_print_history` |
| 15631 | POST | `/api/print-history/<int:entry_id>/cost` | `api_set_print_history_cost` |
| 15675 | GET | `/api/print-photos` | `api_get_print_photos` |
| 15705 | POST | `/api/print-photos` | `api_add_print_photo` |
| 15757 | GET | `/api/print-photos/<int:photo_id>/image` | `api_get_print_photo_image` |
| 15776 | PATCH | `/api/print-photos/<int:photo_id>` | `api_update_print_photo` |
| 15794 | DELETE | `/api/print-photos/<int:photo_id>` | `api_delete_print_photo` |
| 15815 | POST | `/api/browse-folder` | `api_browse_folder` |
| 15837 | POST | `/api/files/move` | `api_move_file` |
| 15931 | POST | `/api/files/decompress` | `api_decompress_archive` |
| 15996 | POST | `/api/archive/extract-entry` | `api_archive_extract_entry` |
| 16035 | POST | `/api/files/cleanup-archive` | `api_cleanup_archive` |
| 16998 | POST | `/api/slicer/pre-slice-estimate` | `api_request_slice_estimate` |
| 17043 | GET | `/api/slicer/pre-slice-estimate` | `api_get_slice_estimate` |
| 17442 | GET | `/api/slicer/process-profiles` | `api_slicer_process_profiles` |
| 17475 | POST | `/api/slicer/send` | `api_send_to_slicer` |
| 17693 | POST | `/api/slicer/send-batch` | `api_slicer_send_batch` |
| 17808 | POST | `/api/picker/folder` | `api_pick_folder` |
| 17828 | POST | `/api/picker/file` | `api_pick_file` |
| 17853 | POST | `/api/test-connection` | `api_test_connection` |
| 17949 | POST | `/api/download/create-folder` | `api_create_download_folder` |
| 18111 | GET | `/api/download/progress/<int:download_id>` | `api_download_progress` |
| 18126 | POST | `/api/download/cancel/<int:download_id>` | `api_download_cancel` |
| 18666 | POST | `/api/accounts/makerworld/login` | `makerworld_login_step1` |
| 18699 | POST | `/api/accounts/makerworld/verify` | `makerworld_login_step2` |
| 18728 | DELETE | `/api/accounts/makerworld/disconnect` | `makerworld_disconnect` |
| 19264 | POST | `/api/download/preview` | `api_download_preview` |
| 19309 | POST | `/api/download` | `api_download_file` |
| 20061 | GET | `/api/download-history` | `api_get_download_history` |
| 20080 | DELETE | `/api/download-history/clear` | `api_clear_download_history` |
| 20096 | GET | `/api/file/data` | `api_get_file_data` |
| 20152 | GET | `/api/model-notes` | `api_model_notes_get` |
| 20167 | PUT | `/api/model-notes` | `api_model_notes_put` |
| 20192 | GET | `/api/favorites` | `api_get_favorites` |
| 20212 | POST | `/api/favorites` | `api_toggle_favorite` |
| 20250 | GET | `/api/print-queue` | `api_get_print_queue` |
| 20268 | POST | `/api/print-queue` | `api_add_to_print_queue` |
| 20303 | DELETE | `/api/print-queue` | `api_remove_from_print_queue` |
| 20326 | POST | `/api/print-queue/reorder` | `api_reorder_print_queue` |
| 20350 | POST | `/api/presence/heartbeat` | `api_presence_heartbeat` |
| 20376 | GET | `/api/presence/active` | `api_presence_active` |
| 20404 | GET | `/api/notifications` | `api_get_notifications` |
| 20632 | POST | `/api/notifications` | `api_create_notification` |
| 20674 | POST | `/api/notifications/<int:notif_id>/read` | `api_mark_notification_read` |
| 20740 | GET | `/api/notifications/all` | `api_notifications_all` |
| 20773 | POST | `/api/notifications/clear-read` | `api_notifications_clear_read` |
| 20785 | POST | `/api/notifications/read-all` | `api_mark_all_notifications_read` |
| 20804 | DELETE | `/api/notifications/<int:notif_id>` | `api_delete_notification` |
| 20833 | GET | `/api/projects` | `api_get_projects` |
| 20875 | POST | `/api/projects` | `api_create_project` |
| 20908 | GET | `/api/projects/<int:project_id>` | `api_get_project` |
| 20954 | PUT | `/api/projects/<int:project_id>` | `api_update_project` |
| 20985 | DELETE | `/api/projects/<int:project_id>` | `api_delete_project` |
| 21021 | POST | `/api/projects/restore` | `api_restore_project` |
| 21054 | POST | `/api/projects/<int:project_id>/files` | `api_add_project_files` |
| 21088 | PUT | `/api/projects/<int:project_id>/files` | `api_update_project_file` |
| 21674 | GET | `/api/feedback/config` | `api_feedback_config` |
| 21685 | GET | `/api/system/modules` | `api_system_modules` |
| 21972 | GET | `/api/diagnostic/health` | `api_diagnostic_health` |
| 21995 | GET,PUT,DELETE | `/api/work/draft/<kind>` | `api_work_draft` |
| 22044 | GET | `/api/diagnostic/files` | `api_diagnostic_files` |
| 22070 | POST | `/api/diagnostic/files/repair` | `api_diagnostic_files_repair` |
| 22095 | GET | `/api/logs/export` | `api_export_logs` |
| 22107 | POST | `/api/logs/export-native` | `api_export_logs_native` |
| 22140 | GET | `/api/logs/tail` | `api_logs_tail` |
| 22180 | GET | `/api/debug/session` | `api_debug_session_status` |
| 22186 | POST | `/api/debug/enable` | `api_debug_session_enable` |
| 22199 | GET | `/api/settings` | `api_get_settings` |
| 22234 | POST | `/api/settings/undo` | `api_undo_settings` |
| 22248 | POST | `/api/settings` | `api_save_settings` |
| 22387 | GET | `/api/suggestions` | `api_get_suggestions` |
| 22448 | GET | `/api/onboarding/status` | `api_onboarding_status` |
| 22482 | POST | `/api/onboarding/dismiss` | `api_onboarding_dismiss` |
| 22495 | GET | `/api/changelog/latest` | `api_changelog_latest` |
| 22521 | GET | `/api/changelog/recent` | `api_changelog_recent` |
| 22542 | POST | `/api/changelog/seen` | `api_changelog_seen` |
| 23269 | GET | `/api/update/check` | `api_check_update` |
| 23293 | GET | `/api/update/version` | `api_get_version` |
| 23302 | POST | `/api/update/download` | `api_download_update` |
| 23330 | POST | `/api/update/install` | `api_install_update` |
| 23359 | GET | `/api/update/last-failure` | `api_update_last_failure` |
| 23368 | POST | `/api/update/last-failure/dismiss` | `api_update_last_failure_dismiss` |
| 23375 | GET | `/api/printers` | `api_get_printers` |
| 23415 | POST | `/api/printers` | `api_add_printer` |
| 23477 | GET | `/api/printers/discover` | `api_discover_printers` |
| 23540 | GET | `/api/printers/<int:pid>/job-thumb` | `api_printer_job_thumb` |
| 23568 | GET | `/api/printers/<int:pid>/status` | `api_printer_status` |
| 23623 | POST | `/api/printers/<int:pid>/upload` | `api_printer_upload` |
| 23654 | PUT | `/api/printers/<int:pid>/brand` | `api_printer_set_brand` |
| 23678 | PUT | `/api/printers/<int:pid>/power` | `api_printer_set_power` |
| 23707 | GET | `/api/printers/<int:pid>/camera/stream` | `api_printer_camera_stream` |
| 23752 | PUT | `/api/printers/<int:pid>` | `api_edit_printer` |
| 23839 | DELETE | `/api/printers/<int:pid>` | `api_delete_printer` |
| 23961 | POST | `/api/bambuddy/printers` | `api_bambuddy_printers` |
| 23994 | GET | `/api/printers/<int:pid>/camera/bambuddy` | `api_printer_camera_bambuddy` |
| 24397 | GET | `/api/printers/<int:pid>/camera` | `api_printer_camera` |
| 24465 | GET | `/api/printers/<int:pid>/maintenance` | `api_printer_maintenance_list` |
| 24522 | POST | `/api/printers/<int:pid>/maintenance` | `api_printer_maintenance_create` |
| 24561 | POST | `/api/printers/maintenance/<int:task_id>/reset` | `api_printer_maintenance_reset` |
| 24601 | PUT | `/api/printers/maintenance/<int:task_id>` | `api_printer_maintenance_update` |
| 24640 | DELETE | `/api/printers/maintenance/<int:task_id>` | `api_printer_maintenance_delete` |
| 24658 | POST | `/api/printers/<int:pid>/hours/add` | `api_printer_add_hours` |
| 24684 | GET | `/api/printers/maintenance/due` | `api_printer_maintenance_due` |
| 24881 | POST | `/api/app/quit` | `api_quit_app` |
| 24909 | POST | `/api/app/save-cache` | `api_save_cache` |
| 25145 | POST | `/api/sos-print/gcode/analyze` | `api_sos_print_gcode_analyze` |
| 25183 | POST | `/api/ollama/sos-print/questions` | `api_ollama_sos_print_questions` |
| 25299 | POST | `/api/ollama/sos-print/next-question` | `api_ollama_sos_print_next_question` |
| 25552 | POST | `/api/ollama/sos-print` | `api_ollama_sos_print` |
| 25819 | GET | `/api/sos-print/conversations` | `api_sos_print_conversations_list` |
| 25842 | GET | `/api/sos-print/conversations/<int:conv_id>` | `api_sos_print_conversation_get` |
| 25851 | DELETE | `/api/sos-print/conversations/<int:conv_id>` | `api_sos_print_conversation_delete` |
| 25879 | GET | `/api/sos-print/conversations/photo/<path:filename>` | `api_sos_print_conversation_photo` |
| 25901 | POST | `/api/sos-print/conversations/<int:conv_id>/photo` | `api_sos_print_conversation_add_photo` |
| 25926 | POST | `/api/sos-print/conversations/<int:conv_id>/resolve` | `api_sos_print_conversation_resolve` |
| 25958 | POST | `/api/sos-print/conversations/<int:conv_id>/reopen` | `api_sos_print_conversation_reopen` |
| 25968 | POST | `/api/ollama/semantic-search` | `api_ollama_semantic_search` |
| 26296 | POST | `/api/ollama/recommend-profile` | `api_ollama_recommend_profile` |
| 26547 | POST | `/api/nesting/arrange` | `api_nesting_arrange` |
| 26650 | POST | `/api/ollama/recommend-profile-batch` | `api_ollama_recommend_profile_batch` |
| 26825 | GET | `/api/ai/restock-check` | `api_ai_restock_check` |
| 27013 | GET | `/api/eco/estimate` | `api_eco_estimate` |
| 27179 | POST | `/api/accounts/tigertag/login` | `tigertag_password_login` |
| 27388 | POST | `/api/accounts/tigertag/auto-detect-studio` | `tigertag_auto_detect_studio` |
| 27470 | GET | `/api/filament/spools` | `api_filament_spools` |
| 27604 | GET | `/api/links` | `api_links` |
| 27747 | GET | `/api/filament/buy-links` | `api_filament_buy_links` |
| 27885 | GET | `/api/reports/monthly` | `api_report_monthly` |
| 27904 | GET | `/api/reports/period` | `api_report_period` |
| 28012 | POST | `/api/reports/export` | `api_report_export` |
| 28025 | POST | `/api/reports/export-native` | `api_report_export_native` |
| 28059 | GET | `/api/filament/spool-report` | `api_spool_report` |
| 28379 | POST | `/api/model-updates/check` | `api_model_updates_check` |
| 28393 | GET | `/api/model-updates` | `api_model_updates_list` |
| 28420 | POST | `/api/model-updates/<int:item_id>/dismiss` | `api_model_updates_dismiss` |
| 29046 | GET | `/api/filament/shop-availability` | `api_filament_shop_availability` |
| 29060 | GET | `/api/filament/low-stock` | `api_filament_low_stock` |
| 29224 | GET | `/api/filament/restock` | `api_filament_restock` |
| 29293 | POST | `/api/filament/restock/flag` | `api_filament_restock_flag` |
| 29320 | POST | `/api/filament/restock/snooze` | `api_filament_restock_snooze` |
| 29419 | POST | `/api/files/pre-print-check` | `api_pre_print_check` |
| 29512 | GET | `/api/filament/compatibility` | `api_filament_compatibility` |
| 29594 | GET | `/api/filament/printable-files` | `api_filament_printable_files` |
| 29644 | GET | `/api/filament/printable-now` | `api_filament_printable_now` |
| 29717 | GET | `/api/filament/tigertag` | `api_list_tigertag_spools` |
| 29924 | POST | `/api/filament/manual/import/preview` | `api_manual_spools_import_preview` |
| 29946 | POST | `/api/filament/manual/import` | `api_manual_spools_import` |
| 30063 | GET | `/api/slicers/installed` | `api_slicers_installed` |
| 30077 | GET | `/api/slicers/discover` | `api_slicers_discover` |
| 30111 | POST | `/api/slicers/discover/decline` | `api_slicers_discover_decline` |
| 30119 | GET | `/manifest.json` | `pwa_manifest` |
| 30154 | GET | `/api/network-info` | `api_network_info` |
| 30164 | GET | `/api/ping` | `api_ping` |
| 30387 | GET | `/api/qrcode` | `api_qrcode` |
| 30457 | GET | `/api/remote-access` | `api_remote_access` |
| 30467 | POST | `/api/remote-access/toggle` | `api_remote_access_toggle` |
| 30525 | POST | `/api/remote-access/custom` | `api_remote_access_custom` |
| 30547 | POST | `/api/remote-access/disable-custom` | `api_remote_access_disable_custom` |
| 30564 | POST | `/api/remote-access/configure` | `api_remote_access_configure` |
| 30592 | POST | `/api/remote-access/disable-fixed` | `api_remote_access_disable_fixed` |

## 3. `main.py` — fonctions et classes de premier niveau

```
    43  def _portable_data_dir
    57  def _early_extra_libs_dir
    78  def _early_splash_wanted
    90  def _early_splash_version
   100  def _early_splash_texts
   130  def _early_splash_theme
   146  def _early_splash_run
   222  class _EarlySplash
   244  def _early_splash_status
   312  def _find_owning_packages
   324  def _deep_check_module
   342  def _auto_install_missing_modules
   443  def _frozen_install_wheel
   489  def _frozen_http_json
   497  def _frozen_http_bytes
   516  def _frozen_supported_tags
   532  def _frozen_pick_wheel
   557  def _frozen_dist_importable
   569  def _frozen_extract_wheel
   596  def _frozen_install_pure_sdist
   640  def _frozen_resolve_dist
   713  def _frozen_repair_one
   740  def _ensure_optional_module
   760  def _early_app_version
   771  def _frozen_repair_modules
   846  def _module_check_key
   885  def _module_check_stamp_valid
   905  def _module_check_stamp_write
   920  def _run_startup_module_check
   966  class _LazyImport
  1060  def _user_is_active
  1072  def _queue_thumb_task
  1088  def _release_thumb_inflight
  1093  def _is_ignored_recently
  1102  def _load_repair_ignored
  1111  def _save_repair_ignored
  1120  def mark_repair_attempted
  1129  def _release_persistent_renderer
  1139  def _effective_cpu_count
  1165  def _smb_host_of
  1174  def _smb_register_for_path
  1199  def _smb_register_all_sources
  1212  def _smb_host_is_paused
  1216  def _smb_host_mark_down
  1229  def _machine_is_modest
  1240  def _rss_cap_bytes
  1250  def _process_rss
  1261  def _trim_memory
  1285  def _trim_memory_if_needed
  1294  def _low_memory
  1320  def _thumb_resources_line
  1337  def _machine_saturated
  1345  def _thumb_floor_workers
  1349  def _thumb_allowed_workers
  1394  def _thumb_session_note_start
  1407  def _thumb_session_note_result
  1415  def _thumb_session_maybe_finish
  1431  def get_thumb_timeout
  1444  def _wv_dialog
  1450  def _wv_save_dialog
  1467  def _webview2_runtime_version
  1538  def _find_chromium_app_browser
  1553  def _open_app_window_fallback
  1574  def _tell_window_fallback
  1597  def _start_tray_icon
  1747  def _lower_thread_priority
  1769  def _prevent_system_sleep
  1809  def _server_bind_host
  1814  def get_base_path
  1817  def get_data_path
  1832  def _detect_server_edition
  1849  def _port_is_free
  1861  def _port_held_by_stellio
  1871  def _resolve_server_port
  1896  def _local_port
  1952  def _trash_retention_seconds
  1961  def _trash_save_manifest
  1974  def _trash_load_registry
  1992  def _purge_expired_trash
  2014  def journal_log
  2037  def _journal_convert_results
  2044  def _move_file_to_trash
  2088  class _SafeConsoleHandler
  2106  def setup_logging
  2208  def _update_guard_restart
  2234  def _install_sync_fetch_zip
  2250  def _install_sync_repair_async
  2299  def _check_required_modules
  2365  def _modules_report_get
  2375  def _modules_report_background
  2390  def formatSize
  2401  def _setup_rar_tool
  2431  def _setup_ffmpeg_tool
  2480  def load_settings
  2490  def save_settings
  2501  def _get_startup_launch_command
  2512  def _get_startup_launch_args
  2523  def _macos_launch_agent_path
  2526  def _linux_autostart_desktop_path
  2529  def _read_startup_registry_command
  2543  def is_startup_enabled
  2551  def is_startup_minimized
  2565  def set_startup_enabled
  2649  def save_cache_on_exit
  2681  def _cleanup_expired_shares
  2693  def _cleanup_slicer_fetch_links
  2700  def _smb_kwargs_for_path
  2724  def encrypt_password
  2735  def _decrypt_v2
  2743  def decrypt_password
  2791  def _is_encrypted_format
  2794  def _is_legacy_encrypted
  2797  def decrypt_account_secret
  2805  def _safe_int
  2813  def migrate_account_passwords_to_random_iv
  2854  def upgrade_legacy_secrets_to_gcm
  2898  def migrate_printer_api_keys
  2920  def get_db
  2929  def _tags_for_paths
  2945  def init_db
  3334  def migrate_print_history
  3378  def migrate_printer_maintenance
  3411  def migrate_stellio_extras
  3528  def migrate_print_photos
  3542  def migrate_manual_filament_spools
  3574  def migrate_users_recovery_code
  3599  def stamp_schema_version
  3665  def _build_bambu_result_from_state
  3733  class BambuPersistentConnection
  3821  def _ensure_bambu_connection
  3841  def _stop_bambu_connection
  3848  def _generate_bambu_mjpeg_stream
  3913  def _generate_bambu_auto_stream
  3924  def _generate_bambu_rtsp_mjpeg_stream
  3978  def _elegoo_sdcp_discover
  3999  def _elegoo_cc2_serial_from_http
  4014  def _elegoo_cc2_deep_merge
  4022  def _elegoo_cc2_register_ok
  4029  def _elegoo_cc2_discover
  4048  def _hosted
  4058  def _safe_quote_pdf_filename
  4067  def _ensure_quote_columns
  4074  def _migrate_legacy_quote_logo
  4080  def _discover_usb_if_loaded
  4085  def _discover_bambu_ssdp
  4132  def _sdcp_is_resin
  4142  def _discover_photon
  4185  def _discover_elegoo_broadcast
  4258  def _discover_flashforge
  4297  def _get_all_lan_prefixes
  4316  def _scan_lan_for_printers
  4403  def _build_elegoo_sdcp_result
  4427  class ElegooSDCPConnection
  4564  def _ensure_elegoo_sdcp_connection
  4584  def _stop_elegoo_sdcp_connection
  4591  def _build_creality_result
  4626  class CrealityConnection
  4711  def _ensure_creality_connection
  4726  def _stop_creality_connection
  4733  def _build_flashforge_result
  4756  class FlashForgePersistentConnection
  4831  def _ensure_flashforge_connection
  4851  def _stop_flashforge_connection
  4868  def _klipper_gcode_meta
  4894  def _klipper_gcode_bounds
  4901  def _build_elegoo_cc2_result
  4929  class ElegooCC2Connection
  5072  def _ensure_elegoo_cc2_connection
  5097  def _fetch_klipper_spoolman_active_spool
  5133  def _stop_elegoo_cc2_connection
  5147  def _clean_external_url
  5163  def _printers_ext_reload
  5190  def _local_printer_reachable
  5205  def _pbase
  5216  def _pbase_is_external
  5220  def _extra_printer_port
  5228  class PrinterManager
  5714  def parse_printer_config
  5733  def is_first_launch
  5741  def hash_pw
  5746  def _scrypt_hex
  5749  def hash_pw_strong
  5753  def verify_pw_strong
  5774  def _is_legacy_hash
  5783  def generate_recovery_code
  5790  def normalize_answer
  5793  def hash_answer
  5796  def verify_answer
  5799  def login_required
  5817  def _block_source_files
  5841  def _request_is_https
  5851  class _AutoSecureSessionInterface
  5864  def _desktop_url
  5871  def _own_ip_addresses
  5896  def _browser_blocked_response
  5915  def _is_extension_origin
  5920  def _extension_cors_preflight
  5933  def _extension_cors_headers
  5941  def _desktop_only_guard
  5965  def _desktop_only_cookie
  5972  def _csrf_protect
  6017  def _is_viewer
  6020  def _viewer_sanitize
  6029  def _viewer_guard
  6069  def _gzip_big_json
  6097  def _gzip_static_files
  6137  def _set_security_headers
  6188  def api_csp_report
  6201  def _handle_payload_too_large
  6205  def _handle_internal_error
  6215  def _step_to_trimesh
  6244  def _amf_to_trimesh
  6319  def _stl_huge_limit
  6334  class ModelTooLargeError
  6338  def _stl_is_huge
  6348  def _stl_binary_count
  6365  def _stl_looks_ascii
  6370  def _stl_is_ascii
  6383  def _stl_ascii_chunks
  6427  def _stl_iter_chunks
  6446  def stl_stream_stats
  6467  def stl_cluster_decimate
  6505  def _check_mesh_fits_in_memory
  6520  def load_model_mesh
  6559  class UnsafeArchiveError
  6562  def _assert_safe_member_path
  6579  def _assert_archive_limits
  6585  def _assert_member_sizes
  6592  def safe_extract_zip
  6600  def safe_extract_tar
  6618  def safe_extract_rar
  6628  def safe_extract_7z
  6642  def is_virtual_archive_path
  6645  def split_virtual_archive_path
  6649  def read_archive_entry_bytes
  6670  def get_cache_key
  6674  def load_file_cache
  6701  def _read_cache_json_safe
  6722  def _atomic_replace
  6740  def save_file_cache
  6768  def note_deleted_paths
  6780  def drop_recently_deleted
  6800  def invalidate_cache
  6808  def _migrate_file_cache_schema
  6880  def _backfill_multiplate_tags
  6942  def _norm_source_path
  6946  def _cache_add_downloaded_file
  7010  def _invalidate_cache_after_download
  7022  def mark_download_complete_and_refresh_thumbnail
  7040  def process_generation_queue
  7245  def _get_transformed_scene_geometries
  7265  def _concatenate_filtering_outliers
  7303  def _parse_3mf_plate_object_ids
  7335  def get_3mf_plate_count
  7344  def _plate_count_memoized
  7357  def _hex_to_rgb
  7368  def _decode_paint_state
  7402  def _read_3mf_color_context
  7449  def _read_3mf_material_groups
  7467  def _export_colored_stl
  7491  def _fast_parse_mesh_block
  7554  def _resolve_3mf_plate_mesh
  7891  def load_3mf_mesh
  8033  def _build_multiplate_overview_mesh
  8098  def create_fallback_thumbnail
  8136  def _draw_fallback_cube
  8151  def _thumb_base_rgb
  8162  def _clean_preview_background
  8196  def _prusa_mono_filament_rgb
  8216  def _extract_3mf_embedded_preview
  8266  def _extract_3mf_plate_montage
  8333  def _consume_thumb_timeout
  8342  def _live_thumb_ghosts
  8349  def _render_cancelled
  8354  def _wait_for_thumb_ghosts
  8378  def _thumb_sig
  8386  def _thumb_json_load
  8395  def _thumb_json_save
  8405  def _thumb_crash_init
  8425  def _thumb_crashed_before
  8434  def _thumb_inflight_mark
  8449  def _thumb_isolate_all_default
  8464  def _thumb_ui_gate_open
  8468  def _thumb_ui_gate_open_later
  8480  def _thumb_ui_gate_wait
  8485  def _thumb_worker_cmd
  8491  def _thumb_crash_record
  8499  def _render_thumb_isolated
  8548  def generate_thumbnail_pyrender
  8628  def _thumb_tmp_path
  8638  def _thumb_tmp_dir
  8649  def _sweep_thumb_tmp
  8672  def _thumb_tmp_space_ok
  8681  def _generate_thumbnail_pyrender_impl
  8966  def _raster_zbuffer
  9037  def _generate_thumbnail_raster
  9144  def _mesh_open_edge_count
  9171  def mesh_really_needs_repair
  9190  def _analysis_hash
  9194  def _analysis_stat
  9202  def analysis_db_get
  9223  def analysis_db_put
  9243  def analyze_3d_file_stored
  9258  def analysis_background_worker
  9321  def thumb_render_migration_worker
  9432  def _record_integrity_hint
  9448  def _take_integrity_hint
  9457  def _analyze_huge_stl
  9478  def _unc_host_unavailable
  9492  def _smb_kwargs_for_any_path
  9510  def analyze_3d_file
  9579  def _flush_analysis_pending
  9603  def _queue_analysis_for_cache
  9624  def get_cached_3d_analysis
  9672  def api_analyze_file
  9756  def _ui_file
  9764  def index
  9769  def ui_script
  9774  def ui_paged_script
  9779  def ui_v113_script
  9785  def ui_planning_script
  9792  def suite_js
  9797  def ui_assistant_script
  9802  def ui_api_tokens_script
  9807  def ui_loginlog_script
  9812  def ui_trace_script
  9816  def ui_management_script
  9820  def ui_filament_tags_script
  9825  def ui_style
  9830  def ui_service_worker
  9841  def _macos_ui_lang
  9853  def _system_ui_lang
  9890  def api_first_launch
  9901  def _check_rate_limit
  9915  def _record_failed_attempt
  9920  def _client_ip
  9923  def _check_ip_rate_limit
  9936  def _record_ip_failure
  9940  def _clear_attempts
  9946  def api_register
 10002  def api_login
 10050  def api_logout
 10057  def api_me
 10067  def _first_login_guard
 10077  def api_first_login
 10101  def _first_account_id
 10106  def _is_account_owner
 10115  def api_accounts_list
 10131  def api_accounts_create
 10168  def api_guests_list
 10183  def api_guests_create
 10207  def api_guests_update
 10228  def api_guests_delete
 10244  def api_get_security_question
 10262  def api_regenerate_recovery_code
 10282  def api_reset_with_recovery
 10329  def api_app_config
 10339  def api_get_sources
 10355  def _network_up
 10379  def _smb_host_reachable
 10391  def _check_one_source_available
 10418  def api_sources_status
 10453  def _count_3d_files
 10472  def api_source_suggestions
 10524  def api_add_source
 10566  def api_add_sources_from_drop
 10637  def api_upload_dropped_files
 10717  def api_update_source
 10770  def api_delete_source
 10844  def api_get_accounts
 10862  def api_get_account
 10885  def api_get_account_key
 10909  def validate_thingiverse_account
 10996  def api_save_account
 11067  def _nexprint_save_token
 11082  def _nexprint_save_credentials
 11098  def _nexprint_load_credentials
 11116  def _nexprint_autofill_js
 11156  def _nexprint_cookie_from_window
 11174  def api_nexprint_browser_login
 11257  def api_nexprint_browser_login_status
 11285  def _host_matches
 11290  def _clean_cookie_header
 11297  def _bl_save_token
 11312  def _bl_save_credentials
 11327  def _bl_load_credentials
 11344  def _bl_autofill_js
 11397  def _bl_scan_jwt
 11407  def _bl_cookies_from_window
 11429  def api_platform_browser_login
 11536  def api_platform_browser_login_status
 11545  def api_save_printables_account
 11569  def api_delete_account
 11584  def _viewer_cache_file
 11597  def _viewer_cache_store
 11629  def _viewer_build_3mf
 11643  def api_file_mesh
 11782  def api_file_plate_count
 11817  def _unique_file_path
 11827  def _rewrite_3mf_model_settings
 11868  def _rewrite_3mf_build_items
 11888  def _rewrite_3mf_xml_parts
 11915  def _split_3mf_plate_to_3mf
 11956  def _split_3mf_plate_to_stl
 11968  class _JobCancelled
 11975  def _purge_split_jobs
 11983  def _run_split_plates
 12019  def api_split_plates
 12098  def api_split_plates_status
 12109  def api_split_plates_cancel
 12123  def _is_hidden_plate_path
 12127  def _thumb_base_path
 12132  def _has_thumb_on_disk
 12137  def _write_thumb_from_3mf_preview
 12157  def _hide_dir_on_windows
 12166  def _rescan_sources_in_background
 12187  def _expand_multiplate_3mf_for_project
 12246  def _expand_project_file_items
 12267  def api_ui_activity
 12276  def api_get_thumb
 12305  def update_cache_thumb_status
 12325  def _schedule_trailing_thumb_flush
 12337  def _run_trailing_thumb_flush
 12347  def flush_pending_thumb_updates
 12384  def pregenerate_thumbnails_on_startup
 12451  def api_thumb_failures
 12463  def api_check_thumb
 12506  def reconcile_thumbnails_with_disk
 12591  def _journal_entry_can_undo
 12606  def api_journal_list
 12636  def api_journal_undo
 12679  def api_thumb_cancel
 12705  def api_thumb_progress
 12744  def api_thumb_pause
 12755  def api_thumb_summary
 12765  def api_generate_thumb_now
 12804  def api_regen_thumb_batch
 12845  def api_analysis_run
 12853  def api_analyze_now
 12865  def api_get_tags
 12877  def api_create_tag
 12901  def api_update_tag
 12926  def api_delete_tag
 12944  def api_restore_tag
 12969  def api_assign_tags
 12997  def api_assign_tags_bulk_add
 13027  def extract_archive_to_disk
 13099  def scan_local_folder
 13162  def scan_smb_folder_recursive
 13250  def _get_or_create_tag
 13264  def _auto_tag_new_files
 13316  def _source_allowed_exts
 13333  def _filter_files_for_source
 13340  def _drop_disabled_type_files
 13362  def _do_background_scan
 13587  def _auto_scan_scheduler
 13621  def _md5_path
 13631  def _cache_listing_shared
 13657  def _read_cache_for_listing
 13671  def _fold
 13676  def _dir_of
 13688  def _listing_sort_spec
 13694  def _listing_sorted
 13708  def _file_print_columns
 13752  def api_file_print_columns
 13766  def _enrich_listing_page
 13815  def _listing_visible
 13820  def _is_bigprint_entry
 13827  def _listing_bp_paths
 13838  def _files_page_fast
 13874  def api_files_summary
 13903  def api_files_lookup
 13935  def api_get_files
 14139  def api_check_changes
 14179  def api_invalidate_cache_route
 14185  def api_scan_status
 14191  def scan_delta
 14213  def api_create_share_link
 14249  def slicer_fetch_file
 14281  def download_shared_file
 14298  def _get_or_create_local_peer_key
 14305  def _get_primary_user_id
 14313  def require_peer_key
 14328  def api_peer_handshake
 14338  def api_peer_receive_file
 14413  class _bulk_source_scope
 14426  def _get_all_source_paths
 14447  def _is_path_within_sources
 14503  def _get_source_root_paths
 14516  def _cleanup_empty_parent_dirs
 14538  def _show_open_with_dialog_windows
 14577  def api_open_file_with
 14616  def api_file_exists
 14674  def api_restore_trash_batch
 14682  def api_restore_trash_batch_core
 14755  def api_rename_file
 14824  def api_find_duplicates
 14871  def _analysis_db_get_many
 14896  def _similar_signature
 14900  def _group_similar
 14919  def _geometric_signatures_match
 14938  def api_find_similar_duplicates
 15035  def api_get_stats
 15177  def api_get_print_history
 15282  def api_delete_print_history
 15300  def api_clear_print_history
 15315  def _sync_print_success_links
 15340  def api_manual_print_history
 15440  def api_printed_files
 15464  def api_print_history_delete_by_file
 15506  def _multiplate_sent_from_parts
 15529  def api_print_history_mark_sent
 15558  def api_print_history_by_file
 15590  def api_rate_print_history
 15631  def api_set_print_history_cost
 15675  def api_get_print_photos
 15705  def api_add_print_photo
 15757  def api_get_print_photo_image
 15776  def api_update_print_photo
 15794  def api_delete_print_photo
 15815  def api_browse_folder
 15837  def api_move_file
 15931  def api_decompress_archive
 15996  def api_archive_extract_entry
 16035  def api_cleanup_archive
 16050  def get_slice_temp_dir
 16064  def _export_reoriented_mesh
 16096  def _slicer_reads_cad_natively
 16104  def _prepare_model_for_slicer
 16136  def _popen_kwargs_silent
 16142  def _slicer_search_roots
 16155  def _find_exe_by_glob
 16166  def _find_exe_in_registry
 16185  def _locate_slicer
 16191  def _macos_search_roots
 16196  def _macos_bundle_executable
 16225  def _find_app_bundle
 16238  def _locate_slicer_macos
 16433  def locate_slicer_by_id
 16459  def _detect_cura
 16497  def detect_installed_slicers
 16533  def get_cached_installed_slicers
 16540  def _parse_duration_to_seconds
 16555  def _seconds_to_result
 16572  def _extract_gcode_from_gcode3mf
 16602  def _filament_length_m_to_weight_g
 16607  def _extract_weight_time_from_gcode_text
 16644  def parse_bambu_orca_gcode3mf
 16651  def parse_slic3r_derived_gcode
 16667  def parse_cura_gcode
 16678  def parse_generic_output
 16688  def _json_profile_type
 16696  def run_silent_slice
 16828  def _slice_cache_set
 16834  def process_slice_estimate_queue
 16939  def detect_platform_from_path
 16951  def find_slicer_by_name
 16963  def _clean_scale_pct
 16971  def _slice_estimate_key
 16979  def _attached_gcode_estimate
 16998  def api_request_slice_estimate
 17034  def _get_cached_slice_estimate_seconds
 17043  def api_get_slice_estimate
 17087  def _resolve_slicer_family
 17107  def _profile_fits_family
 17116  def _normalize_hex_colour
 17123  def _assigned_spool_for_files
 17140  def _filament_profiles_with_colour
 17188  def _load_template_3mf_cfg
 17207  def _embed_profiles_for_slicer
 17254  def _build_3mf_with_settings
 17328  def _resolve_slicer_profile_paths
 17397  def _is_resin_printer_row
 17402  def _installed_resin_slicer_value
 17415  def _slicer_for_printer
 17442  def api_slicer_process_profiles
 17475  def api_send_to_slicer
 17693  def api_slicer_send_batch
 17808  def api_pick_folder
 17828  def api_pick_file
 17853  def api_test_connection
 17918  def _find_covering_source
 17949  def api_create_download_folder
 18111  def api_download_progress
 18126  def api_download_cancel
 18144  def printables_get_model_files
 18182  def printables_get_download_link
 18232  class NexprintError
 18238  def _nexprint_clean_token
 18248  def _nexprint_json
 18272  def _nexprint_auth_strategies
 18282  def nexprint_get_model_files
 18436  def makerworld_get_model_files
 18647  def _makerworld_save_token
 18666  def makerworld_login_step1
 18699  def makerworld_login_step2
 18728  def makerworld_disconnect
 18746  class ModelPageError
 18752  def _is_public_http_url
 18770  def model_page_get_files
 18833  def _cookie_header_to_dict
 18842  def crealitycloud_get_model_files
 18914  def snapmaker_get_model_files
 18985  def _download_model_page_platform
 19091  def _makerworld_token_for_user
 19103  def _makerworld_url_parts
 19118  def _dl_tag
 19126  def _dl_select
 19131  def _dl_target_dir
 19153  def _dl_existing_names
 19161  def _dl_file_name
 19165  def _dl_choices
 19189  def _thingiverse_list_files
 19209  def _dl_account_secret
 19221  def _dl_listing
 19254  def _normalize_download_url
 19264  def api_download_preview
 19309  def api_download_file
 20010  def _ensure_download_folder_registered
 20045  def save_download_history
 20061  def api_get_download_history
 20080  def api_clear_download_history
 20096  def api_get_file_data
 20129  def _follow_model_notes
 20152  def api_model_notes_get
 20167  def api_model_notes_put
 20192  def api_get_favorites
 20212  def api_toggle_favorite
 20250  def api_get_print_queue
 20268  def api_add_to_print_queue
 20303  def api_remove_from_print_queue
 20326  def api_reorder_print_queue
 20350  def api_presence_heartbeat
 20376  def api_presence_active
 20396  def _notif_kind
 20404  def api_get_notifications
 20432  def _register_toast_identity
 20450  def _send_windows_toast
 20475  def _toast_worker
 20485  def _send_native_notification
 20501  def _send_native_notification_now
 20530  def _server_t
 20545  def _webhook_emit
 20566  def _webhook_active
 20577  def _push_notify_async
 20584  def _push_wanted
 20598  def _normalize_dedup_key
 20603  def _dedupe_notifications_once
 20632  def api_create_notification
 20674  def api_mark_notification_read
 20694  def _notif_category
 20716  def _notif_source
 20740  def api_notifications_all
 20773  def api_notifications_clear_read
 20785  def api_mark_all_notifications_read
 20804  def api_delete_notification
 20821  def _project_effective_status
 20833  def api_get_projects
 20875  def api_create_project
 20908  def api_get_project
 20954  def api_update_project
 20985  def api_delete_project
 21021  def api_restore_project
 21054  def api_add_project_files
 21088  def api_update_project_file
 21161  def _acct_redact
 21170  def _acct_log
 21176  def _acct_json_shape
 21184  def _acct_probe
 21216  def _acct_extract_list
 21234  def _acct_deep_items
 21256  def _acct_ts
 21261  def _acct_first
 21269  def _acct_norm_thingiverse
 21287  def _acct_norm_makerworld
 21314  def _acct_norm_generic
 21365  def _acct_token_for
 21386  def _acct_run_candidates
 21424  def _acct_cands
 21472  def _load_mesh_for_conversion
 21570  def _feedback_repo
 21574  def _feedback_relay
 21580  def _feedback_load
 21592  def _feedback_save
 21599  def _feedback_status
 21612  def _feedback_public
 21626  def _gh_headers
 21634  def _feedback_refresh
 21668  def _feedback_find
 21674  def api_feedback_config
 21685  def api_system_modules
 21714  def _redact_secrets
 21728  def _get_ram_info
 21754  def _printers_tech_summary
 21777  def _collect_diagnostic_info
 21861  def build_diagnostic_zip_bytes
 21877  def _log_tail_counts
 21900  def _collect_health_info
 21972  def api_diagnostic_health
 21986  def _work_draft_path
 21995  def api_work_draft
 22037  def _files_manifest
 22044  def api_diagnostic_files
 22070  def api_diagnostic_files_repair
 22095  def api_export_logs
 22107  def api_export_logs_native
 22140  def api_logs_tail
 22180  def api_debug_session_status
 22186  def api_debug_session_enable
 22199  def api_get_settings
 22234  def api_undo_settings
 22248  def api_save_settings
 22367  def load_changelog
 22387  def api_get_suggestions
 22448  def api_onboarding_status
 22482  def api_onboarding_dismiss
 22495  def api_changelog_latest
 22521  def api_changelog_recent
 22542  def api_changelog_seen
 22556  def _fetch_expected_sha256
 22587  def _extract_release_notes_for_lang
 22607  def get_current_app_language
 22615  def get_current_version
 22621  def _release_age_minutes
 22630  def check_for_updates
 22721  def _find_real_content_dir
 22733  def _ps_quote
 22737  def _build_windows_relay_batch
 22799  def _unix_guard_prepare
 22811  def _sh_quote
 22815  def _unix_guard_check_block
 22845  def _version_from_name
 22850  def install_update
 23155  def _update_private_dir
 23165  def _update_url_allowed
 23173  def _update_forbidden
 23187  def _update_file_sha256
 23195  def download_update
 23254  def _check_for_updates_cached
 23269  def api_check_update
 23293  def api_get_version
 23302  def api_download_update
 23330  def api_install_update
 23359  def api_update_last_failure
 23368  def api_update_last_failure_dismiss
 23375  def api_get_printers
 23396  def _extract_bed_config
 23415  def api_add_printer
 23477  def api_discover_printers
 23520  def _klipper_fetch_job_thumbnail
 23540  def api_printer_job_thumb
 23568  def api_printer_status
 23623  def api_printer_upload
 23654  def api_printer_set_brand
 23678  def api_printer_set_power
 23707  def api_printer_camera_stream
 23752  def api_edit_printer
 23839  def api_delete_printer
 23862  def _bambuddy_base
 23876  def _bambuddy_get
 23883  def _bambuddy_clean_config
 23900  def _bambuddy_printer_id
 23907  def _bambuddy_status
 23961  def api_bambuddy_printers
 23994  def api_printer_camera_bambuddy
 24026  def _resolve_printer_camera
 24180  def _ensure_v086_tables
 24223  def _printer_status_cached
 24241  def _extract_jpeg
 24250  def _grab_mjpeg_frame
 24273  def _timelapse_grab_frame
 24343  def _compute_quality_drift
 24397  def api_printer_camera
 24414  def _fetch_moonraker_total_print_hours
 24428  def _serialize_maintenance_task
 24465  def api_printer_maintenance_list
 24522  def api_printer_maintenance_create
 24561  def api_printer_maintenance_reset
 24601  def api_printer_maintenance_update
 24640  def api_printer_maintenance_delete
 24658  def api_printer_add_hours
 24684  def api_printer_maintenance_due
 24733  def _ensure_workshop_tables
 24776  def _least_loaded_printer
 24790  def _num
 24815  def _cleanup_before_exit
 24843  def _desktop_relaunch_command
 24860  def _spawn_delayed_relaunch
 24881  def api_quit_app
 24909  def api_save_cache
 24955  def _visual_ollama_opts
 24960  def _visual_local_check
 24965  def _material_ref_block
 24970  def _autofill_actual_print_time
 25008  def _sosprint_status_with_timeout
 25022  def _sosprint_printer_env_block
 25145  def api_sos_print_gcode_analyze
 25183  def api_ollama_sos_print_questions
 25299  def api_ollama_sos_print_next_question
 25522  def _prepare_sosprint_photo_b64
 25534  def _save_sosprint_conversation_photo
 25552  def api_ollama_sos_print
 25780  def _sosprint_serialize_conversation
 25819  def api_sos_print_conversations_list
 25842  def api_sos_print_conversation_get
 25851  def api_sos_print_conversation_delete
 25879  def api_sos_print_conversation_photo
 25901  def api_sos_print_conversation_add_photo
 25926  def api_sos_print_conversation_resolve
 25958  def api_sos_print_conversation_reopen
 25968  def api_ollama_semantic_search
 26088  def _analyze_mesh_for_recommendation
 26122  def _get_profile_success_stats
 26164  def _build_slim_profiles_with_history
 26176  def _resolve_recommended_profile_id
 26186  def _profile_matches_printer
 26192  def _filter_profiles_by_selection
 26204  def _find_selected_filament_profile
 26215  def _build_filament_context_note
 26233  def _format_duration_fr
 26239  def _estimate_print_seconds
 26277  def _build_process_filament_note
 26296  def api_ollama_recommend_profile
 26417  def _pack_footprints_shelf
 26452  def _pack_footprints
 26480  def _get_polygon_footprint
 26489  def _pack_polygons
 26547  def api_nesting_arrange
 26650  def api_ollama_recommend_profile_batch
 26740  def _get_spoolman_slots
 26745  def _slot_usable_g
 26754  def _slot_needs_spool_change
 26760  def _get_spool_remaining_g
 26784  def _check_restock_for_files
 26825  def api_ai_restock_check
 26837  def _get_required_weight_for_file
 26873  def _compute_estimated_cost
 26950  def _get_material_for_file
 26971  def _compute_eco_estimate
 27013  def api_eco_estimate
 27024  def _get_bambu_ams_slots
 27063  def _get_manual_filament_slots
 27123  def _tigertag_lookup_email
 27165  def _tigertag_login_throttled
 27179  def tigertag_password_login
 27245  def _tigertag_server_extra_roots
 27269  def _tigertag_studio_platform_bases
 27279  def _tigertag_studio_candidate_roots
 27307  def _tigertag_studio_scan_tokens
 27388  def tigertag_auto_detect_studio
 27470  def api_filament_spools
 27529  def _shop_site_key
 27541  def _load_ofd_shops
 27555  def _merge_ofd_shops
 27579  def load_useful_links
 27583  def _load_useful_links_base
 27604  def api_links
 27623  def _low_stock_thresholds
 27637  def _is_low_stock
 27646  def _spool_search_query
 27657  def _brand_key
 27662  def _shop_brand_aliases
 27679  def _shop_matches_brand
 27697  def _brand_shop_query
 27712  def _spool_buy_info
 27747  def api_filament_buy_links
 27788  def _prev_month
 27796  def _report_period_bounds
 27814  def _monthly_report_data
 27822  def _report_data_range
 27885  def api_report_monthly
 27904  def api_report_period
 27930  def build_report_pdf_bytes
 28012  def api_report_export
 28025  def api_report_export_native
 28059  def api_spool_report
 28116  def _model_ref_from_url
 28131  def _parse_remote_dt
 28148  def _fingerprint
 28153  def _printables_fetch_state
 28187  def _makerworld_fetch_state
 28212  def _thingiverse_fetch_state
 28232  def _insert_notification_once
 28248  def _model_updates_collect
 28268  def _thingiverse_token_for
 28282  def _check_one_model_update
 28348  def _model_updates_run
 28379  def api_model_updates_check
 28393  def api_model_updates_list
 28420  def api_model_updates_dismiss
 28441  def _append_stock_aware_warnings
 28522  def _filament_info_for_file
 28587  def _shop_norm
 28592  def _shop_tokens
 28596  def _hex_to_color_group
 28628  def _build_spool_spec
 28657  def _eval_product
 28678  def _shop_http_get
 28689  def _shop_platform
 28703  def _shop_origin
 28709  def _shop_base
 28719  def _price_str
 28727  def _shop_search_shopify
 28760  def _html_text
 28765  def _prestashop_parse_html
 28787  def _page_availability
 28799  def _shop_search_prestashop
 28847  def _shop_search_woocommerce
 28872  def _check_shop
 28904  def load_filament_shops
 28917  def _search_spool_in_shops
 29046  def api_filament_shop_availability
 29060  def api_filament_low_stock
 29120  def _restock_threshold_g
 29128  def _restock_key
 29132  def _restock_collect_spools
 29177  def _restock_forecast_days
 29185  def _forecast_daily_use
 29224  def api_filament_restock
 29293  def api_filament_restock_flag
 29320  def api_filament_restock_snooze
 29347  def _bed_fit
 29365  def _append_bed_fit_warnings
 29419  def api_pre_print_check
 29512  def api_filament_compatibility
 29582  def _slot_matches_material
 29594  def api_filament_printable_files
 29644  def api_filament_printable_now
 29717  def api_list_tigertag_spools
 29765  def _spool_import_norm
 29771  def _spool_import_color_hex
 29796  def _spool_import_read_table
 29834  def _spool_import_to_float
 29847  def _spool_import_cell_text
 29857  def _spool_import_parse
 29924  def api_manual_spools_import_preview
 29946  def api_manual_spools_import
 29989  def _consume_filament_slot
 30012  def get_local_ip
 30063  def api_slicers_installed
 30077  def api_slicers_discover
 30111  def api_slicers_discover_decline
 30119  def pwa_manifest
 30154  def api_network_info
 30164  def api_ping
 30192  def get_remote_state
 30197  def _set_remote_state
 30202  def _get_cloudflared_path
 30235  def start_remote_access
 30338  def restart_remote_access
 30344  def _kill_orphan_cloudflared
 30367  def stop_remote_access
 30387  def api_qrcode
 30457  def api_remote_access
 30467  def api_remote_access_toggle
 30489  def _remote_start_kwargs
 30497  def _normalize_custom_remote_url
 30525  def api_remote_access_custom
 30547  def api_remote_access_disable_custom
 30564  def api_remote_access_configure
 30592  def api_remote_access_disable_fixed
```

## 4. `modules/` — modules Python séparés de `main.py`

Chaque module expose `init(globals())`, appelé par `main.py` une fois ses services définis (voir `modules/__init__.py`).

| Module | Lignes | Rôle | Routes déclarées |
|---|---|---|---|
| `modules/_gcode_diag.py` | 559 | Stellio — analyse d'un fichier G-code pour le diagnostic S.O.S Print. | — |
| `modules/_goo.py` | 288 | Lecture des fichiers .goo (imprimantes résine Elegoo / Anycubic Photon Mono, format « GOO » v3). | — |
| `modules/_hashing.py` | 22 | Empreintes non cryptographiques (clés de cache, identifiants de fichiers). | — |
| `modules/access_control.py` | 461 | Stellio — équipes, rôles et permissions (1.1.7). | `/api/team`, `/api/team/me`, `/api/team/members/<int:guest_id>/role`, `/api/team/permissions` … (+7) |
| `modules/account_platforms.py` | 729 | Stellio — Plateformes de comptes (Thingiverse, MakerWorld, Creality Cloud, Printables, Nexprint, Snapmaker) : likes et créations | `/api/account-models/overview`, `/api/account-models/<kind>`, `/api/account-models/sync`, `/api/account-models/debug` |
| `modules/ai_providers.py` | 366 | Stellio — hub des fournisseurs IA : registre, clés, aiguillage des appels (le code de chaque fournisseur est un plugin intégré) | `/api/ai/providers`, `/api/ai/provider-key`, `/api/ai/provider-key/delete`, `/api/ai/cloud-models` … (+1) |
| `modules/audit_log.py` | 258 | Stellio — journal d'audit général (1.1.7). | `/api/audit`, `/api/audit/export.csv` |
| `modules/auto_backup_routes.py` | 193 | Stellio — sauvegarde automatique : routes de configuration, liste, restauration | `/api/backup/auto/config`, `/api/backup/auto/config`, `/api/backup/auto/missed`, `/api/backup/auto/missed` … (+4) |
| `modules/auto_organize.py` | 486 | Stellio — règles d'auto-organisation de la bibliothèque (1.1.7). | `/api/organize/rules`, `/api/organize/rules`, `/api/organize/rules/<int:rid>`, `/api/organize/preview` … (+3) |
| `modules/backup_restore.py` | 578 | Stellio — Sauvegarde : export, import, restauration, planification automatique (helpers) | `/api/backup/export`, `/api/backup/export-native`, `/api/backup/import` |
| `modules/collections_sets.py` | 302 | Stellio — collections de modèles (v1.1.3) | `/api/collections`, `/api/collections/<int:cid>`, `/api/collections/save`, `/api/collections/delete` … (+5) |
| `modules/compat.py` | 267 | Stellio — tests de compatibilité modèle ↔ imprimante (1.1.7). | `/api/compat/model`, `/api/compat/printers`, `/api/compat/printers/<int:pid>` |
| `modules/extras131.py` | 902 | Stellio 1.3.1 — étiquettes QR (bobines, bacs de pièces), commandes en ligne (WooCommerce / Shopify → projets), slicer sans interface. | `/api/fs/browse`, `/api/labels/spools`, `/api/labels/parts`, `/api/labels/data` … (+18) |
| `modules/failure_stats.py` | 165 | Stellio — statistiques des échecs d'impression : « pourquoi mes impressions ratent » (v1.1.3) | `/api/failure-stats` |
| `modules/federation.py` | 383 | Stellio — fédération minimale entre instances publiques (v1.2.4). | `/api/federation/feed`, `/api/federation/thumb/<tid>`, `/api/federation/settings`, `/api/federation/shareable` … (+3) |
| `modules/feedback.py` | 429 | Stellio — suggestions et signalements envoyés comme issues GitHub | `/api/feedback/submit`, `/api/feedback/media`, `/api/feedback/requests`, `/api/feedback/request/<int:number>` … (+3) |
| `modules/filament_spools.py` | 249 | Stellio — stocks de bobines manuelles et affectation d'une bobine à un fichier (1.2.1). | `/api/files/assign-filament`, `/api/files/filament-assignment`, `/api/files/unassign-filament`, `/api/filament/manual` … (+3) |
| `modules/filament_weighing.py` | 261 | Stellio — pesées de bobines (TigerTag, pesée manuelle) et prévision de rupture de filament | `/api/filament/forecast`, `/api/filament/weigh-sync`, `/api/filament/weigh`, `/api/filament/weighings` |
| `modules/file_origin_delete.py` | 473 | Stellio — Origine du modèle (lien, auteur, licence, notes) et suppression de fichiers | `/api/files/origin`, `/api/files/origin`, `/api/files/license-info`, `/api/files/delete` … (+1) |
| `modules/gcode_archive.py` | 563 | Stellio — Archive G-code d'un projet | `/api/projects/<int:project_id>/gcodes`, `/api/gcodes`, `/api/files/gcodes`, `/api/files/gcode-estimate` … (+8) |
| `modules/install_sync.py` | 344 | Synchronisation de l'installation avec l'arborescence prévue (manifest.json). | — |
| `modules/integrity_check.py` | 333 | Stellio — Vérification d'intégrité des fichiers (état, progression, annulation) | `/api/integrity/check`, `/api/integrity/cancel`, `/api/integrity/progress` |
| `modules/intelligence.py` | 508 | Stellio Intelligence (v1.1.7) — recommandation de réglages et causes probables d'échec, apprises de TES impressions notées. | `/api/intelligence/feedback`, `/api/intelligence/feedback/add`, `/api/intelligence/overview`, `/api/intelligence/recommend` … (+1) |
| `modules/job_manager.py` | 299 | Stellio — gestionnaire central des tâches de fond (1.1.7). | `/api/jobs`, `/api/jobs/<job_id>`, `/api/jobs/<job_id>/cancel`, `/api/jobs/<job_id>/pause` … (+1) |
| `modules/license_watch.py` | 198 | Stellio — alertes d'expiration de licence (1.1.7). | `/api/licenses/expiring`, `/api/files/license-expiry` |
| `modules/login_log.py` | 151 | Stellio — journal des connexions (1.1.6) : qui s'est connecté, quand, depuis quelle adresse, et les tentatives échouées. | `/api/auth/log` |
| `modules/migrations.py` | 224 | Stellio — migrations de base de données versionnées (1.1.7). | `/api/db/migrations` |
| `modules/model_diff.py` | 326 | Stellio — diff 3D visuel entre deux versions d'un modèle (1.1.7). | `/api/model-diff` |
| `modules/model_facts.py` | 328 | Stellio — faits sur chaque modèle (1.4.5). | `/api/facts/status`, `/api/facts/build`, `/api/facts/slicer-check` |
| `modules/model_lighten.py` | 145 | Stellio — version allégée d'un STL volumineux (1.1.7). | `/api/files/lighten` |
| `modules/model_versions.py` | 338 | Stellio — versions d'un modèle (v1.1.3) | `/api/versions`, `/api/versions/save`, `/api/versions/restore`, `/api/versions/delete` … (+2) |
| `modules/open_filament_db.py` | 446 | Stellio — catalogue Open Filament Database (OFD) | `/api/ofd/status`, `/api/ofd/refresh`, `/api/ofd/import-file`, `/api/ofd/search` … (+4) |
| `modules/openprinttag.py` | 817 | Stellio — OpenPrintTag (étiquettes NFC de bobines, standard ouvert de Prusa Research, licence MIT) | `/api/openprinttag/decode`, `/api/openprinttag/import`, `/api/openprinttag/export/<int:spool_id>`, `/api/openprinttag/aux` |
| `modules/part_dossier.py` | 143 | Stellio — fiche pièce (1.1.7) : tout ce que Stellio sait d'un modèle, sur une seule page. | `/api/part-dossier` |
| `modules/plugin_host.py` | 566 | Stellio — plugins intégrés (1.1.7). | — |
| `modules/plugin_security.py` | 474 | Stellio — durcissement des plugins externes (1.1.8) : signature, audit automatique, restrictions. | `/api/plugins/security` |
| `modules/plugins.py` | 1208 | Stellio — plugins et SDK (1.1.7). | `/api/plugins`, `/api/plugins/features`, `/api/plugins/install`, `/api/plugins/log` … (+7) |
| `modules/print_check.py` | 338 | Stellio — vérification avant impression et orientation conseillée (1.1.7). | `/api/print-check`, `/api/print-check/oriented` |
| `modules/print_enrich.py` | 226 | Stellio — historique d'impression enrichi (1.1.7) : températures réelles et version du slicer. | `/api/history/<int:hid>/enrich`, `/api/history/enrich-all`, `/api/history/<int:hid>/details` |
| `modules/print_events.py` | 182 | Stellio — surveillance des imprimantes : source des évènements d'impression (1.1.7). | — |
| `modules/print_gcode_archive.py` | 201 | Stellio — archive du G-code réellement imprimé, rattachée à une ligne de l'historique de fabrication (1.1.7). | `/api/print-history/<int:hid>/gcode`, `/api/print-history/<int:hid>/gcode`, `/api/print-history/<int:hid>/gcode/download`, `/api/print-history/<int:hid>/gcode` |
| `modules/print_session.py` | 831 | Stellio — suivi des sessions d'impression (v1.0.4). | `/api/printers/<int:pid>/meter/test`, `/api/printers/meters/live`, `/api/energy/summary`, `/api/energy/sessions/<int:sid>` |
| `modules/print_traceability.py` | 444 | Stellio — traçabilité d'impression : modèle → version → profil de slicer → résultat (v1.1.6 ; empreinte du profil de slicer : v1.1.7) | `/api/trace/model`, `/api/trace/overview`, `/api/trace/link`, `/api/trace/entry` |
| `modules/printer_dispatch.py` | 185 | Stellio — répartition intelligente des tâches d'impression entre les imprimantes | `/api/dispatch/suggestions`, `/api/dispatch/apply` |
| `modules/printers_extra.py` | 322 | Stellio — imprimantes Duet (RepRapFirmware) et Repetier-Server (v1.1.3) | — |
| `modules/production_flow.py` | 475 | Stellio — flux de production assisté (1.1.8) : proposer → valider (humain) → envoyer → vérifier le résultat. | `/api/production`, `/api/production/propose`, `/api/production/<int:rid>/validate`, `/api/production/<int:rid>/send` … (+2) |
| `modules/public_api.py` | 836 | Stellio — API publique, partie 1 (v1.1.7) : jetons d'accès, routes /api/v1 réduites, documentation OpenAPI, journal. | `/api/tokens`, `/api/tokens`, `/api/tokens/<int:tid>`, `/api/tokens/log` … (+2) |
| `modules/report_csv.py` | 120 | Stellio — export CSV du bilan d'impression (1.2.2). | `/api/reports/period.csv` |
| `modules/session_manager.py` | 198 | Stellio — sessions actives : liste, révocation d'une session ou de toutes les autres (1.1.7). | `/api/sessions`, `/api/sessions/<sid>/revoke`, `/api/sessions/revoke-others` |
| `modules/shape_search.py` | 348 | Stellio — recherche géométrique « pièces similaires » (1.1.7). | `/api/similar`, `/api/similar/status`, `/api/similar/skipped`, `/api/similar/skipped/retry` … (+1) |
| `modules/slicer_defaults.py` | 365 | Valeurs de repli (réglages de procédé) pour un profil dont le profil parent est introuvable : relevées sur un projet réel de la famille Orca. | — |
| `modules/slicer_import.py` | 579 | Stellio — Profils de slicer : lecture, normalisation, import (base de slicer_profiles) | — |
| `modules/slicer_profiles.py` | 421 | Stellio — profils de slicer (import, affectation, détection automatique, synchronisation) | `/api/slicer-profiles`, `/api/slicer-profiles/import`, `/api/slicer-profiles/import-json`, `/api/slicer-profiles/<profile_id>/printer` … (+4) |
| `modules/slicer_project.py` | 562 | Stellio — projet 3MF temporaire pour l'envoi au slicer. | — |
| `modules/slicer_schema.py` | 311 | Clés dont la valeur est un tableau dans un projet 3MF de la famille Orca (relevé sur des projets réels). | — |
| `modules/sosprint_helpers.py` | 705 | Stellio — S.O.S Print : conversations, cas de référence, réglages | — |
| `modules/svg_library.py` | 348 | Stellio — Bibliothèque SVG | `/api/svg-library/status`, `/api/svg-library`, `/api/svg-library/refresh`, `/api/svg-library/raw` … (+1) |
| `modules/thumb_recent.py` | 54 | Dernières miniatures générées (fonction pure, v1.1.4 / publiée en 1.2.6). | — |
| `modules/tigertag.py` | 337 | Stellio — inventaire TigerTag (session Firebase, références, étiquettes) | — |
| `modules/trash_core.py` | 244 | Stellio — Corbeille : enregistrement, purge et restauration (cœur utilisé par les suppressions) | — |
| `modules/trash_routes.py` | 201 | Stellio — corbeille (liste, restauration, purge) | `/api/trash/items`, `/api/trash/restore`, `/api/trash/purge`, `/api/trash` |
| `modules/workshop_logs.py` | 493 | Stellio — séchage des bobines, calibrations et pièces d'usure (1.2.2) | `/api/filament/drying`, `/api/filament/drying`, `/api/filament/drying/<int:event_id>`, `/api/filament/drying/due` … (+10) |
| `modules/workshop_watch.py` | 250 | Stellio — Surveillance atelier : maintenance prédictive, dérive, alertes d'impression | — |

## 5. `bundled_plugins/` — plugins intégrés

| Dossier | Identifiant | Version | Nom | Fichiers Python |
|---|---|---|---|---|
| `bundled_plugins/administration/` | `administration` | 1.0.0 | Administration | `admin_console.py` |
| `bundled_plugins/ai-anthropic/` | `ai-anthropic` | 1.0.0 | Claude (Anthropic) | `ai_anthropic.py` |
| `bundled_plugins/ai-assistant/` | `ai-assistant` | 1.0.0 | Assistant IA | `ai_features.py`, `fab_assistant.py`, `library_assistant.py`, `photo_search.py` |
| `bundled_plugins/ai-gemini/` | `ai-gemini` | 1.0.0 | Gemini (Google) | `ai_gemini.py` |
| `bundled_plugins/ai-ollama/` | `ai-ollama` | 1.0.0 | Ollama (IA locale) | `ai_ollama.py` |
| `bundled_plugins/ai-openai/` | `ai-openai` | 1.0.0 | ChatGPT (OpenAI) | `ai_openai.py` |
| `bundled_plugins/bigprint/` | `bigprint` | 1.0.0 | BigPrint | `bigprint_i18n.py`, `bigprint_tool.py` |
| `bundled_plugins/digest/` | `digest` | 1.0.0 | Résumé périodique | `digest.py` |
| `bundled_plugins/file-tools/` | `file-tools` | 1.0.0 | Outils de fichiers 3D | `file_convert.py`, `merge_3mf.py` |
| `bundled_plugins/mqtt/` | `mqtt` | 1.0.0 | MQTT / Home Assistant | `mqtt_publisher.py` |
| `bundled_plugins/obico/` | `obico` | 1.0.0 | Obico | `obico.py` |
| `bundled_plugins/plate-studio/` | `plate-studio` | 1.0.0 | Atelier plateau | `plate_studio.py` |
| `bundled_plugins/push-notify/` | `push-notify` | 1.0.0 | Notifications push | `push_notify.py` |
| `bundled_plugins/resin/` | `resin` | 1.1.0 | Résine | `resin_inventory.py`, `resin_printers.py`, `resin_usage.py` |
| `bundled_plugins/sharing/` | `sharing` | 1.0.0 | Partage & synchro | `community.py`, `library_sync.py`, `profile_share.py`, `remote_instances.py`, `share_link.py` |
| `bundled_plugins/spoolman/` | `spoolman` | 1.0.0 | Spoolman | `spoolman.py` |
| `bundled_plugins/stellio-pro/` | `stellio-pro` | 1.0.0 | Stellio Pro | `accounting_zip.py`, `clients.py`, `energy_tariff.py`, `material_needs.py`, `order_tracking.py`, `parts_stock.py`, `pro_orders.py`, `pro_quotes.py`, `production_planning.py`, `quote_portal.py` |
| `bundled_plugins/timelapse/` | `timelapse` | 1.0.0 | Timelapse | `timelapse.py` |
| `bundled_plugins/usb-printers/` | `usb-printers` | 1.0.0 | Imprimantes USB | `usb_printers.py` |
| `bundled_plugins/webhooks/` | `webhooks` | 1.0.0 | Webhooks sortants | `webhooks.py` |

## 6. `interface/` — fichiers du navigateur

| Fichier | Lignes |
|---|---|
| `interface/api_tokens.js` | 88 |
| `interface/assistant.js` | 128 |
| `interface/federation.html` | 57 |
| `interface/filament_tags.js` | 216 |
| `interface/index.html` | 6111 |
| `interface/loginlog.js` | 38 |
| `interface/management.js` | 371 |
| `interface/paged.js` | 217 |
| `interface/planning.js` | 248 |
| `interface/script.js` | 30435 |
| `interface/style.css` | 11534 |
| `interface/suite.js` | 1718 |
| `interface/sw.js` | 72 |
| `interface/trace.js` | 189 |
| `interface/v113.js` | 580 |

### Pages et fenêtres de `interface/index.html`

```
   668  page-dashboard
  1042  page-library
  1052  page-stats
  1153  page-projects
  1181  page-management
  1189  page-print-queue
  1210  page-gallery
  1232  page-timelapses
  1241  page-printed
  1264  page-history
  1336  page-filters
  1362  page-filters-size-min
  1363  page-filters-size-max
  1372  page-settings
  2975  page-repair
  3041  page-trace
  3050  page-plugin-view
  3054  page-plugins
  3061  page-suite
  3068  page-planning
  3103  modal-planning-settings
  3110  page-bigprint
  3233  page-converter
  3325  page-sosprint
  3601  page-acct-likes
  3611  page-acct-creations
  3621  page-printers
  3636  page-resin
  3639  page-spoolman
  3839  modal-select-type
  3861  modal-backup-options
  3912  modal-local-manual
  3938  modal-smb
  3983  modal-nfs
  4020  modal-slicer-import-assign
  4039  modal-slicer
  4100  modal-merge3mf
  4138  modal-nesting
  4197  modal-confirm
  4215  modal-3d-viewer
  4278  modal-partners
  4290  modal-feedback-code
  4322  modal-feedback-code-view
  4339  modal-feedback
  4417  modal-about
  4485  modal-trash
  4509  modal-journal
  4534  modal-shortcuts
  4574  modal-source-types
  4603  modal-rename-source
  4627  modal-filters
  4821  modal-tag-manager
  4871  modal-bulk-tag
  4901  modal-download
  5112  modal-add-remote-instance
  5147  modal-add-printer
  5424  modal-already-printed
  5457  modal-file-actions
  5579  modal-file-metadata
  5589  modal-print-photos
  5621  modal-photo-source
  5644  modal-share-file
  5681  modal-move-file
  5710  modal-delete-file
  5728  modal-rename-file
  5750  modal-split-plates
  5788  modal-duplicates
  5823  modal-qrcode-remote
  5876  modal-qrcode-apk
  5922  modal-whats-new
  5953  modal-bulk-rename
  6024  modal-repair-diff
  6089  modal-bp-picker
```

### Fonctions de premier niveau de `interface/script.js`

```
    66  detectBrowserLang
   283  installStellioApp
   295  _getCsrfCookie
   318  window.fetch
   345  _isBigPrintPath
   346  _dedupeFilesByPath
   368  _fileCountLabel
   373  rebuildFilteredFiles
   404  _typeFilterTotal
   409  hasActiveFilters
   415  clearSearchAndFilters
   446  _hoverThrottleSet
   453  translateSortOptions
   461  translateAuthFields
   505  loadAppConfig
   522  _fetchServerBootId
   530  _checkServerRestarted
   541  startServerRestartWatcher
   549  watchServerRestartFast
   559  balanceSettingsColumns
   580  applyServerEditionUI
   598  applyAllowedSourceTypes
   621  openLocalManualModal
   654  exportBackup
   672  runBackupExport
   730  importBackup
   770  showConfirmDialog
   812  showUpdateFailureNotice
   849  showBackupRestartPopup
   870  initKofiButton
   883  _fbT
   889  _fbStatusLabel
   894  _fbTypeLabel
   899  _fbFmtDate
   904  openFeedbackOnGithub
   910  _fbNewReplyBadge
   918  _fbUpdateBadge
   926  _fbSaveDraft
   937  _fbLoadDraft
   948  _fbUpdateCounters
   953  _fbShowError
   959  switchFeedbackTab
   967  openFeedbackModal
  1006  _fbValidate
  1017  _fbCodeTotal
  1018  _fbCodeRender
  1046  _fbCodeClear
  1047  _fbCodeError
  1048  openFeedbackCodeEditor
  1065  saveFeedbackCode
  1080  viewFeedbackCode
  1088  copyFeedbackCode
  1103  _fbMediaKind
  1110  _fbMediaSize
  1111  _fbMediaAdd
  1125  _fbMediaRender
  1155  _fbMediaClear
  1156  _fbMediaWire
  1171  _fbMediaUploadAll
  1187  submitFeedback
  1259  openPrefilledIssue
  1268  loadFeedbackList
  1305  closeFeedbackDetail
  1311  openFeedbackDetail
  1362  sendFeedbackReply
  1402  closeFeedbackRequest
  1418  removeFeedbackRequest
  1434  checkFeedbackUpdatesOnStartup
  1452  checkModulesOnStartup
  1477  openBackupSettings
  1489  _loadDashboardBackups
  1537  dashboardBackupNow
  1552  _loadDashboardIssues
  1590  dashboardOpenIssue
  1599  _abT
  1605  _abFmtDate
  1610  _abFmtSize
  1615  autoBackupToggleFields
  1624  _abFillWeekdays
  1633  _abRenderFolder
  1642  _abRenderStatus
  1653  loadAutoBackupSettings
  1673  _abCollectInclude
  1679  saveAutoBackupSettings
  1712  autoBackupBrowseFolder
  1728  autoBackupResetFolder
  1736  runBackupNow
  1759  checkMissedBackupOnStartup
  1796  loadBackupList
  1842  restoreBackupFromList
  1868  deleteBackupFromList
  1890  startIntegrityCheck
  1932  pollIntegrityProgress
  1953  updateIntegrityUI
  1968  renderIntegrityResults
  1993  deleteFileFromIntegrity
  2017  repairFileFromIntegrity
  2057  isTypingContext
  2064  _getGridColumnCount
  2078  _updateKeyboardFocusVisual
  2090  setupKeyboardShortcuts
  2211  setupHoverDelegation
  2263  populateLanguageSelectors
  2294  window.handleThumbnailError
  2323  generateVisibleThumbnails
  2382  _applyTextSize
  2387  _applyColorblind
  2391  window.setTextSize
  2396  window.setColorblindMode
  2402  window.toggleHighContrast
  2407  window.toggleReduceMotion
  2412  _checkSettingsUndoAvailable
  2422  window.undoLastSettingsChange
  2439  window.requestThumbGeneration
  2506  refreshFileThumbnail
  2531  window.requestMetadataAnalysis
  2573  _showStockWarningToast
  2581  checkFavoritesRestock
  2593  _refreshFavoritesRestockBadge
  2607  loadFavorites
  2620  loadSeenFiles
  2631  _setFavoriteStarDom
  2642  _removeCardFromFavoritesView
  2648  _inFavoritesView
  2649  window.toggleFavorite
  2706  window.purgeDeletedFromLibrary
  2721  loadPrintQueueSet
  2734  updatePrintQueueCount
  2744  window.togglePrintQueue
  2776  loadPrintQueue
  2785  renderPrintQueue
  2823  setupPrintQueueDragDrop
  2845  persistPrintQueueOrder
  2869  updateFavoritesCount
  2877  toggleFavoritesFilter
  2924  window.toggleFavoritesFilterFromNav
  2957  decompressFile
  2980  extractArchiveEntry
  3007  showDecompressConfirmToast
  3022  window.dismissDecompressToast
  3031  window.confirmArchiveCleanup
  3063  _b64encodeUtf8
  3066  _b64decodeUtf8
  3070  prefillRememberedLogin
  3087  _isSessionConfirmed
  3090  _markSessionConfirmed
  3093  _clearSessionConfirmed
  3097  showAutoLoginConfirm
  3119  checkAuth
  3151  showPanel
  3158  showApp
  3236  checkWhatsNew
  3252  dismissWhatsNew
  3266  _syncAppHeight
  3281  loadDashboard
  3319  _loadOnboardingChecklist
  3350  window._runOnboardingAction
  3354  window.dismissOnboardingChecklist
  3363  _getStoredDashboardConfig
  3374  _normalizeDashboardConfig
  3380  _paintDashboardConfig
  3399  applyDashboardConfig
  3437  _getCurrentDashboardOrder
  3441  _getCurrentDashboardHidden
  3447  _saveDashboardConfig
  3466  _widgetLabel
  3471  _renderHiddenWidgetsPanel
  3490  window.hideDashboardWidget
  3495  window.showDashboardWidget
  3500  window.toggleDashboardEditMode
  3522  _setupDashboardDragAndDrop
  3562  _loadDashboardSos
  3595  _loadDashboardFavorites
  3628  _loadDashboardGcodes
  3658  window.openGcodeDetails
  3718  _loadDashboardProjects
  3745  _isProjectDone
  3749  _loadDashboardDoneProjects
  3785  _dashGalleryStop
  3789  _dashGalleryStart
  3801  _dashGalleryGo
  3812  window.dashboardGalleryStep
  3818  window.dashboardGalleryOpen
  3823  _loadDashboardGallery
  3866  _quoteDateLabel
  3872  _loadDashboardQuotes
  3919  _quoteLabels
  3947  _quoteDiscountCalc
  3955  _quoteApplyTotals
  3978  _quoteParseMoney
  3983  _quoteLongDate
  3987  _quoteFormOverlay
  4009  _quoteFetchPayload
  4015  _quoteBaseValues
  4028  window.openQuoteEditModal
  4097  window.openQuoteInvoiceModal
  4175  _quoteStatusLabel
  4176  _quoteTypeLabel
  4177  _isoOffset
  4181  _isoToLong
  4182  _isoToShort
  4185  _quoteClientsLoad
  4198  _quoteClientDetails
  4205  _quoteClientInfo
  4212  _quotePost
  4218  _quoteRefreshViews
  4222  window.setQuoteStatus
  4230  window.openQuoteRowMenu
  4258  window.openQuoteDepositModal
  4329  window.openQuoteCreditModal
  4381  window.openQuoteEmailModal
  4454  window.openClientsModal
  4470  _clientsRenderList
  4493  window._clientsImport
  4499  window._clientsRenderForm
  4555  window.openAccountingExportModal
  4586  _collectSmtpSettings
  4593  loadSmtpSettings
  4606  window.saveSmtpSettings
  4610  window.testSmtp
  4619  _ordersApi
  4625  _orderStatusLabel
  4628  window.openOrdersModal
  4643  _ordersRender
  4691  _orderMarginHtml
  4703  window._orderAdd
  4714  window._orderSet
  4719  window._orderTrack
  4791  window._orderDelete
  4798  loadWorkshopSettings
  4807  window.saveWorkshopSettings
  4817  _renderQuoteHistory
  4861  window.openQuoteHistoryModal
  4886  window.openQuotePdf
  4911  window.downloadStoredQuote
  4936  window.deleteStoredQuote
  4954  _loadDashboardTimelapses
  4993  _loadDashboardMqtt
  5032  window.openMqttEntitiesModal
  5088  _loadDashboardStats
  5113  _loadDashboardMaintenance
  5149  _loadDashboardQueue
  5177  _loadDashboardDownloads
  5210  _loadDashboardInstances
  5242  _loadDashboardAccounts
  5294  _loadDashboardUpdate
  5313  _filamentSwatchStyle
  5323  _renderDashboardUpdate
  5339  _loadDashboardSuggestions
  5395  goToFileInLibrary
  5410  loadNotifications
  5429  _updateNotifBadge
  5436  _notifText
  5452  _renderNotifList
  5483  _formatRelativeTime
  5491  window.toggleNotificationPanel
  5515  window.handleNotificationClick
  5528  window.openAllNotifications
  5534  window.markAllNotificationsRead
  5544  window.deleteNotificationItem
  5554  createNotification
  5569  startNotificationPolling
  5576  _getPresenceClientId
  5589  _currentPageName
  5593  _sendPresenceHeartbeat
  5614  _renderPresenceIndicator
  5630  startPresence
  5637  isFileViewedByOther
  5644  updateBrowserNotifStatus
  5662  window.requestBrowserNotifPermission
  5670  maybeFireBrowserNotifications
  5689  getTourSteps
  5766  window.startTour
  5774  _tourDemoThumb
  5779  _tourDemoData
  5795  _tourAddDemoCard
  5814  _tourRemoveDemo
  5821  _tourOpenDemoModal
  5841  _showTourStepAt
  5874  _isTourTargetVisible
  5880  _positionTourStep
  5922  window.nextTourStep
  5926  window.prevTourStep
  5930  window.skipTour
  5934  endTour
  5945  _markWhatsNewSeen
  5954  maybePromptAddSource
  5981  window.closeAddSourcePrompt
  5982  window.confirmAddSourcePrompt
  5987  maybeAutoStartTour
  5996  _staticCommands
  6010  _navCommands
  6026  _fileCommands
  6041  _tagCommands
  6062  _filamentCommands
  6076  _slicerProfileCommands
  6090  _loadCommandPaletteCaches
  6105  _filterAndScore
  6113  _rebuildCommandResults
  6160  _highlightSelectedCommand
  6167  _executeCommand
  6174  window.openCommandPalette
  6184  window.closeCommandPalette
  6207  _loadDashboardPrinters
  6255  _stopDashboardCameras
  6264  _renderDashboardCameras
  6312  _ensureModal
  6326  _closeCameraPopup
  6332  openCameraPopup
  6367  openCameraPicker
  6403  _loadDashboardHistory
  6432  _ensureLowStockThresholds
  6449  _isLowStockUI
  6456  loadLowStockSettings
  6469  window.saveLowStockSettings
  6498  _loadDashboardStock
  6548  _restockKeyOf
  6552  window.toggleRestockFlag
  6569  _loadDashboardRestock
  6621  _restockLabel
  6626  window.restockOrder
  6633  window.restockSnooze
  6653  _recentAdded
  6654  _recentRank
  6655  _recentFilesTop
  6656  _recentSignature
  6657  _recentTrackNewFiles
  6674  _loadDashboardRecentFiles
  6707  _ensureBigPrint
  6729  showToast
  6746  showProgressToast
  6774  postFormWithProgress
  6796  showUndoToast
  6842  showGenericUndoToast
  6938  checkSpoolmanAutoDiscovery
  6970  checkSlicerDefaultDiscovery
  6980  showSlicerDefaultPopup
  7056  checkAccountsStatusOnStartup
  7091  startAutoFileMonitor
  7130  escapeHtml
  7136  escapeJs
  7146  formatSize
  7152  openLinksModal
  7189  openModal
  7195  loadSourceSuggestions
  7242  closeModal
  7250  pickPhoto
  7287  loadFileMetadata
  7298  addSource
  7317  loadRemoteInstances
  7334  discoverRemoteInstances
  7366  addDiscoveredRemoteInstance
  7374  _renderRemoteInstances
  7398  copyLocalPeerKey
  7407  openAddRemoteInstanceModal
  7452  pingRemoteInstance
  7469  deleteRemoteInstance
  7481  sendFileToRemoteInstance
  7499  _openSendToInstancePicker
  7531  _doSendToRemoteInstance
  7535  _sendToRemoteInstanceNow
  7551  _openRemoteFolderPicker
  7641  loadSources
  7653  renderSources
  7664  window.openSourceTypes
  7678  window.toggleAllSourceTypes
  7683  window.saveSourceTypes
  7708  window.editSourceName
  7719  showConfirmModal
  7732  deleteSource
  7763  _kickFileAnalysis
  7774  loadFiles
  7850  warnUnavailableSources
  7857  pollScanProgress
  7931  updateScanBadge
  7949  showScanBadge
  7969  hideScanBadge
  7981  updateFooterCounts
  8006  _detailSortFn
  8026  _folderFilesSort
  8031  _headerSortValue
  8035  refreshFilePrintColumns
  8058  _detailDate
  8063  _detailDuration
  8080  buildDetailsHeader
  8109  applySorting
  8145  _applyThumbPausedUI
  8159  toggleThumbPause
  8170  startThumbProgressMonitor
  8242  _applySourceMap
  8252  _markNetworkSourcesDown
  8258  loadSourceStatus
  8280  _sourceStateHtml
  8284  _refreshSourceBadges
  8294  _loadDashboardSources
  8302  _renderDashboardSources
  8348  _fileInfoFetchMeta
  8368  _fileInfoLoadCostSettings
  8389  window.openFileInfoModal
  8696  renderFileCard
  8789  window.toggleSelectionMode
  8804  window.toggleFileSelection
  8826  window.selectAllFiles
  8832  updateSelectionCount
  8838  _stockConfirmMessage
  8842  _batchSpoolStep
  8912  _slicerBatchPost
  8926  window.sendSelectedToSlicer
  8953  window.deleteSelectedFiles
  8996  _pollRegeneratedThumbs
  9040  window.regenSelectedThumbnails
  9073  buildLibraryEmptyStateHTML
  9103  _libFolderCollapsed
  9104  _libFolderSave
  9124  renderFiles
  9184  buildFolderBlock
  9208  armMoreSentinel
  9235  renderChunk
  9275  window._libRenderEnsure
  9291  startPendingThumbPolling
  9337  startThumbnailGeneration
  9343  processBatch
  9384  updateFileThumbnail
  9408  startThumbAutoRefresh
  9444  startThumbFailureMonitor
  9465  showThumbSummaryModal
  9518  loadTags
  9529  renderTagFilters
  9540  updateSidebarCounts
  9554  openTagModal
  9557  openTagManagerModal
  9616  createGlobalTag
  9647  applyTagsToFile
  9676  openBulkTagModal
  9693  openBulkRenameModal
  9712  _toggleBulkRenameFields
  9718  _computeBulkRenameName
  9746  window.updateBulkRenamePreview
  9768  window.applyBulkRename
  9814  applyTagsToSelection
  9844  window.deleteTag
  9872  window.editTag
  9897  updateThingiverseFooterStatus
  9904  _fillDownloadSources
  9920  loadDownloadSources
  9943  openDownloadModal
  9956  chooseDownloadFiles
  9998  handleDownload
 10026  startDownload
 10077  createDownloadToast
 10090  updateDownloadToast
 10107  removeDownloadToast
 10117  reorganizeDownloadToasts
 10128  cancelDownload
 10141  window.openCreateFolderModal
 10282  window.browseDownloadLocation
 10297  _factsFilterFromDom
 10304  _factsFilterToDom
 10312  _filterByFacts
 10332  refreshFactsStatus
 10340  runFactsIndex
 10363  _filterByAdvancedFilters
 10382  applyFilters
 10402  toggleAstuceSubmenu
 10415  openFiltersModal
 10437  applyFiltersFromModal
 10476  resetFilters
 10520  renderSmartCollections
 10536  window.toggleSmartCollection
 10543  _loadSavedFilters
 10551  _persistSavedFilters
 10555  renderSavedFiltersList
 10572  window.saveCurrentFilterSet
 10595  window.applySavedFilterSet
 10619  window.deleteSavedFilterSet
 10625  renderFilterTagsModal
 10646  openFileWith
 10672  _fillPrinterSlicerSelect
 10685  _slicerLabelFor
 10690  _refreshSlicerPrinterHint
 10712  sendToSlicer
 10731  _loadSlicerQuickEstimate
 10772  _runPrePrintCheck
 10796  _loadProcessProfileSelect
 10834  _spoolDotHex
 10838  _spoolDotGradient
 10845  _spoolDotStyle
 10852  _slicerSpoolRefresh
 10878  _slicerSpoolRenderOptions
 10887  window.filterSlicerSpools
 10890  _loadSlicerSpoolBox
 10923  window.onSlicerSpoolChange
 10950  recenterViewerCamera
 10959  disposeViewer3D
 11019  _sourceUnavailableReason
 11037  showSourceUnavailablePopup
 11060  open3DViewer
 11085  sendViewerFileToSlicer
 11093  updatePlateNavUI
 11110  goToPlate
 11118  close3DViewer
 11143  makeAxisLabelSprite
 11165  buildAxisGizmo
 11189  _getViewerOrientationMatrix
 11201  setViewerOrientation
 11231  computeOverhangVertexColors
 11274  _scoreMeshOrientation
 11324  computeOrientationSuggestions
 11356  suggestBestOrientation
 11393  _explainOrientationSuggestion
 11419  _applySuggestedOrientation
 11430  toggleOverhangView
 11442  _viewerLiftRGB
 11449  _viewerLiftColorArray
 11460  _syncViewerColorAttr
 11468  _createViewerRenderer
 11488  load3DModel
 11665  loadSlicerSettings
 11706  _profileTypeMeta
 11714  loadSlicerProfiles
 11729  showSlicerAutoImportPopup
 11775  filterSlicerProfiles
 11780  filterSlicerProfilesByType
 11785  _populatePrinterSelects
 11811  _populateMaterialSelects
 11846  renderSlicerProfiles
 11919  reassignSlicerProfilePrinter
 11933  confirmSlicerProfileMatch
 11937  reassignSlicerProfileType
 11952  importSlicerProfiles
 11977  _confirmSlicerImportWithoutPrinters
 11990  window.openSlicerProfileFilePicker
 11998  window.openSlicerImportAssignModal
 12022  confirmSlicerImportAssign
 12072  autoDetectSlicerProfiles
 12101  importSlicerProfileJson
 12129  saveSlicerProfilesWatchDir
 12163  refreshSlicerProfiles
 12187  deleteSlicerProfile
 12206  _t3
 12214  requestProfileRecommendation
 12252  _fmtDurationSec
 12260  renderProfileSuggestions
 12299  _useSuggestedProfile
 12318  _refineSuggestionTime
 12353  renderProfileRecommendation
 12383  openNestingModal
 12396  runNesting
 12429  renderNestingPreview
 12465  requestBatchProfileRecommendation
 12504  sendNestedPlateToSlicer
 12511  _hexToRgb
 12515  _shadeColor
 12522  applyCustomAccent
 12529  clearCustomAccent
 12535  _getPaletteId
 12540  _getCustomColors
 12548  _saveCustomColors
 12554  applyCustomColors
 12559  _syncThemeColorMeta
 12565  applyPalette
 12572  _rgb2hsl
 12583  _hsl2hex
 12589  _paletteFromPixels
 12614  _buildPalette
 12632  _getMatchedPalette
 12639  _isMatchedActive
 12644  _applyMatchedPalette
 12651  _syncMatchedCard
 12662  _matchColorsToBackground
 12685  _cssColorToHex
 12695  _currentBgUrl
 12701  _getBgOpts
 12709  _bgFocusX
 12719  applyBackgroundImage
 12742  _downscaleImageToDataUrl
 12758  setBackgroundImageFromFile
 12772  resetBackgroundImage
 12776  removeBackgroundImage
 12781  refreshBackgroundControls
 12793  _wireBackgroundControls
 12818  buildThemeEditor
 12942  refreshThemeEditor
 12960  applyTheme
 12970  applyFabricant
 12973  initSettings
 13057  _accordIsPopup
 13060  _accordPopupKey
 13061  _accordClosePopup
 13071  _accordOpenPopup
 13084  toggleAccord
 13111  normalizeSpoolmanUrl
 13126  saveSpoolmanUrl
 13152  loadSpoolmanSettings
 13176  deleteSpoolmanUrl
 13200  loadOllamaSettings
 13228  applyAiEnabledUI
 13258  applyOrientationSuggestAiState
 13267  applyProfileRecommendAiState
 13279  applySosprintAiState
 13292  toggleAiEnabled
 13311  applyAutoScanUI
 13319  toggleAutoScanEnabled
 13338  saveAutoScanInterval
 13361  loadAutoScanSettings
 13375  loadThumbColorSetting
 13386  loadThumbPerfSetting
 13396  window.applyThumbPerf
 13409  _syncSplashTheme
 13427  _thumbIsManual
 13428  _syncThumbColorControls
 13436  window.setThumbManual
 13448  _followThumbColor
 13460  resetThumbColor
 13467  applyThumbColor
 13500  loadManualInventorySettings
 13512  toggleManualInventoryEnabled
 13538  applyLaunchAtStartupUI
 13547  toggleLaunchAtStartup
 13573  toggleLaunchMinimized
 13595  loadStartupSettings
 13625  formatCost
 13631  applyCurrencySymbols
 13637  _sourceLabelFor
 13644  renderSpoolsList
 13675  loadCostSpoolsFromInventory
 13709  updateSpoolPrice
 13716  setDefaultSpool
 13723  applyCommercialFlag
 13736  window.onCommercialToggle
 13746  onSettingsPrinterPowerSelectChange
 13756  loadPrintCostSettings
 13792  savePrintCostSettings
 13858  _renderQuoteLogoPreview
 13881  _fillQuoteSettingsForm
 13897  onQuoteLogoSelected
 13926  removeQuoteLogo
 13932  window.fillQuoteTermsDefault
 13934  saveQuoteSettings
 13975  toggleOllamaGuide
 13982  copyOllamaCmd
 13993  copyOllamaGuideCmd
 13999  ollamaErrorMessage
 14013  _aiProviderInfo
 14017  loadAiProviderSettings
 14028  refreshAiProviderUI
 14060  onAiProviderChange
 14090  saveAiProviderKey
 14111  deleteAiProviderKey
 14125  saveAiProviderModel
 14138  _aiCloudStatus
 14148  listAiProviderModels
 14168  testAiProvider
 14192  testOllamaConnection
 14242  recommendOllamaModel
 14308  saveOllamaSettings
 14324  ollamaAutoTag
 14385  ollamaAddSuggestedTag
 14430  mergeSosprintHypotheses
 14440  getSosprintFormValues
 14451  _sosprintSettingsMode
 14456  _sosprintProfileState
 14460  updateSosprintSettingsVisibility
 14474  getSosprintPrintSettings
 14499  renderSosprintGcode
 14522  clearSosprintGcode
 14529  setSosprintGcode
 14534  analyzeSosprintGcode
 14574  loadSosprintProfiles
 14598  onSosprintProfileChange
 14614  onSosprintProfileStateChange
 14618  setSosprintPrintSettings
 14650  setSosprintPhoto
 14676  clearSosprintPhoto
 14748  runSosprintDiagnosis
 14893  renderSosprintSuspects
 14922  renderSosprintQuestionStep
 14950  resetSosprintInvestigation
 14960  resetSosprintResolveBox
 15086  loadSosprintHistory
 15135  resumeSosprintConversation
 15200  deleteSosprintConversation
 15404  getSpoolmanUrl
 15415  loadSpoolmanPage
 15483  loadSpoolmanServer
 15519  loadManualSpoolInventory
 15553  _manualSpoolFilterValue
 15561  _manualSpoolFilterState
 15570  _populateManualSpoolFilterOptions
 15590  _applyManualSpoolFiltersAndSort
 15614  _bindManualSpoolFilterListeners
 15640  renderManualSpoolGrid
 15648  _renderManualSpoolCards
 15742  openSpoolInventoryModal
 15825  saveSpoolInventoryEntry
 15860  openSpoolImportModal
 15893  previewSpoolImport
 15929  confirmSpoolImport
 15951  toggleArchiveManualSpool
 15964  deleteManualSpoolFromInventory
 15981  _tf
 15987  applyRoleUI
 16007  _extrasGetPrinters
 16016  _extrasPrinterOptions
 16021  _extrasNumInput
 16025  _initSpoolDetailExtras
 16041  _extrasFmtDate
 16045  _loadSpoolDrying
 16056  _dryPost
 16070  _renderSpoolDrying
 16143  _calibSummary
 16155  _loadSpoolCalib
 16168  _renderSpoolCalib
 16228  _loadSlicerCalibBox
 16257  _partCatLabel
 16262  openPartsModal
 16292  loadParts
 16340  _partsShowForm
 16375  _maintenancePartOptions
 16384  _maintenancePartOptionsHtml
 16390  _refreshMaintenancePartSelect
 16396  _handleMaintenanceResetPart
 16406  checkPartsLowAlerts
 16420  checkDryingDueAlerts
 16435  checkStellioExtrasAlerts
 16442  loadGuests
 16480  loadAccounts
 16496  createAccount
 16521  createGuest
 16539  _prePrintWarningHtml
 16564  _pushShowProviderFields
 16569  loadPushSettings
 16584  _collectPushSettings
 16594  savePushSettings
 16602  testPush
 16612  _collectMqttSettings
 16628  loadMqttSettings
 16648  refreshMqttStatus
 16660  saveMqttSettings
 16668  testMqtt
 16686  _reportFmtGrams
 16687  _reportFmtHours
 16688  _reportDelta
 16700  _reportTitle
 16704  _reportLoadFreq
 16707  _reportSaveFreq
 16709  _reportIso
 16710  _reportParseIso
 16712  _reportModel
 16738  _reportPeriodLabel
 16754  openMonthlyReport
 16804  _reportShift
 16816  loadReport
 16853  exportReportCsv
 16866  exportReport
 16904  _loadSpoolReport
 16940  loadModelUpdates
 16960  _renderModelUpdates
 17012  autoCheckModelUpdates
 17028  _detailFromSpoolman
 17053  _detailFromManual
 17072  _detailFromTigerTag
 17094  _typicalTempsFor
 17099  showSpoolDetailPopup
 17209  renderSpoolmanGrid
 17262  updateAccountBadge
 17278  showAccountKeyConfigured
 17284  showAccountKeyInput
 17305  saveAccountKey
 17330  nexprintBrowserLogin
 17376  platformBrowserLogin
 17426  makerWorldStep1
 17456  makerWorldStep2
 17478  makerWorldReset
 17488  makerWorldShowLogin
 17496  makerWorldOnConnected
 17513  makerWorldDisconnect
 17529  tigerTagAutoDetectStudio
 17555  tigerTagPasswordLogin
 17584  loadTigerTagStudioDir
 17593  saveTigerTagStudioDir
 17624  tigerTagOnConnected
 17636  tigerTagShowLogin
 17644  tigerTagDisconnect
 17661  loadTigerTagSpools
 17680  startTigerTagAutoRefresh
 17695  _materialRank
 17710  _materialSections
 17732  _observeMaterialGrid
 17743  _fitMaterialBodies
 17777  _spoolGroupKey
 17781  _spoolGroupBadge
 17789  _openSpoolGroupPopup
 17815  _deleteSpoolFromGroup
 17831  renderTigerTagGrid
 17882  loadAccountBadges
 17929  setupNavDragAndDrop
 17966  getNavOrderFromList
 17969  applyNavOrderToSidebar
 17977  applyNavOrderToList
 17985  onNavOrderChanged
 17999  loadNavOrder
 18022  setupEventListeners
 18083  loadSecurityQuestionFor
 18164  showRecoveryCodeModal
 18224  updateHeaderVisibilityForPage
 18261  resetGlobalSearch
 18326  openMobileSidebar
 18331  closeMobileSidebar
 18336  toggleMobileSidebar
 18366  setPluginUpdatesBadge
 18380  refreshPluginUpdatesBadge
 18397  _pluginsSeenGet
 18400  setPluginNewBadge
 18408  _pluginsCheckNew
 18414  markPluginsSeen
 18430  applyLibraryView
 18490  _uploadDroppedFiles
 18527  window.__stellioHandleDroppedPaths
 18681  handleFilePicker
 18716  rebuildFilteredFiles
 18747  _photoErr
 18758  _photoResize
 18766  _photoRefreshIndex
 18788  window._photoIndexCtl
 18793  window.openPhotoSearch
 18854  cancelSemanticSearch
 18876  isSemanticQuery
 18884  setSearchMode
 18909  runSemanticSearch
 18986  handleSearchInput
 19035  clearSearchInput
 19047  getRecentSearches
 19055  saveRecentSearch
 19064  removeRecentSearch
 19069  clearRecentSearches
 19073  renderRecentSearchesDropdown
 19111  setupRecentSearches
 19140  openMobileSearch
 19145  closeMobileSearch
 19153  toggleNavItem
 19244  _openInPcSlicer
 19267  _slicerLabel
 19269  _confirmSendToSlicer
 19438  window.selectFolderFiles
 19455  updateFolderSelectionBar
 19476  window.sendFolderSelectionToSlicer
 19486  window.clearFolderSelection
 19497  window.testFolderFiles
 19498  window.testBatchSend
 19499  window.testBatchPreview
 19517  loadRepairFiles
 19538  _repairCountLabel
 19542  updateRepairHero
 19559  renderRepairFiles
 19577  scanUnanalyzedFiles
 19627  updateRepairBadge
 19635  showRepairDiff
 19680  window.repairFile
 19725  window.repairAndRegenThumb
 19774  loadConverterFiles
 19789  getConverterFilteredList
 19804  renderConverterFiles
 19836  window.toggleConverterFileSelection
 19844  updateConverterActionState
 19861  _converterFillTemplates
 19877  _converterEmbedInit
 19929  _converterEmbedPayload
 19950  _converterEmbedNote
 19962  window.convertSingleFile
 20352  checkPrinterCompatibility
 20388  displayCompatibilityIndicator
 20438  window.addPrinter
 20533  window.loadBambuddyPrinters
 20554  window.editPrinter
 20622  window.loadStats
 20741  _getRatingReasonLabels
 20753  _renderHistoryCostBadge
 20767  toggleCostEditor
 20790  saveHistoryCost
 20826  _renderHistoryRatingBlock
 20849  _resetHistoryRating
 20864  toggleFailureReasonPicker
 20878  _onFailureReasonChange
 20891  confirmFailureRating
 20901  rateHistoryEntry
 20923  _populateHistoryPlatformFilter
 20936  window.applyHistoryFilters
 20940  window.resetHistoryFilters
 20952  _historyFilterParams
 20965  _historyWeekLabel
 20976  _renderHistoryPager
 20989  window.historyGoToWeek
 20995  window.loadHistory
 21110  _refreshHistoryDay
 21119  _historyTraceChip
 21127  _historyTraceButton
 21135  window.toggleHistoryDay
 21143  _checkHistoryFileExists
 21153  window.viewHistoryFile
 21161  window.reprintHistoryFile
 21170  loadDownloadHistory
 21216  _blinkFileCard
 21236  _resolveLibraryPath
 21246  window.goToFileInLibrary
 21315  window.clearDownloadHistory
 21327  window.deleteHistoryEntry
 21341  window.clearAllHistory
 21358  loadPrinters
 21369  formatDuration
 21379  renderPrinters
 21433  _setupPrinterCardCameras
 21451  _startPrinterCardCamera
 21468  _stopPrinterCardCamera
 21481  _isResin
 21482  _printerOfflineLogoHtml
 21488  _setPrinterCardOffline
 21509  stopAllPrinterCardCameras
 21515  _costElecLabel
 21517  getPrinterIcon
 21525  _renderSpoolChips
 21552  _miniWidgetSuppressed
 21556  _applyMiniWidgetVisibility
 21568  _updateMiniPrinterWidget
 21595  window.dismissMiniPrinterWidget
 21601  window._openMiniWidgetTarget
 21611  _normalizePrintJobName
 21621  _findLibraryFileForPrintJob
 21636  _printJobThumbError
 21642  _updatePrinterCardJob
 21673  initAccountCardsCollapsible
 21702  refreshAllPrinters
 21789  _checkMaintenanceBadge
 21812  openMaintenanceModal
 21961  renderMaintenanceBrandRecommendations
 21984  onMaintenanceBrandChange
 22000  quickAddRecommendedTask
 22017  loadMaintenanceTasks
 22045  renderMaintenanceTasks
 22088  toggleEditMaintenanceTask
 22112  saveMaintenanceTaskEdit
 22136  addMaintenanceTask
 22160  resetMaintenanceTask
 22174  deleteMaintenanceTask
 22188  addManualHours
 22210  startMaintenanceDueChecker
 22216  checkMaintenanceDueGlobal
 22233  showMaintenanceAlertPopup
 22257  checkLowStockOnStartup
 22269  showLowStockToast
 22305  showLowStockListPopup
 22339  _openShopUrl
 22343  showLowStockShopPopup
 22481  openPrinterMonitor
 22505  initMonitorUI
 22567  fetchAndUpdateMonitor
 22574  updateMonitorUI
 22649  _formatPrinterFinishedAt
 22662  loadPrinterCamera
 22696  closePrinterMonitor
 22710  renderTempRow
 22719  refreshPrinterStatus
 22724  deletePrinter
 22742  window.openAddPrinterModal
 22759  _printerTypeLabel
 22764  window.discoverPrinters
 22804  window.applyDiscoveredPrinter
 22830  window.togglePrinterFields
 22879  window.manualCheckUpdate
 23214  window.showQuitConfirmation
 23261  loadAppVersion
 23287  onDiagnosticAccordToggle
 23302  refreshDebugSessionStatus
 23316  enableDebugSessionAndRestart
 23344  startDiagnosticConsolePoll
 23354  stopDiagnosticConsolePoll
 23360  pollDiagnosticConsole
 23395  _journalFolder
 23401  openJournalModal
 23407  loadJournal
 23438  undoJournalEntry
 23450  _loadDashboardHealth
 23471  openHealthAlertsPopup
 23505  _trashKindLabel
 23509  _trashLeft
 23515  _trashSub
 23524  _fetchTrashItems
 23533  _updateTrashBadge
 23539  refreshTrashBadge
 23545  showTrashedToast
 23560  _loadDashboardTrash
 23580  _trashRefreshViews
 23589  restoreTrashItem
 23605  window.restoreTrashBatch
 23607  purgeTrashItem
 23620  emptyTrash
 23633  saveTrashRetention
 23641  openTrashModal
 23647  loadTrashModal
 23676  _loadDashboardChangelog
 23696  _healthDuration
 23701  _healthRows
 23723  refreshDiagnosticHealth
 23746  _diagFileStatusLabel
 23750  renderDiagnosticFiles
 23780  scanDiagnosticFiles
 23793  repairDiagnosticFiles
 23810  copyDiagnosticHealth
 23828  cancelIntegrityCheck
 23834  cancelThumbQueue
 23846  clearDiagnosticConsole
 23852  exportDiagnosticLogs
 25811  _applyCostSpoolSelection
 25823  _applyCostPrinterSelection
 26716  _isHiddenPlatePath
 26720  projectFileThumb
 26731  window.openProjectFile3D
 26746  window.openProjectFileInSlicer
 26752  refreshProjectsViews
 26761  _pickerShowError
 26767  _pickerClearError
 26779  renderProjectsGrid
 26815  window.setProjectsFilter
 26822  loadProjects
 26842  renderProjectCard
 26876  window.openProjectFormModal
 26920  window.saveProjectForm
 26958  window.deleteProjectConfirm
 26972  window.openProjectDetailModal
 26996  _gcodeItemHtml
 27026  window.openProjectGcodeInSlicer
 27039  window.downloadProjectGcode
 27065  _projectGcodeSectionHtml
 27078  window.uploadProjectGcodes
 27099  window.openFileGcodesModal
 27121  _renderFileGcodes
 27139  window.uploadFileGcodes
 27160  window.deleteFileGcode
 27170  window.saveProjectGcodeNotes
 27178  window.deleteProjectGcode
 27187  refreshProjectDetail
 27241  _scheduleProjectDetailRefresh
 27270  window.updateProjectFileQty
 27290  window.setProjectFileNeeded
 27305  window.removeProjectFile
 27319  window.openProjectFilePicker
 27326  window.openAddToProjectModal
 27405  window.openProjectFormForFile
 27412  window.confirmAddFileToProjects
 27432  window.confirmAddFilesToProject
 27453  window.openSelectionProjectModal
 27486  window.selectionOpenNewProject
 27493  window.selectionOpenExistingProjectList
 27522  window.confirmSendSelectionToProjects
 27544  _detectMobileBrowserContext
 27559  _renderPwaBrowserHint
 27591  window.openRemoteQRModal
 27597  window.openApkQRModal
 27619  window.copyApkDownloadUrl
 27630  window.setQrFormat
 27642  _loadQrCode
 27675  window.toggleRemoteAccessEnabled
 27702  window.loadRemoteAccess
 27781  window.saveFixedRemoteAccess
 27813  window.disableFixedRemoteAccess
 27834  window.saveCustomRemoteAccess
 27867  window.disableCustomRemoteAccess
 27888  window.copyRemoteUrl
 28031  suggestBedSize
 28041  applyBedSizeSuggestion
 28068  _reportRoundRect
 28072  _reportFit
 28078  _reportLoadImage
 28086  _renderPrintReportCanvas
 28178  window.openPrintReport
 28238  _workshopStatusInfo
 28245  _workshopTileHtml
 28272  _workshopRefresh
 28294  _workshopTick
 28298  _workshopKeepAwake
 28301  window.openWorkshopMode
 28358  window.onPrinterMeterKindChange
 28371  _collectMeterConfig
 28384  _fillMeterFields
 28397  window.testPrinterMeter
 28428  _refreshMeters
 28445  _startMeterPolling
 28450  window.openEnergyModal
 28470  _renderEnergy
 28503  window.deleteEnergySession
 28512  _fmtBytes
 28513  window.openTimelapseModal
 28533  _renderTimelapseList
 28568  window.saveTimelapseInterval
 28576  window.deleteTimelapse
 28584  loadTimelapsesPage
 28613  window.openStatusLinksModal
 28682  _acctCollapsedState
 28683  _acctSaveCollapsed
 28684  _acctResetOpen
 28686  refreshAcctModelsNav
 28713  _acctDate
 28719  _acctCard
 28747  loadAcctModels
 28793  _acctDestPopup
 28870  _acctDownloadUrls
 28932  runAcctDiagnostic
 28956  loadPrintablesAccount
 28968  savePrintablesAccount
 28981  disconnectPrintables
 28991  exportSpoolTag
 29004  _ofdLoadStatus
 29028  _ofdSearch
 29054  _ofdAdd
 29069  _ofdRefresh
 29081  _ofdImportFile
 29096  _optPick
 29115  _optImport
 29130  _ofdTab
 29141  openFilamentCatalogModal
 29329  _fetchPrintedFiles
 29335  _printedBaseName
 29336  _printedBadges
 29343  _printedWhen
 29348  removePrintedFile
 29364  loadPrintedPage
 29371  renderPrintedPage
 29415  _loadDashboardPrinted
 29506  runMerge3mf
 29582  _refreshLicenseBadge
 29596  _initLicenseBadge
 29693  _getUsageProfile
 29694  applyUsageProfile
 29878  window.StellioServerSlice
 30024  window.StellioExt
 30376  _collapseAllSections
 30416  _slicerFillTemplates
```

### `interface/management.js` (20 fonctions de premier niveau)

```
     9  lang
    19  api
    28  toast
    35  shell
    46  renderTabs
    50  render
    59  on
    61  vQuotes
   117  vAcc
   146  vStock
   195  vShop
   219  vDisp
   238  vDigest
   262  vFil
   308  filReload
   313  filRefresh
   319  vProf
   339  refreshSlotTitles
   344  initSlots
   362  load
```

### `interface/suite.js` (43 fonctions de premier niveau)

```
     7  api
    44  table
    61  loadSrcs
    66  pagerHtml
    75  ensurePicker
    87  closePicker
    88  pickModel
   142  wire
   156  pct
   162  waitJob
   240  cloudView
   406  bigprintGroups
   445  refreshBigPrintNav
   583  openSkipped
   629  installFlow
   935  plateEditor
  1207  refreshSvgLibNav
  1216  svglFiltered
  1221  svglCard
  1231  svglPaint
  1241  svglOpenInPlugin
  1248  svglEditName
  1268  svglEditTags
  1424  serverEdition
  1426  build
  1429  addReset
  1444  show
  1459  onShow
  1468  onShowPlugins
  1477  open
  1494  pvTheme
  1499  pvPost
  1500  pvApi
  1522  pvOpenPlugin
  1541  stOpenFileInPlugin
  1549  renderFilePluginActions
  1616  busyRunning
  1646  openPluginView
  1662  paintPluginNav
  1668  refreshPluginNav
  1677  wirePluginNav
  1689  applyHostFeatures
  1715  registerTab
```

### `interface/v113.js` (42 fonctions de premier niveau)

```
     5  lang
    25  api
    35  closeModal
    36  onKey
    37  openModal
    50  errMsg
    52  openVersions
    98  sgn
    99  cmpHtml
   114  rerenderChips
   115  loadColls
   124  active
   125  filterFiles
   126  chipsHtml
   131  toggleCollection
   138  refreshActive
   144  openCollections
   196  openAddToCollection
   223  bars
   231  failBlock
   237  leadText
   242  onStatsFail
   273  intelEvidence
   279  intelCtx
   282  intelReco
   295  intelDiag
   301  onIntel
   326  onStats
   328  accord
   337  tariffSection
   369  obicoSection
   391  onSettings
   405  pfCheck
   410  pfRender
   444  pfShow
   449  openProduction
   457  intelProduction
   475  onResin
   523  resinUsageBox
   541  resinForm
   562  resinShops
   568  resinUse
```

### `interface/paged.js` (0 fonctions de premier niveau)

```
```

### `interface/planning.js` (15 fonctions de premier niveau)

```
    20  load
    35  kpi
    39  renderKpis
    54  statKpis
    66  renderAlerts
    91  jobClass
    97  renderGantt
   129  renderTable
   144  renderStats
   160  renderProfit
   173  render
   175  dayChecks
   186  openSettings
   227  wire
   244  onShow
```

### `interface/trace.js` (7 fonctions de premier niveau)

```
    18  getJson
    25  bestLine
    32  loadPage
    56  onShow
    64  decorate
    96  ensureDialog
   121  openAttach
```

### `interface/filament_tags.js` (13 fonctions de premier niveau)

```
     4  lang
    13  api
    22  postFile
    29  toast
    37  nfcCall
    48  writeNfc
    61  buildModal
    73  closeModal
    78  openModal
    85  renderModal
   170  addHeaderButton
   181  decorateCards
   207  start
```

## 7. Langues

| Langue | Clés |
|---|---|
| `de.json` | 4414 |
| `en.json` | 4414 |
| `es.json` | 4414 |
| `fr.json` | 4414 |
| `it.json` | 4414 |
| `ja.json` | 4414 |
| `pt.json` | 4414 |
| `zh.json` | 4414 |

## 8. Autres dossiers

| Dossier | Contenu | Fichiers |
|---|---|---|
| `tests/` | tests Pytest (API, navigateur avec Playwright) et vérifications du relais en Node (`*.mjs`) | 154 |
| `tools/` | outils de maintenance (génération de cartes, signature de plugins, notes de version, démarrage à blanc) | 452 |
| `sdk/` | SDK Python et JavaScript de l'API publique | 15 |
| `browser-extension/` | extension « Envoyer vers Stellio » (Chrome, Edge, Firefox) | 9 |
| `relay/` | relais Cloudflare Worker des signalements (issues GitHub) et nettoyage des pièces jointes | 5 |
| `apk-src/` | application Android compagnon (Java) | 22 |
| `packaging/` | lanceur et fichiers de construction des installateurs | 3 |
| `docs/` | documentation (architecture, sécurité, API, plugins, confidentialité, traductions du README) | 265 |
| `.github/` | workflows de construction, de signature et de publication | 14 |

Tests : 143 fichiers `tests/test_*.py`. Instantané des routes : `docs/routes.json` (`python tests/route_contract.py --update` après un ajout de route).
