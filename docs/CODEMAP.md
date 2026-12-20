# CODEMAP — Stellio v1.4.3

Carte de navigation du code, **générée** par `tools/gen_codemap.py` (numéros de ligne exacts pour cette version). Ne pas la modifier à la main : relancer le script. L'ancienne carte rédigée à la main (jusqu'à la 1.0.7, numéros de ligne périmés) est conservée dans `docs/CODEMAP-historique.md`.

## 1. Vue d'ensemble

| Élément | Fichier | Lignes |
|---|---|---|
| Serveur Flask (routes, base SQLite, services) | `main.py` | 31016 |
| Interface (une seule page) | `interface/index.html` | 6070 |
| Logique de l'interface | `interface/script.js` | 30234 |
| Styles | `interface/style.css` | 11519 |

- Version : `CURRENT_VERSION = "1.4.3"` (`main.py` l.22052).
- Pas de framework front : les pages sont des `<div class="page" id="page-*">` affichées/masquées, les fenêtres ont l'id `modal-*`.
- Toutes les chaînes de l'interface passent par l'i18n (`languages/*.json`, `data-i18n` / `I18N.t`).

## 2. `main.py` — routes

| Ligne | Méthodes | Chemin | Fonction |
|---|---|---|---|
| 6107 | POST | `/api/csp-report` | `api_csp_report` |
| 9591 | POST | `/api/files/analyze` | `api_analyze_file` |
| 9683 | GET | `/` | `index` |
| 9683 | GET | `/index.html` | `index` |
| 9688 | GET | `/script.js` | `ui_script` |
| 9693 | GET | `/paged.js` | `ui_paged_script` |
| 9698 | GET | `/v113.js` | `ui_v113_script` |
| 9704 | GET | `/planning.js` | `ui_planning_script` |
| 9711 | GET | `/suite.js` | `suite_js` |
| 9716 | GET | `/assistant.js` | `ui_assistant_script` |
| 9721 | GET | `/api_tokens.js` | `ui_api_tokens_script` |
| 9726 | GET | `/loginlog.js` | `ui_loginlog_script` |
| 9731 | GET | `/trace.js` | `ui_trace_script` |
| 9735 | GET | `/management.js` | `ui_management_script` |
| 9739 | GET | `/filament_tags.js` | `ui_filament_tags_script` |
| 9744 | GET | `/style.css` | `ui_style` |
| 9749 | GET | `/sw.js` | `ui_service_worker` |
| 9809 | GET | `/api/auth/first-launch` | `api_first_launch` |
| 9865 | POST | `/api/auth/register` | `api_register` |
| 9921 | POST | `/api/auth/login` | `api_login` |
| 9969 | POST | `/api/auth/logout` | `api_logout` |
| 9976 | GET | `/api/auth/me` | `api_me` |
| 9996 | POST | `/api/auth/first-login` | `api_first_login` |
| 10034 | GET | `/api/auth/accounts` | `api_accounts_list` |
| 10050 | POST | `/api/auth/accounts` | `api_accounts_create` |
| 10087 | GET | `/api/auth/guests` | `api_guests_list` |
| 10102 | POST | `/api/auth/guests` | `api_guests_create` |
| 10126 | PUT | `/api/auth/guests/<int:guest_id>` | `api_guests_update` |
| 10147 | DELETE | `/api/auth/guests/<int:guest_id>` | `api_guests_delete` |
| 10163 | GET | `/api/auth/security-question` | `api_get_security_question` |
| 10181 | POST | `/api/auth/recovery-code/regenerate` | `api_regenerate_recovery_code` |
| 10201 | POST | `/api/auth/reset-with-recovery` | `api_reset_with_recovery` |
| 10248 | GET | `/api/app-config` | `api_app_config` |
| 10258 | GET | `/api/sources` | `api_get_sources` |
| 10337 | GET | `/api/sources/status` | `api_sources_status` |
| 10391 | GET | `/api/sources/suggestions` | `api_source_suggestions` |
| 10443 | POST | `/api/sources` | `api_add_source` |
| 10485 | POST | `/api/sources/drop` | `api_add_sources_from_drop` |
| 10556 | POST | `/api/files/upload-drop` | `api_upload_dropped_files` |
| 10636 | PUT | `/api/sources/<int:source_id>` | `api_update_source` |
| 10689 | DELETE | `/api/sources/<int:source_id>` | `api_delete_source` |
| 10763 | GET | `/api/accounts` | `api_get_accounts` |
| 10781 | GET | `/api/accounts/<platform>` | `api_get_account` |
| 10804 | GET | `/api/accounts/<platform>/key` | `api_get_account_key` |
| 10828 | POST | `/api/accounts/thingiverse/validate` | `validate_thingiverse_account` |
| 10915 | POST | `/api/accounts` | `api_save_account` |
| 11093 | POST | `/api/accounts/nexprint/browser-login` | `api_nexprint_browser_login` |
| 11176 | GET | `/api/accounts/nexprint/browser-login/status` | `api_nexprint_browser_login_status` |
| 11348 | POST | `/api/accounts/<platform>/browser-login` | `api_platform_browser_login` |
| 11455 | GET | `/api/accounts/<platform>/browser-login/status` | `api_platform_browser_login_status` |
| 11464 | POST | `/api/accounts/printables` | `api_save_printables_account` |
| 11488 | DELETE | `/api/accounts/<platform>` | `api_delete_account` |
| 11562 | GET | `/api/file/mesh` | `api_file_mesh` |
| 11701 | GET | `/api/file/plate-count` | `api_file_plate_count` |
| 11938 | POST | `/api/files/split-plates` | `api_split_plates` |
| 12017 | GET | `/api/files/split-plates/<job_id>` | `api_split_plates_status` |
| 12028 | POST | `/api/files/split-plates/<job_id>/cancel` | `api_split_plates_cancel` |
| 12186 | POST | `/api/ui/activity` | `api_ui_activity` |
| 12195 | GET | `/api/thumb` | `api_get_thumb` |
| 12370 | GET | `/api/thumb/failures` | `api_thumb_failures` |
| 12382 | POST | `/api/thumb/check` | `api_check_thumb` |
| 12525 | GET | `/api/journal` | `api_journal_list` |
| 12555 | POST | `/api/journal/undo` | `api_journal_undo` |
| 12598 | POST | `/api/thumb/cancel` | `api_thumb_cancel` |
| 12624 | GET | `/api/thumb/progress` | `api_thumb_progress` |
| 12663 | POST | `/api/thumb/pause` | `api_thumb_pause` |
| 12674 | GET | `/api/thumb/summary` | `api_thumb_summary` |
| 12684 | POST | `/api/thumb/generate-now` | `api_generate_thumb_now` |
| 12723 | POST | `/api/thumb/regen-batch` | `api_regen_thumb_batch` |
| 12764 | POST | `/api/analysis/run` | `api_analysis_run` |
| 12772 | POST | `/api/files/analyze-now` | `api_analyze_now` |
| 12784 | GET | `/api/tags` | `api_get_tags` |
| 12796 | POST | `/api/tags` | `api_create_tag` |
| 12820 | PUT | `/api/tags/<int:tag_id>` | `api_update_tag` |
| 12845 | DELETE | `/api/tags/<int:tag_id>` | `api_delete_tag` |
| 12863 | POST | `/api/tags/restore` | `api_restore_tag` |
| 12888 | POST | `/api/files/tags` | `api_assign_tags` |
| 12916 | POST | `/api/files/tags/bulk-add` | `api_assign_tags_bulk_add` |
| 13671 | GET | `/api/files/print-columns` | `api_file_print_columns` |
| 13793 | GET | `/api/files/summary` | `api_files_summary` |
| 13822 | POST | `/api/files/lookup` | `api_files_lookup` |
| 13854 | GET | `/api/files` | `api_get_files` |
| 14058 | GET | `/api/files/changes` | `api_check_changes` |
| 14098 | POST | `/api/files/invalidate-cache` | `api_invalidate_cache_route` |
| 14104 | GET | `/api/scan/status` | `api_scan_status` |
| 14110 | GET | `/api/scan/delta` | `scan_delta` |
| 14132 | POST | `/api/files/share` | `api_create_share_link` |
| 14168 | GET | `/api/slicer-fetch/<token>/<path:fname>` | `slicer_fetch_file` |
| 14200 | GET | `/share/<token>` | `download_shared_file` |
| 14247 | GET | `/api/peer/handshake` | `api_peer_handshake` |
| 14257 | POST | `/api/peer/receive-file` | `api_peer_receive_file` |
| 14496 | POST | `/api/files/open-with` | `api_open_file_with` |
| 14535 | GET | `/api/files/exists` | `api_file_exists` |
| 14593 | POST | `/api/files/restore-batch` | `api_restore_trash_batch` |
| 14674 | POST | `/api/files/rename` | `api_rename_file` |
| 14743 | GET | `/api/files/duplicates` | `api_find_duplicates` |
| 14857 | GET | `/api/files/duplicates/similar` | `api_find_similar_duplicates` |
| 14954 | GET | `/api/stats` | `api_get_stats` |
| 15096 | GET | `/api/print-history` | `api_get_print_history` |
| 15201 | DELETE | `/api/print-history/<int:entry_id>` | `api_delete_print_history` |
| 15219 | DELETE | `/api/print-history/clear` | `api_clear_print_history` |
| 15259 | POST | `/api/print-history/manual` | `api_manual_print_history` |
| 15359 | GET | `/api/printed-files` | `api_printed_files` |
| 15383 | DELETE | `/api/print-history/by-file` | `api_print_history_delete_by_file` |
| 15448 | POST | `/api/print-history/sent` | `api_print_history_mark_sent` |
| 15477 | GET | `/api/print-history/by-file` | `api_print_history_by_file` |
| 15509 | POST | `/api/print-history/<int:entry_id>/rate` | `api_rate_print_history` |
| 15550 | POST | `/api/print-history/<int:entry_id>/cost` | `api_set_print_history_cost` |
| 15594 | GET | `/api/print-photos` | `api_get_print_photos` |
| 15624 | POST | `/api/print-photos` | `api_add_print_photo` |
| 15676 | GET | `/api/print-photos/<int:photo_id>/image` | `api_get_print_photo_image` |
| 15695 | PATCH | `/api/print-photos/<int:photo_id>` | `api_update_print_photo` |
| 15713 | DELETE | `/api/print-photos/<int:photo_id>` | `api_delete_print_photo` |
| 15734 | POST | `/api/browse-folder` | `api_browse_folder` |
| 15756 | POST | `/api/files/move` | `api_move_file` |
| 15850 | POST | `/api/files/decompress` | `api_decompress_archive` |
| 15915 | POST | `/api/archive/extract-entry` | `api_archive_extract_entry` |
| 15954 | POST | `/api/files/cleanup-archive` | `api_cleanup_archive` |
| 16917 | POST | `/api/slicer/pre-slice-estimate` | `api_request_slice_estimate` |
| 16962 | GET | `/api/slicer/pre-slice-estimate` | `api_get_slice_estimate` |
| 17251 | GET | `/api/slicer/process-profiles` | `api_slicer_process_profiles` |
| 17284 | POST | `/api/slicer/send` | `api_send_to_slicer` |
| 17497 | POST | `/api/slicer/send-batch` | `api_slicer_send_batch` |
| 17607 | POST | `/api/picker/folder` | `api_pick_folder` |
| 17627 | POST | `/api/picker/file` | `api_pick_file` |
| 17652 | POST | `/api/test-connection` | `api_test_connection` |
| 17748 | POST | `/api/download/create-folder` | `api_create_download_folder` |
| 17910 | GET | `/api/download/progress/<int:download_id>` | `api_download_progress` |
| 17925 | POST | `/api/download/cancel/<int:download_id>` | `api_download_cancel` |
| 18465 | POST | `/api/accounts/makerworld/login` | `makerworld_login_step1` |
| 18498 | POST | `/api/accounts/makerworld/verify` | `makerworld_login_step2` |
| 18527 | DELETE | `/api/accounts/makerworld/disconnect` | `makerworld_disconnect` |
| 19063 | POST | `/api/download/preview` | `api_download_preview` |
| 19108 | POST | `/api/download` | `api_download_file` |
| 19860 | GET | `/api/download-history` | `api_get_download_history` |
| 19879 | DELETE | `/api/download-history/clear` | `api_clear_download_history` |
| 19895 | GET | `/api/file/data` | `api_get_file_data` |
| 19951 | GET | `/api/model-notes` | `api_model_notes_get` |
| 19966 | PUT | `/api/model-notes` | `api_model_notes_put` |
| 19991 | GET | `/api/favorites` | `api_get_favorites` |
| 20011 | POST | `/api/favorites` | `api_toggle_favorite` |
| 20049 | GET | `/api/print-queue` | `api_get_print_queue` |
| 20067 | POST | `/api/print-queue` | `api_add_to_print_queue` |
| 20102 | DELETE | `/api/print-queue` | `api_remove_from_print_queue` |
| 20125 | POST | `/api/print-queue/reorder` | `api_reorder_print_queue` |
| 20149 | POST | `/api/presence/heartbeat` | `api_presence_heartbeat` |
| 20175 | GET | `/api/presence/active` | `api_presence_active` |
| 20203 | GET | `/api/notifications` | `api_get_notifications` |
| 20431 | POST | `/api/notifications` | `api_create_notification` |
| 20473 | POST | `/api/notifications/<int:notif_id>/read` | `api_mark_notification_read` |
| 20539 | GET | `/api/notifications/all` | `api_notifications_all` |
| 20572 | POST | `/api/notifications/clear-read` | `api_notifications_clear_read` |
| 20584 | POST | `/api/notifications/read-all` | `api_mark_all_notifications_read` |
| 20603 | DELETE | `/api/notifications/<int:notif_id>` | `api_delete_notification` |
| 20632 | GET | `/api/projects` | `api_get_projects` |
| 20674 | POST | `/api/projects` | `api_create_project` |
| 20707 | GET | `/api/projects/<int:project_id>` | `api_get_project` |
| 20753 | PUT | `/api/projects/<int:project_id>` | `api_update_project` |
| 20784 | DELETE | `/api/projects/<int:project_id>` | `api_delete_project` |
| 20820 | POST | `/api/projects/restore` | `api_restore_project` |
| 20853 | POST | `/api/projects/<int:project_id>/files` | `api_add_project_files` |
| 20887 | PUT | `/api/projects/<int:project_id>/files` | `api_update_project_file` |
| 21473 | GET | `/api/feedback/config` | `api_feedback_config` |
| 21484 | GET | `/api/system/modules` | `api_system_modules` |
| 21771 | GET | `/api/diagnostic/health` | `api_diagnostic_health` |
| 21783 | GET | `/api/logs/export` | `api_export_logs` |
| 21795 | POST | `/api/logs/export-native` | `api_export_logs_native` |
| 21828 | GET | `/api/logs/tail` | `api_logs_tail` |
| 21868 | GET | `/api/debug/session` | `api_debug_session_status` |
| 21874 | POST | `/api/debug/enable` | `api_debug_session_enable` |
| 21887 | GET | `/api/settings` | `api_get_settings` |
| 21922 | POST | `/api/settings/undo` | `api_undo_settings` |
| 21936 | POST | `/api/settings` | `api_save_settings` |
| 22076 | GET | `/api/suggestions` | `api_get_suggestions` |
| 22137 | GET | `/api/onboarding/status` | `api_onboarding_status` |
| 22171 | POST | `/api/onboarding/dismiss` | `api_onboarding_dismiss` |
| 22184 | GET | `/api/changelog/latest` | `api_changelog_latest` |
| 22210 | GET | `/api/changelog/recent` | `api_changelog_recent` |
| 22231 | POST | `/api/changelog/seen` | `api_changelog_seen` |
| 22958 | GET | `/api/update/check` | `api_check_update` |
| 22982 | GET | `/api/update/version` | `api_get_version` |
| 22991 | POST | `/api/update/download` | `api_download_update` |
| 23019 | POST | `/api/update/install` | `api_install_update` |
| 23048 | GET | `/api/update/last-failure` | `api_update_last_failure` |
| 23057 | POST | `/api/update/last-failure/dismiss` | `api_update_last_failure_dismiss` |
| 23064 | GET | `/api/printers` | `api_get_printers` |
| 23104 | POST | `/api/printers` | `api_add_printer` |
| 23166 | GET | `/api/printers/discover` | `api_discover_printers` |
| 23229 | GET | `/api/printers/<int:pid>/job-thumb` | `api_printer_job_thumb` |
| 23257 | GET | `/api/printers/<int:pid>/status` | `api_printer_status` |
| 23312 | POST | `/api/printers/<int:pid>/upload` | `api_printer_upload` |
| 23343 | PUT | `/api/printers/<int:pid>/brand` | `api_printer_set_brand` |
| 23367 | PUT | `/api/printers/<int:pid>/power` | `api_printer_set_power` |
| 23396 | GET | `/api/printers/<int:pid>/camera/stream` | `api_printer_camera_stream` |
| 23441 | PUT | `/api/printers/<int:pid>` | `api_edit_printer` |
| 23528 | DELETE | `/api/printers/<int:pid>` | `api_delete_printer` |
| 23650 | POST | `/api/bambuddy/printers` | `api_bambuddy_printers` |
| 23683 | GET | `/api/printers/<int:pid>/camera/bambuddy` | `api_printer_camera_bambuddy` |
| 24086 | GET | `/api/printers/<int:pid>/camera` | `api_printer_camera` |
| 24154 | GET | `/api/printers/<int:pid>/maintenance` | `api_printer_maintenance_list` |
| 24211 | POST | `/api/printers/<int:pid>/maintenance` | `api_printer_maintenance_create` |
| 24250 | POST | `/api/printers/maintenance/<int:task_id>/reset` | `api_printer_maintenance_reset` |
| 24290 | PUT | `/api/printers/maintenance/<int:task_id>` | `api_printer_maintenance_update` |
| 24329 | DELETE | `/api/printers/maintenance/<int:task_id>` | `api_printer_maintenance_delete` |
| 24347 | POST | `/api/printers/<int:pid>/hours/add` | `api_printer_add_hours` |
| 24373 | GET | `/api/printers/maintenance/due` | `api_printer_maintenance_due` |
| 24570 | POST | `/api/app/quit` | `api_quit_app` |
| 24598 | POST | `/api/app/save-cache` | `api_save_cache` |
| 24834 | POST | `/api/sos-print/gcode/analyze` | `api_sos_print_gcode_analyze` |
| 24872 | POST | `/api/ollama/sos-print/questions` | `api_ollama_sos_print_questions` |
| 24988 | POST | `/api/ollama/sos-print/next-question` | `api_ollama_sos_print_next_question` |
| 25241 | POST | `/api/ollama/sos-print` | `api_ollama_sos_print` |
| 25508 | GET | `/api/sos-print/conversations` | `api_sos_print_conversations_list` |
| 25531 | GET | `/api/sos-print/conversations/<int:conv_id>` | `api_sos_print_conversation_get` |
| 25540 | DELETE | `/api/sos-print/conversations/<int:conv_id>` | `api_sos_print_conversation_delete` |
| 25568 | GET | `/api/sos-print/conversations/photo/<path:filename>` | `api_sos_print_conversation_photo` |
| 25590 | POST | `/api/sos-print/conversations/<int:conv_id>/photo` | `api_sos_print_conversation_add_photo` |
| 25615 | POST | `/api/sos-print/conversations/<int:conv_id>/resolve` | `api_sos_print_conversation_resolve` |
| 25647 | POST | `/api/sos-print/conversations/<int:conv_id>/reopen` | `api_sos_print_conversation_reopen` |
| 25657 | POST | `/api/ollama/semantic-search` | `api_ollama_semantic_search` |
| 25985 | POST | `/api/ollama/recommend-profile` | `api_ollama_recommend_profile` |
| 26236 | POST | `/api/nesting/arrange` | `api_nesting_arrange` |
| 26339 | POST | `/api/ollama/recommend-profile-batch` | `api_ollama_recommend_profile_batch` |
| 26514 | GET | `/api/ai/restock-check` | `api_ai_restock_check` |
| 26702 | GET | `/api/eco/estimate` | `api_eco_estimate` |
| 26868 | POST | `/api/accounts/tigertag/login` | `tigertag_password_login` |
| 27077 | POST | `/api/accounts/tigertag/auto-detect-studio` | `tigertag_auto_detect_studio` |
| 27159 | GET | `/api/filament/spools` | `api_filament_spools` |
| 27293 | GET | `/api/links` | `api_links` |
| 27436 | GET | `/api/filament/buy-links` | `api_filament_buy_links` |
| 27574 | GET | `/api/reports/monthly` | `api_report_monthly` |
| 27593 | GET | `/api/reports/period` | `api_report_period` |
| 27701 | POST | `/api/reports/export` | `api_report_export` |
| 27714 | POST | `/api/reports/export-native` | `api_report_export_native` |
| 27748 | GET | `/api/filament/spool-report` | `api_spool_report` |
| 28068 | POST | `/api/model-updates/check` | `api_model_updates_check` |
| 28082 | GET | `/api/model-updates` | `api_model_updates_list` |
| 28109 | POST | `/api/model-updates/<int:item_id>/dismiss` | `api_model_updates_dismiss` |
| 28735 | GET | `/api/filament/shop-availability` | `api_filament_shop_availability` |
| 28749 | GET | `/api/filament/low-stock` | `api_filament_low_stock` |
| 28913 | GET | `/api/filament/restock` | `api_filament_restock` |
| 28982 | POST | `/api/filament/restock/flag` | `api_filament_restock_flag` |
| 29009 | POST | `/api/filament/restock/snooze` | `api_filament_restock_snooze` |
| 29108 | POST | `/api/files/pre-print-check` | `api_pre_print_check` |
| 29201 | GET | `/api/filament/compatibility` | `api_filament_compatibility` |
| 29283 | GET | `/api/filament/printable-files` | `api_filament_printable_files` |
| 29333 | GET | `/api/filament/printable-now` | `api_filament_printable_now` |
| 29406 | GET | `/api/filament/tigertag` | `api_list_tigertag_spools` |
| 29613 | POST | `/api/filament/manual/import/preview` | `api_manual_spools_import_preview` |
| 29635 | POST | `/api/filament/manual/import` | `api_manual_spools_import` |
| 29752 | GET | `/api/slicers/installed` | `api_slicers_installed` |
| 29766 | GET | `/api/slicers/discover` | `api_slicers_discover` |
| 29800 | POST | `/api/slicers/discover/decline` | `api_slicers_discover_decline` |
| 29808 | GET | `/manifest.json` | `pwa_manifest` |
| 29843 | GET | `/api/network-info` | `api_network_info` |
| 29853 | GET | `/api/ping` | `api_ping` |
| 30076 | GET | `/api/qrcode` | `api_qrcode` |
| 30146 | GET | `/api/remote-access` | `api_remote_access` |
| 30156 | POST | `/api/remote-access/toggle` | `api_remote_access_toggle` |
| 30214 | POST | `/api/remote-access/custom` | `api_remote_access_custom` |
| 30236 | POST | `/api/remote-access/disable-custom` | `api_remote_access_disable_custom` |
| 30253 | POST | `/api/remote-access/configure` | `api_remote_access_configure` |
| 30281 | POST | `/api/remote-access/disable-fixed` | `api_remote_access_disable_fixed` |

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
   338  def _auto_install_missing_modules
   439  def _frozen_install_wheel
   485  def _frozen_http_json
   493  def _frozen_http_bytes
   512  def _frozen_supported_tags
   528  def _frozen_pick_wheel
   553  def _frozen_dist_importable
   565  def _frozen_extract_wheel
   592  def _frozen_install_pure_sdist
   636  def _frozen_resolve_dist
   709  def _frozen_repair_one
   736  def _ensure_optional_module
   756  def _early_app_version
   767  def _frozen_repair_modules
   842  def _module_check_key
   870  def _module_check_stamp_valid
   890  def _module_check_stamp_write
   905  def _run_startup_module_check
   951  class _LazyImport
  1045  def _user_is_active
  1057  def _queue_thumb_task
  1073  def _release_thumb_inflight
  1078  def _is_ignored_recently
  1087  def _load_repair_ignored
  1096  def _save_repair_ignored
  1105  def mark_repair_attempted
  1114  def _release_persistent_renderer
  1124  def _effective_cpu_count
  1150  def _smb_host_of
  1159  def _smb_register_for_path
  1184  def _smb_register_all_sources
  1197  def _smb_host_is_paused
  1201  def _smb_host_mark_down
  1214  def _machine_is_modest
  1225  def _rss_cap_bytes
  1235  def _process_rss
  1246  def _trim_memory
  1270  def _trim_memory_if_needed
  1279  def _low_memory
  1305  def _thumb_resources_line
  1322  def _machine_saturated
  1330  def _thumb_floor_workers
  1334  def _thumb_allowed_workers
  1379  def _thumb_session_note_start
  1392  def _thumb_session_note_result
  1400  def _thumb_session_maybe_finish
  1416  def get_thumb_timeout
  1429  def _wv_dialog
  1435  def _wv_save_dialog
  1452  def _webview2_runtime_version
  1523  def _find_chromium_app_browser
  1538  def _open_app_window_fallback
  1559  def _tell_window_fallback
  1582  def _start_tray_icon
  1732  def _lower_thread_priority
  1754  def _prevent_system_sleep
  1794  def _server_bind_host
  1799  def get_base_path
  1802  def get_data_path
  1817  def _detect_server_edition
  1834  def _port_is_free
  1846  def _port_held_by_stellio
  1856  def _resolve_server_port
  1881  def _local_port
  1937  def _trash_retention_seconds
  1946  def _trash_save_manifest
  1959  def _trash_load_registry
  1977  def _purge_expired_trash
  1999  def journal_log
  2022  def _journal_convert_results
  2029  def _move_file_to_trash
  2073  class _SafeConsoleHandler
  2091  def setup_logging
  2188  def _update_guard_restart
  2218  def _check_required_modules
  2284  def _modules_report_get
  2294  def _modules_report_background
  2309  def formatSize
  2320  def _setup_rar_tool
  2350  def _setup_ffmpeg_tool
  2399  def load_settings
  2409  def save_settings
  2420  def _get_startup_launch_command
  2431  def _get_startup_launch_args
  2442  def _macos_launch_agent_path
  2445  def _linux_autostart_desktop_path
  2448  def _read_startup_registry_command
  2462  def is_startup_enabled
  2470  def is_startup_minimized
  2484  def set_startup_enabled
  2568  def save_cache_on_exit
  2600  def _cleanup_expired_shares
  2612  def _cleanup_slicer_fetch_links
  2619  def _smb_kwargs_for_path
  2643  def encrypt_password
  2654  def _decrypt_v2
  2662  def decrypt_password
  2710  def _is_encrypted_format
  2713  def _is_legacy_encrypted
  2716  def decrypt_account_secret
  2724  def _safe_int
  2732  def migrate_account_passwords_to_random_iv
  2773  def upgrade_legacy_secrets_to_gcm
  2817  def migrate_printer_api_keys
  2839  def get_db
  2848  def _tags_for_paths
  2864  def init_db
  3253  def migrate_print_history
  3297  def migrate_printer_maintenance
  3330  def migrate_stellio_extras
  3447  def migrate_print_photos
  3461  def migrate_manual_filament_spools
  3493  def migrate_users_recovery_code
  3518  def stamp_schema_version
  3584  def _build_bambu_result_from_state
  3652  class BambuPersistentConnection
  3740  def _ensure_bambu_connection
  3760  def _stop_bambu_connection
  3767  def _generate_bambu_mjpeg_stream
  3832  def _generate_bambu_auto_stream
  3843  def _generate_bambu_rtsp_mjpeg_stream
  3897  def _elegoo_sdcp_discover
  3918  def _elegoo_cc2_serial_from_http
  3933  def _elegoo_cc2_deep_merge
  3941  def _elegoo_cc2_register_ok
  3948  def _elegoo_cc2_discover
  3967  def _hosted
  3977  def _safe_quote_pdf_filename
  3986  def _ensure_quote_columns
  3993  def _migrate_legacy_quote_logo
  3999  def _discover_usb_if_loaded
  4004  def _discover_bambu_ssdp
  4051  def _sdcp_is_resin
  4061  def _discover_photon
  4104  def _discover_elegoo_broadcast
  4177  def _discover_flashforge
  4216  def _get_all_lan_prefixes
  4235  def _scan_lan_for_printers
  4322  def _build_elegoo_sdcp_result
  4346  class ElegooSDCPConnection
  4483  def _ensure_elegoo_sdcp_connection
  4503  def _stop_elegoo_sdcp_connection
  4510  def _build_creality_result
  4545  class CrealityConnection
  4630  def _ensure_creality_connection
  4645  def _stop_creality_connection
  4652  def _build_flashforge_result
  4675  class FlashForgePersistentConnection
  4750  def _ensure_flashforge_connection
  4770  def _stop_flashforge_connection
  4787  def _klipper_gcode_meta
  4813  def _klipper_gcode_bounds
  4820  def _build_elegoo_cc2_result
  4848  class ElegooCC2Connection
  4991  def _ensure_elegoo_cc2_connection
  5016  def _fetch_klipper_spoolman_active_spool
  5052  def _stop_elegoo_cc2_connection
  5066  def _clean_external_url
  5082  def _printers_ext_reload
  5109  def _local_printer_reachable
  5124  def _pbase
  5135  def _pbase_is_external
  5139  def _extra_printer_port
  5147  class PrinterManager
  5633  def parse_printer_config
  5652  def is_first_launch
  5660  def hash_pw
  5665  def _scrypt_hex
  5668  def hash_pw_strong
  5672  def verify_pw_strong
  5693  def _is_legacy_hash
  5702  def generate_recovery_code
  5709  def normalize_answer
  5712  def hash_answer
  5715  def verify_answer
  5718  def login_required
  5736  def _block_source_files
  5760  def _request_is_https
  5770  class _AutoSecureSessionInterface
  5783  def _desktop_url
  5790  def _own_ip_addresses
  5815  def _browser_blocked_response
  5834  def _is_extension_origin
  5839  def _extension_cors_preflight
  5852  def _extension_cors_headers
  5860  def _desktop_only_guard
  5884  def _desktop_only_cookie
  5891  def _csrf_protect
  5936  def _is_viewer
  5939  def _viewer_sanitize
  5948  def _viewer_guard
  5988  def _gzip_big_json
  6016  def _gzip_static_files
  6056  def _set_security_headers
  6107  def api_csp_report
  6120  def _handle_payload_too_large
  6124  def _handle_internal_error
  6134  def _step_to_trimesh
  6163  def _amf_to_trimesh
  6238  def _stl_huge_limit
  6253  class ModelTooLargeError
  6257  def _stl_is_huge
  6267  def _stl_binary_count
  6284  def _stl_looks_ascii
  6289  def _stl_is_ascii
  6302  def _stl_ascii_chunks
  6346  def _stl_iter_chunks
  6365  def stl_stream_stats
  6386  def stl_cluster_decimate
  6424  def _check_mesh_fits_in_memory
  6439  def load_model_mesh
  6478  class UnsafeArchiveError
  6481  def _assert_safe_member_path
  6498  def _assert_archive_limits
  6504  def _assert_member_sizes
  6511  def safe_extract_zip
  6519  def safe_extract_tar
  6537  def safe_extract_rar
  6547  def safe_extract_7z
  6561  def is_virtual_archive_path
  6564  def split_virtual_archive_path
  6568  def read_archive_entry_bytes
  6589  def get_cache_key
  6593  def load_file_cache
  6620  def _read_cache_json_safe
  6641  def _atomic_replace
  6659  def save_file_cache
  6687  def note_deleted_paths
  6699  def drop_recently_deleted
  6719  def invalidate_cache
  6727  def _migrate_file_cache_schema
  6799  def _backfill_multiplate_tags
  6861  def _norm_source_path
  6865  def _cache_add_downloaded_file
  6929  def _invalidate_cache_after_download
  6941  def mark_download_complete_and_refresh_thumbnail
  6959  def process_generation_queue
  7164  def _get_transformed_scene_geometries
  7184  def _concatenate_filtering_outliers
  7222  def _parse_3mf_plate_object_ids
  7254  def get_3mf_plate_count
  7263  def _plate_count_memoized
  7276  def _hex_to_rgb
  7287  def _decode_paint_state
  7321  def _read_3mf_color_context
  7368  def _read_3mf_material_groups
  7386  def _export_colored_stl
  7410  def _fast_parse_mesh_block
  7473  def _resolve_3mf_plate_mesh
  7810  def load_3mf_mesh
  7952  def _build_multiplate_overview_mesh
  8017  def create_fallback_thumbnail
  8055  def _draw_fallback_cube
  8070  def _thumb_base_rgb
  8081  def _clean_preview_background
  8115  def _prusa_mono_filament_rgb
  8135  def _extract_3mf_embedded_preview
  8185  def _extract_3mf_plate_montage
  8252  def _consume_thumb_timeout
  8261  def _live_thumb_ghosts
  8268  def _render_cancelled
  8273  def _wait_for_thumb_ghosts
  8297  def _thumb_sig
  8305  def _thumb_json_load
  8314  def _thumb_json_save
  8324  def _thumb_crash_init
  8344  def _thumb_crashed_before
  8353  def _thumb_inflight_mark
  8368  def _thumb_isolate_all_default
  8383  def _thumb_ui_gate_open
  8387  def _thumb_ui_gate_open_later
  8399  def _thumb_ui_gate_wait
  8404  def _thumb_worker_cmd
  8410  def _thumb_crash_record
  8418  def _render_thumb_isolated
  8467  def generate_thumbnail_pyrender
  8547  def _thumb_tmp_path
  8557  def _thumb_tmp_dir
  8568  def _sweep_thumb_tmp
  8591  def _thumb_tmp_space_ok
  8600  def _generate_thumbnail_pyrender_impl
  8885  def _raster_zbuffer
  8956  def _generate_thumbnail_raster
  9063  def _mesh_open_edge_count
  9090  def mesh_really_needs_repair
  9109  def _analysis_hash
  9113  def _analysis_stat
  9121  def analysis_db_get
  9142  def analysis_db_put
  9162  def analyze_3d_file_stored
  9177  def analysis_background_worker
  9240  def thumb_render_migration_worker
  9351  def _record_integrity_hint
  9367  def _take_integrity_hint
  9376  def _analyze_huge_stl
  9397  def _unc_host_unavailable
  9411  def _smb_kwargs_for_any_path
  9429  def analyze_3d_file
  9498  def _flush_analysis_pending
  9522  def _queue_analysis_for_cache
  9543  def get_cached_3d_analysis
  9591  def api_analyze_file
  9675  def _ui_file
  9683  def index
  9688  def ui_script
  9693  def ui_paged_script
  9698  def ui_v113_script
  9704  def ui_planning_script
  9711  def suite_js
  9716  def ui_assistant_script
  9721  def ui_api_tokens_script
  9726  def ui_loginlog_script
  9731  def ui_trace_script
  9735  def ui_management_script
  9739  def ui_filament_tags_script
  9744  def ui_style
  9749  def ui_service_worker
  9760  def _macos_ui_lang
  9772  def _system_ui_lang
  9809  def api_first_launch
  9820  def _check_rate_limit
  9834  def _record_failed_attempt
  9839  def _client_ip
  9842  def _check_ip_rate_limit
  9855  def _record_ip_failure
  9859  def _clear_attempts
  9865  def api_register
  9921  def api_login
  9969  def api_logout
  9976  def api_me
  9986  def _first_login_guard
  9996  def api_first_login
 10020  def _first_account_id
 10025  def _is_account_owner
 10034  def api_accounts_list
 10050  def api_accounts_create
 10087  def api_guests_list
 10102  def api_guests_create
 10126  def api_guests_update
 10147  def api_guests_delete
 10163  def api_get_security_question
 10181  def api_regenerate_recovery_code
 10201  def api_reset_with_recovery
 10248  def api_app_config
 10258  def api_get_sources
 10274  def _network_up
 10298  def _smb_host_reachable
 10310  def _check_one_source_available
 10337  def api_sources_status
 10372  def _count_3d_files
 10391  def api_source_suggestions
 10443  def api_add_source
 10485  def api_add_sources_from_drop
 10556  def api_upload_dropped_files
 10636  def api_update_source
 10689  def api_delete_source
 10763  def api_get_accounts
 10781  def api_get_account
 10804  def api_get_account_key
 10828  def validate_thingiverse_account
 10915  def api_save_account
 10986  def _nexprint_save_token
 11001  def _nexprint_save_credentials
 11017  def _nexprint_load_credentials
 11035  def _nexprint_autofill_js
 11075  def _nexprint_cookie_from_window
 11093  def api_nexprint_browser_login
 11176  def api_nexprint_browser_login_status
 11204  def _host_matches
 11209  def _clean_cookie_header
 11216  def _bl_save_token
 11231  def _bl_save_credentials
 11246  def _bl_load_credentials
 11263  def _bl_autofill_js
 11316  def _bl_scan_jwt
 11326  def _bl_cookies_from_window
 11348  def api_platform_browser_login
 11455  def api_platform_browser_login_status
 11464  def api_save_printables_account
 11488  def api_delete_account
 11503  def _viewer_cache_file
 11516  def _viewer_cache_store
 11548  def _viewer_build_3mf
 11562  def api_file_mesh
 11701  def api_file_plate_count
 11736  def _unique_file_path
 11746  def _rewrite_3mf_model_settings
 11787  def _rewrite_3mf_build_items
 11807  def _rewrite_3mf_xml_parts
 11834  def _split_3mf_plate_to_3mf
 11875  def _split_3mf_plate_to_stl
 11887  class _JobCancelled
 11894  def _purge_split_jobs
 11902  def _run_split_plates
 11938  def api_split_plates
 12017  def api_split_plates_status
 12028  def api_split_plates_cancel
 12042  def _is_hidden_plate_path
 12046  def _thumb_base_path
 12051  def _has_thumb_on_disk
 12056  def _write_thumb_from_3mf_preview
 12076  def _hide_dir_on_windows
 12085  def _rescan_sources_in_background
 12106  def _expand_multiplate_3mf_for_project
 12165  def _expand_project_file_items
 12186  def api_ui_activity
 12195  def api_get_thumb
 12224  def update_cache_thumb_status
 12244  def _schedule_trailing_thumb_flush
 12256  def _run_trailing_thumb_flush
 12266  def flush_pending_thumb_updates
 12303  def pregenerate_thumbnails_on_startup
 12370  def api_thumb_failures
 12382  def api_check_thumb
 12425  def reconcile_thumbnails_with_disk
 12510  def _journal_entry_can_undo
 12525  def api_journal_list
 12555  def api_journal_undo
 12598  def api_thumb_cancel
 12624  def api_thumb_progress
 12663  def api_thumb_pause
 12674  def api_thumb_summary
 12684  def api_generate_thumb_now
 12723  def api_regen_thumb_batch
 12764  def api_analysis_run
 12772  def api_analyze_now
 12784  def api_get_tags
 12796  def api_create_tag
 12820  def api_update_tag
 12845  def api_delete_tag
 12863  def api_restore_tag
 12888  def api_assign_tags
 12916  def api_assign_tags_bulk_add
 12946  def extract_archive_to_disk
 13018  def scan_local_folder
 13081  def scan_smb_folder_recursive
 13169  def _get_or_create_tag
 13183  def _auto_tag_new_files
 13235  def _source_allowed_exts
 13252  def _filter_files_for_source
 13259  def _drop_disabled_type_files
 13281  def _do_background_scan
 13506  def _auto_scan_scheduler
 13540  def _md5_path
 13550  def _cache_listing_shared
 13576  def _read_cache_for_listing
 13590  def _fold
 13595  def _dir_of
 13607  def _listing_sort_spec
 13613  def _listing_sorted
 13627  def _file_print_columns
 13671  def api_file_print_columns
 13685  def _enrich_listing_page
 13734  def _listing_visible
 13739  def _is_bigprint_entry
 13746  def _listing_bp_paths
 13757  def _files_page_fast
 13793  def api_files_summary
 13822  def api_files_lookup
 13854  def api_get_files
 14058  def api_check_changes
 14098  def api_invalidate_cache_route
 14104  def api_scan_status
 14110  def scan_delta
 14132  def api_create_share_link
 14168  def slicer_fetch_file
 14200  def download_shared_file
 14217  def _get_or_create_local_peer_key
 14224  def _get_primary_user_id
 14232  def require_peer_key
 14247  def api_peer_handshake
 14257  def api_peer_receive_file
 14332  class _bulk_source_scope
 14345  def _get_all_source_paths
 14366  def _is_path_within_sources
 14422  def _get_source_root_paths
 14435  def _cleanup_empty_parent_dirs
 14457  def _show_open_with_dialog_windows
 14496  def api_open_file_with
 14535  def api_file_exists
 14593  def api_restore_trash_batch
 14601  def api_restore_trash_batch_core
 14674  def api_rename_file
 14743  def api_find_duplicates
 14790  def _analysis_db_get_many
 14815  def _similar_signature
 14819  def _group_similar
 14838  def _geometric_signatures_match
 14857  def api_find_similar_duplicates
 14954  def api_get_stats
 15096  def api_get_print_history
 15201  def api_delete_print_history
 15219  def api_clear_print_history
 15234  def _sync_print_success_links
 15259  def api_manual_print_history
 15359  def api_printed_files
 15383  def api_print_history_delete_by_file
 15425  def _multiplate_sent_from_parts
 15448  def api_print_history_mark_sent
 15477  def api_print_history_by_file
 15509  def api_rate_print_history
 15550  def api_set_print_history_cost
 15594  def api_get_print_photos
 15624  def api_add_print_photo
 15676  def api_get_print_photo_image
 15695  def api_update_print_photo
 15713  def api_delete_print_photo
 15734  def api_browse_folder
 15756  def api_move_file
 15850  def api_decompress_archive
 15915  def api_archive_extract_entry
 15954  def api_cleanup_archive
 15969  def get_slice_temp_dir
 15983  def _export_reoriented_mesh
 16015  def _slicer_reads_cad_natively
 16023  def _prepare_model_for_slicer
 16055  def _popen_kwargs_silent
 16061  def _slicer_search_roots
 16074  def _find_exe_by_glob
 16085  def _find_exe_in_registry
 16104  def _locate_slicer
 16110  def _macos_search_roots
 16115  def _macos_bundle_executable
 16144  def _find_app_bundle
 16157  def _locate_slicer_macos
 16352  def locate_slicer_by_id
 16378  def _detect_cura
 16416  def detect_installed_slicers
 16452  def get_cached_installed_slicers
 16459  def _parse_duration_to_seconds
 16474  def _seconds_to_result
 16491  def _extract_gcode_from_gcode3mf
 16521  def _filament_length_m_to_weight_g
 16526  def _extract_weight_time_from_gcode_text
 16563  def parse_bambu_orca_gcode3mf
 16570  def parse_slic3r_derived_gcode
 16586  def parse_cura_gcode
 16597  def parse_generic_output
 16607  def _json_profile_type
 16615  def run_silent_slice
 16747  def _slice_cache_set
 16753  def process_slice_estimate_queue
 16858  def detect_platform_from_path
 16870  def find_slicer_by_name
 16882  def _clean_scale_pct
 16890  def _slice_estimate_key
 16898  def _attached_gcode_estimate
 16917  def api_request_slice_estimate
 16953  def _get_cached_slice_estimate_seconds
 16962  def api_get_slice_estimate
 17006  def _resolve_slicer_family
 17026  def _profile_fits_family
 17035  def _normalize_hex_colour
 17042  def _assigned_spool_for_files
 17059  def _filament_profiles_with_colour
 17107  def _embed_profiles_for_slicer
 17141  def _resolve_slicer_profile_paths
 17206  def _is_resin_printer_row
 17211  def _installed_resin_slicer_value
 17224  def _slicer_for_printer
 17251  def api_slicer_process_profiles
 17284  def api_send_to_slicer
 17497  def api_slicer_send_batch
 17607  def api_pick_folder
 17627  def api_pick_file
 17652  def api_test_connection
 17717  def _find_covering_source
 17748  def api_create_download_folder
 17910  def api_download_progress
 17925  def api_download_cancel
 17943  def printables_get_model_files
 17981  def printables_get_download_link
 18031  class NexprintError
 18037  def _nexprint_clean_token
 18047  def _nexprint_json
 18071  def _nexprint_auth_strategies
 18081  def nexprint_get_model_files
 18235  def makerworld_get_model_files
 18446  def _makerworld_save_token
 18465  def makerworld_login_step1
 18498  def makerworld_login_step2
 18527  def makerworld_disconnect
 18545  class ModelPageError
 18551  def _is_public_http_url
 18569  def model_page_get_files
 18632  def _cookie_header_to_dict
 18641  def crealitycloud_get_model_files
 18713  def snapmaker_get_model_files
 18784  def _download_model_page_platform
 18890  def _makerworld_token_for_user
 18902  def _makerworld_url_parts
 18917  def _dl_tag
 18925  def _dl_select
 18930  def _dl_target_dir
 18952  def _dl_existing_names
 18960  def _dl_file_name
 18964  def _dl_choices
 18988  def _thingiverse_list_files
 19008  def _dl_account_secret
 19020  def _dl_listing
 19053  def _normalize_download_url
 19063  def api_download_preview
 19108  def api_download_file
 19809  def _ensure_download_folder_registered
 19844  def save_download_history
 19860  def api_get_download_history
 19879  def api_clear_download_history
 19895  def api_get_file_data
 19928  def _follow_model_notes
 19951  def api_model_notes_get
 19966  def api_model_notes_put
 19991  def api_get_favorites
 20011  def api_toggle_favorite
 20049  def api_get_print_queue
 20067  def api_add_to_print_queue
 20102  def api_remove_from_print_queue
 20125  def api_reorder_print_queue
 20149  def api_presence_heartbeat
 20175  def api_presence_active
 20195  def _notif_kind
 20203  def api_get_notifications
 20231  def _register_toast_identity
 20249  def _send_windows_toast
 20274  def _toast_worker
 20284  def _send_native_notification
 20300  def _send_native_notification_now
 20329  def _server_t
 20344  def _webhook_emit
 20365  def _webhook_active
 20376  def _push_notify_async
 20383  def _push_wanted
 20397  def _normalize_dedup_key
 20402  def _dedupe_notifications_once
 20431  def api_create_notification
 20473  def api_mark_notification_read
 20493  def _notif_category
 20515  def _notif_source
 20539  def api_notifications_all
 20572  def api_notifications_clear_read
 20584  def api_mark_all_notifications_read
 20603  def api_delete_notification
 20620  def _project_effective_status
 20632  def api_get_projects
 20674  def api_create_project
 20707  def api_get_project
 20753  def api_update_project
 20784  def api_delete_project
 20820  def api_restore_project
 20853  def api_add_project_files
 20887  def api_update_project_file
 20960  def _acct_redact
 20969  def _acct_log
 20975  def _acct_json_shape
 20983  def _acct_probe
 21015  def _acct_extract_list
 21033  def _acct_deep_items
 21055  def _acct_ts
 21060  def _acct_first
 21068  def _acct_norm_thingiverse
 21086  def _acct_norm_makerworld
 21113  def _acct_norm_generic
 21164  def _acct_token_for
 21185  def _acct_run_candidates
 21223  def _acct_cands
 21271  def _load_mesh_for_conversion
 21369  def _feedback_repo
 21373  def _feedback_relay
 21379  def _feedback_load
 21391  def _feedback_save
 21398  def _feedback_status
 21411  def _feedback_public
 21425  def _gh_headers
 21433  def _feedback_refresh
 21467  def _feedback_find
 21473  def api_feedback_config
 21484  def api_system_modules
 21513  def _redact_secrets
 21527  def _get_ram_info
 21553  def _printers_tech_summary
 21576  def _collect_diagnostic_info
 21660  def build_diagnostic_zip_bytes
 21676  def _log_tail_counts
 21699  def _collect_health_info
 21771  def api_diagnostic_health
 21783  def api_export_logs
 21795  def api_export_logs_native
 21828  def api_logs_tail
 21868  def api_debug_session_status
 21874  def api_debug_session_enable
 21887  def api_get_settings
 21922  def api_undo_settings
 21936  def api_save_settings
 22056  def load_changelog
 22076  def api_get_suggestions
 22137  def api_onboarding_status
 22171  def api_onboarding_dismiss
 22184  def api_changelog_latest
 22210  def api_changelog_recent
 22231  def api_changelog_seen
 22245  def _fetch_expected_sha256
 22276  def _extract_release_notes_for_lang
 22296  def get_current_app_language
 22304  def get_current_version
 22310  def _release_age_minutes
 22319  def check_for_updates
 22410  def _find_real_content_dir
 22422  def _ps_quote
 22426  def _build_windows_relay_batch
 22488  def _unix_guard_prepare
 22500  def _sh_quote
 22504  def _unix_guard_check_block
 22534  def _version_from_name
 22539  def install_update
 22844  def _update_private_dir
 22854  def _update_url_allowed
 22862  def _update_forbidden
 22876  def _update_file_sha256
 22884  def download_update
 22943  def _check_for_updates_cached
 22958  def api_check_update
 22982  def api_get_version
 22991  def api_download_update
 23019  def api_install_update
 23048  def api_update_last_failure
 23057  def api_update_last_failure_dismiss
 23064  def api_get_printers
 23085  def _extract_bed_config
 23104  def api_add_printer
 23166  def api_discover_printers
 23209  def _klipper_fetch_job_thumbnail
 23229  def api_printer_job_thumb
 23257  def api_printer_status
 23312  def api_printer_upload
 23343  def api_printer_set_brand
 23367  def api_printer_set_power
 23396  def api_printer_camera_stream
 23441  def api_edit_printer
 23528  def api_delete_printer
 23551  def _bambuddy_base
 23565  def _bambuddy_get
 23572  def _bambuddy_clean_config
 23589  def _bambuddy_printer_id
 23596  def _bambuddy_status
 23650  def api_bambuddy_printers
 23683  def api_printer_camera_bambuddy
 23715  def _resolve_printer_camera
 23869  def _ensure_v086_tables
 23912  def _printer_status_cached
 23930  def _extract_jpeg
 23939  def _grab_mjpeg_frame
 23962  def _timelapse_grab_frame
 24032  def _compute_quality_drift
 24086  def api_printer_camera
 24103  def _fetch_moonraker_total_print_hours
 24117  def _serialize_maintenance_task
 24154  def api_printer_maintenance_list
 24211  def api_printer_maintenance_create
 24250  def api_printer_maintenance_reset
 24290  def api_printer_maintenance_update
 24329  def api_printer_maintenance_delete
 24347  def api_printer_add_hours
 24373  def api_printer_maintenance_due
 24422  def _ensure_workshop_tables
 24465  def _least_loaded_printer
 24479  def _num
 24504  def _cleanup_before_exit
 24532  def _desktop_relaunch_command
 24549  def _spawn_delayed_relaunch
 24570  def api_quit_app
 24598  def api_save_cache
 24644  def _visual_ollama_opts
 24649  def _visual_local_check
 24654  def _material_ref_block
 24659  def _autofill_actual_print_time
 24697  def _sosprint_status_with_timeout
 24711  def _sosprint_printer_env_block
 24834  def api_sos_print_gcode_analyze
 24872  def api_ollama_sos_print_questions
 24988  def api_ollama_sos_print_next_question
 25211  def _prepare_sosprint_photo_b64
 25223  def _save_sosprint_conversation_photo
 25241  def api_ollama_sos_print
 25469  def _sosprint_serialize_conversation
 25508  def api_sos_print_conversations_list
 25531  def api_sos_print_conversation_get
 25540  def api_sos_print_conversation_delete
 25568  def api_sos_print_conversation_photo
 25590  def api_sos_print_conversation_add_photo
 25615  def api_sos_print_conversation_resolve
 25647  def api_sos_print_conversation_reopen
 25657  def api_ollama_semantic_search
 25777  def _analyze_mesh_for_recommendation
 25811  def _get_profile_success_stats
 25853  def _build_slim_profiles_with_history
 25865  def _resolve_recommended_profile_id
 25875  def _profile_matches_printer
 25881  def _filter_profiles_by_selection
 25893  def _find_selected_filament_profile
 25904  def _build_filament_context_note
 25922  def _format_duration_fr
 25928  def _estimate_print_seconds
 25966  def _build_process_filament_note
 25985  def api_ollama_recommend_profile
 26106  def _pack_footprints_shelf
 26141  def _pack_footprints
 26169  def _get_polygon_footprint
 26178  def _pack_polygons
 26236  def api_nesting_arrange
 26339  def api_ollama_recommend_profile_batch
 26429  def _get_spoolman_slots
 26434  def _slot_usable_g
 26443  def _slot_needs_spool_change
 26449  def _get_spool_remaining_g
 26473  def _check_restock_for_files
 26514  def api_ai_restock_check
 26526  def _get_required_weight_for_file
 26562  def _compute_estimated_cost
 26639  def _get_material_for_file
 26660  def _compute_eco_estimate
 26702  def api_eco_estimate
 26713  def _get_bambu_ams_slots
 26752  def _get_manual_filament_slots
 26812  def _tigertag_lookup_email
 26854  def _tigertag_login_throttled
 26868  def tigertag_password_login
 26934  def _tigertag_server_extra_roots
 26958  def _tigertag_studio_platform_bases
 26968  def _tigertag_studio_candidate_roots
 26996  def _tigertag_studio_scan_tokens
 27077  def tigertag_auto_detect_studio
 27159  def api_filament_spools
 27218  def _shop_site_key
 27230  def _load_ofd_shops
 27244  def _merge_ofd_shops
 27268  def load_useful_links
 27272  def _load_useful_links_base
 27293  def api_links
 27312  def _low_stock_thresholds
 27326  def _is_low_stock
 27335  def _spool_search_query
 27346  def _brand_key
 27351  def _shop_brand_aliases
 27368  def _shop_matches_brand
 27386  def _brand_shop_query
 27401  def _spool_buy_info
 27436  def api_filament_buy_links
 27477  def _prev_month
 27485  def _report_period_bounds
 27503  def _monthly_report_data
 27511  def _report_data_range
 27574  def api_report_monthly
 27593  def api_report_period
 27619  def build_report_pdf_bytes
 27701  def api_report_export
 27714  def api_report_export_native
 27748  def api_spool_report
 27805  def _model_ref_from_url
 27820  def _parse_remote_dt
 27837  def _fingerprint
 27842  def _printables_fetch_state
 27876  def _makerworld_fetch_state
 27901  def _thingiverse_fetch_state
 27921  def _insert_notification_once
 27937  def _model_updates_collect
 27957  def _thingiverse_token_for
 27971  def _check_one_model_update
 28037  def _model_updates_run
 28068  def api_model_updates_check
 28082  def api_model_updates_list
 28109  def api_model_updates_dismiss
 28130  def _append_stock_aware_warnings
 28211  def _filament_info_for_file
 28276  def _shop_norm
 28281  def _shop_tokens
 28285  def _hex_to_color_group
 28317  def _build_spool_spec
 28346  def _eval_product
 28367  def _shop_http_get
 28378  def _shop_platform
 28392  def _shop_origin
 28398  def _shop_base
 28408  def _price_str
 28416  def _shop_search_shopify
 28449  def _html_text
 28454  def _prestashop_parse_html
 28476  def _page_availability
 28488  def _shop_search_prestashop
 28536  def _shop_search_woocommerce
 28561  def _check_shop
 28593  def load_filament_shops
 28606  def _search_spool_in_shops
 28735  def api_filament_shop_availability
 28749  def api_filament_low_stock
 28809  def _restock_threshold_g
 28817  def _restock_key
 28821  def _restock_collect_spools
 28866  def _restock_forecast_days
 28874  def _forecast_daily_use
 28913  def api_filament_restock
 28982  def api_filament_restock_flag
 29009  def api_filament_restock_snooze
 29036  def _bed_fit
 29054  def _append_bed_fit_warnings
 29108  def api_pre_print_check
 29201  def api_filament_compatibility
 29271  def _slot_matches_material
 29283  def api_filament_printable_files
 29333  def api_filament_printable_now
 29406  def api_list_tigertag_spools
 29454  def _spool_import_norm
 29460  def _spool_import_color_hex
 29485  def _spool_import_read_table
 29523  def _spool_import_to_float
 29536  def _spool_import_cell_text
 29546  def _spool_import_parse
 29613  def api_manual_spools_import_preview
 29635  def api_manual_spools_import
 29678  def _consume_filament_slot
 29701  def get_local_ip
 29752  def api_slicers_installed
 29766  def api_slicers_discover
 29800  def api_slicers_discover_decline
 29808  def pwa_manifest
 29843  def api_network_info
 29853  def api_ping
 29881  def get_remote_state
 29886  def _set_remote_state
 29891  def _get_cloudflared_path
 29924  def start_remote_access
 30027  def restart_remote_access
 30033  def _kill_orphan_cloudflared
 30056  def stop_remote_access
 30076  def api_qrcode
 30146  def api_remote_access
 30156  def api_remote_access_toggle
 30178  def _remote_start_kwargs
 30186  def _normalize_custom_remote_url
 30214  def api_remote_access_custom
 30236  def api_remote_access_disable_custom
 30253  def api_remote_access_configure
 30281  def api_remote_access_disable_fixed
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
| `modules/integrity_check.py` | 333 | Stellio — Vérification d'intégrité des fichiers (état, progression, annulation) | `/api/integrity/check`, `/api/integrity/cancel`, `/api/integrity/progress` |
| `modules/intelligence.py` | 508 | Stellio Intelligence (v1.1.7) — recommandation de réglages et causes probables d'échec, apprises de TES impressions notées. | `/api/intelligence/feedback`, `/api/intelligence/feedback/add`, `/api/intelligence/overview`, `/api/intelligence/recommend` … (+1) |
| `modules/job_manager.py` | 299 | Stellio — gestionnaire central des tâches de fond (1.1.7). | `/api/jobs`, `/api/jobs/<job_id>`, `/api/jobs/<job_id>/cancel`, `/api/jobs/<job_id>/pause` … (+1) |
| `modules/license_watch.py` | 198 | Stellio — alertes d'expiration de licence (1.1.7). | `/api/licenses/expiring`, `/api/files/license-expiry` |
| `modules/login_log.py` | 151 | Stellio — journal des connexions (1.1.6) : qui s'est connecté, quand, depuis quelle adresse, et les tentatives échouées. | `/api/auth/log` |
| `modules/migrations.py` | 224 | Stellio — migrations de base de données versionnées (1.1.7). | `/api/db/migrations` |
| `modules/model_diff.py` | 326 | Stellio — diff 3D visuel entre deux versions d'un modèle (1.1.7). | `/api/model-diff` |
| `modules/model_facts.py` | 328 | Stellio — faits sur chaque modèle (1.4.3). | `/api/facts/status`, `/api/facts/build`, `/api/facts/slicer-check` |
| `modules/model_lighten.py` | 145 | Stellio — version allégée d'un STL volumineux (1.1.7). | `/api/files/lighten` |
| `modules/model_versions.py` | 338 | Stellio — versions d'un modèle (v1.1.3) | `/api/versions`, `/api/versions/save`, `/api/versions/restore`, `/api/versions/delete` … (+2) |
| `modules/open_filament_db.py` | 446 | Stellio — catalogue Open Filament Database (OFD) | `/api/ofd/status`, `/api/ofd/refresh`, `/api/ofd/import-file`, `/api/ofd/search` … (+4) |
| `modules/openprinttag.py` | 817 | Stellio — OpenPrintTag (étiquettes NFC de bobines, standard ouvert de Prusa Research, licence MIT) | `/api/openprinttag/decode`, `/api/openprinttag/import`, `/api/openprinttag/export/<int:spool_id>`, `/api/openprinttag/aux` |
| `modules/part_dossier.py` | 143 | Stellio — fiche pièce (1.1.7) : tout ce que Stellio sait d'un modèle, sur une seule page. | `/api/part-dossier` |
| `modules/plugin_host.py` | 503 | Stellio — plugins intégrés (1.1.7). | — |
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
| `modules/slicer_import.py` | 579 | Stellio — Profils de slicer : lecture, normalisation, import (base de slicer_profiles) | — |
| `modules/slicer_profiles.py` | 421 | Stellio — profils de slicer (import, affectation, détection automatique, synchronisation) | `/api/slicer-profiles`, `/api/slicer-profiles/import`, `/api/slicer-profiles/import-json`, `/api/slicer-profiles/<profile_id>/printer` … (+4) |
| `modules/slicer_project.py` | 196 | Stellio — projet 3MF temporaire pour l'envoi au slicer. | — |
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
| `interface/index.html` | 6070 |
| `interface/loginlog.js` | 38 |
| `interface/management.js` | 371 |
| `interface/paged.js` | 217 |
| `interface/planning.js` | 248 |
| `interface/script.js` | 30234 |
| `interface/style.css` | 11519 |
| `interface/suite.js` | 1580 |
| `interface/sw.js` | 72 |
| `interface/trace.js` | 189 |
| `interface/v113.js` | 580 |

### Pages et fenêtres de `interface/index.html`

```
   667  page-dashboard
  1041  page-library
  1051  page-stats
  1152  page-projects
  1180  page-management
  1188  page-print-queue
  1209  page-gallery
  1231  page-timelapses
  1240  page-printed
  1263  page-history
  1335  page-filters
  1361  page-filters-size-min
  1362  page-filters-size-max
  1371  page-settings
  2963  page-repair
  3029  page-trace
  3038  page-plugin-view
  3042  page-plugins
  3049  page-suite
  3056  page-planning
  3091  modal-planning-settings
  3098  page-bigprint
  3214  page-converter
  3290  page-sosprint
  3566  page-acct-likes
  3576  page-acct-creations
  3586  page-printers
  3601  page-resin
  3604  page-spoolman
  3804  modal-select-type
  3826  modal-backup-options
  3877  modal-local-manual
  3903  modal-smb
  3948  modal-nfs
  3985  modal-slicer-import-assign
  4004  modal-slicer
  4060  modal-merge3mf
  4098  modal-nesting
  4157  modal-confirm
  4175  modal-3d-viewer
  4238  modal-partners
  4250  modal-feedback-code
  4282  modal-feedback-code-view
  4299  modal-feedback
  4377  modal-about
  4445  modal-trash
  4469  modal-journal
  4494  modal-shortcuts
  4534  modal-source-types
  4563  modal-rename-source
  4587  modal-filters
  4781  modal-tag-manager
  4831  modal-bulk-tag
  4861  modal-download
  5072  modal-add-remote-instance
  5107  modal-add-printer
  5384  modal-already-printed
  5417  modal-file-actions
  5538  modal-file-metadata
  5548  modal-print-photos
  5580  modal-photo-source
  5603  modal-share-file
  5640  modal-move-file
  5669  modal-delete-file
  5687  modal-rename-file
  5709  modal-split-plates
  5747  modal-duplicates
  5782  modal-qrcode-remote
  5835  modal-qrcode-apk
  5881  modal-whats-new
  5912  modal-bulk-rename
  5983  modal-repair-diff
  6048  modal-bp-picker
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
  6725  showToast
  6742  showProgressToast
  6770  postFormWithProgress
  6792  showUndoToast
  6838  showGenericUndoToast
  6934  checkSpoolmanAutoDiscovery
  6966  checkSlicerDefaultDiscovery
  6976  showSlicerDefaultPopup
  7052  checkAccountsStatusOnStartup
  7087  startAutoFileMonitor
  7126  escapeHtml
  7132  escapeJs
  7142  formatSize
  7148  openLinksModal
  7185  openModal
  7191  loadSourceSuggestions
  7238  closeModal
  7246  pickPhoto
  7283  loadFileMetadata
  7294  addSource
  7313  loadRemoteInstances
  7330  discoverRemoteInstances
  7362  addDiscoveredRemoteInstance
  7370  _renderRemoteInstances
  7394  copyLocalPeerKey
  7403  openAddRemoteInstanceModal
  7448  pingRemoteInstance
  7465  deleteRemoteInstance
  7477  sendFileToRemoteInstance
  7495  _openSendToInstancePicker
  7527  _doSendToRemoteInstance
  7531  _sendToRemoteInstanceNow
  7547  _openRemoteFolderPicker
  7637  loadSources
  7649  renderSources
  7660  window.openSourceTypes
  7674  window.toggleAllSourceTypes
  7679  window.saveSourceTypes
  7704  window.editSourceName
  7715  showConfirmModal
  7728  deleteSource
  7759  _kickFileAnalysis
  7770  loadFiles
  7846  warnUnavailableSources
  7853  pollScanProgress
  7927  updateScanBadge
  7945  showScanBadge
  7965  hideScanBadge
  7977  updateFooterCounts
  8002  _detailSortFn
  8022  _folderFilesSort
  8027  _headerSortValue
  8031  refreshFilePrintColumns
  8054  _detailDate
  8059  _detailDuration
  8076  buildDetailsHeader
  8105  applySorting
  8141  _applyThumbPausedUI
  8155  toggleThumbPause
  8166  startThumbProgressMonitor
  8238  _applySourceMap
  8248  _markNetworkSourcesDown
  8254  loadSourceStatus
  8276  _sourceStateHtml
  8280  _refreshSourceBadges
  8290  _loadDashboardSources
  8298  _renderDashboardSources
  8344  _fileInfoFetchMeta
  8364  _fileInfoLoadCostSettings
  8385  window.openFileInfoModal
  8692  renderFileCard
  8785  window.toggleSelectionMode
  8800  window.toggleFileSelection
  8822  window.selectAllFiles
  8828  updateSelectionCount
  8834  _stockConfirmMessage
  8838  _batchSpoolStep
  8908  _slicerBatchPost
  8922  window.sendSelectedToSlicer
  8949  window.deleteSelectedFiles
  8992  _pollRegeneratedThumbs
  9036  window.regenSelectedThumbnails
  9069  buildLibraryEmptyStateHTML
  9099  _libFolderCollapsed
  9100  _libFolderSave
  9120  renderFiles
  9180  buildFolderBlock
  9204  armMoreSentinel
  9231  renderChunk
  9271  window._libRenderEnsure
  9287  startPendingThumbPolling
  9333  startThumbnailGeneration
  9339  processBatch
  9380  updateFileThumbnail
  9404  startThumbAutoRefresh
  9440  startThumbFailureMonitor
  9461  showThumbSummaryModal
  9514  loadTags
  9525  renderTagFilters
  9536  updateSidebarCounts
  9550  openTagModal
  9553  openTagManagerModal
  9612  createGlobalTag
  9643  applyTagsToFile
  9672  openBulkTagModal
  9689  openBulkRenameModal
  9708  _toggleBulkRenameFields
  9714  _computeBulkRenameName
  9742  window.updateBulkRenamePreview
  9764  window.applyBulkRename
  9810  applyTagsToSelection
  9840  window.deleteTag
  9868  window.editTag
  9893  updateThingiverseFooterStatus
  9900  _fillDownloadSources
  9916  loadDownloadSources
  9939  openDownloadModal
  9952  chooseDownloadFiles
  9994  handleDownload
 10022  startDownload
 10073  createDownloadToast
 10086  updateDownloadToast
 10103  removeDownloadToast
 10113  reorganizeDownloadToasts
 10124  cancelDownload
 10137  window.openCreateFolderModal
 10278  window.browseDownloadLocation
 10293  _factsFilterFromDom
 10300  _factsFilterToDom
 10308  _filterByFacts
 10328  refreshFactsStatus
 10336  runFactsIndex
 10359  _filterByAdvancedFilters
 10378  applyFilters
 10398  toggleAstuceSubmenu
 10411  openFiltersModal
 10433  applyFiltersFromModal
 10472  resetFilters
 10516  renderSmartCollections
 10532  window.toggleSmartCollection
 10539  _loadSavedFilters
 10547  _persistSavedFilters
 10551  renderSavedFiltersList
 10568  window.saveCurrentFilterSet
 10591  window.applySavedFilterSet
 10615  window.deleteSavedFilterSet
 10621  renderFilterTagsModal
 10642  openFileWith
 10668  _fillPrinterSlicerSelect
 10681  _slicerLabelFor
 10686  _refreshSlicerPrinterHint
 10708  sendToSlicer
 10727  _loadSlicerQuickEstimate
 10768  _runPrePrintCheck
 10792  _loadProcessProfileSelect
 10830  _spoolDotHex
 10834  _spoolDotGradient
 10841  _spoolDotStyle
 10848  _slicerSpoolRefresh
 10874  _slicerSpoolRenderOptions
 10883  window.filterSlicerSpools
 10886  _loadSlicerSpoolBox
 10919  window.onSlicerSpoolChange
 10946  recenterViewerCamera
 10955  disposeViewer3D
 11015  _sourceUnavailableReason
 11033  showSourceUnavailablePopup
 11056  open3DViewer
 11081  sendViewerFileToSlicer
 11089  updatePlateNavUI
 11106  goToPlate
 11114  close3DViewer
 11139  makeAxisLabelSprite
 11161  buildAxisGizmo
 11185  _getViewerOrientationMatrix
 11197  setViewerOrientation
 11227  computeOverhangVertexColors
 11270  _scoreMeshOrientation
 11320  computeOrientationSuggestions
 11352  suggestBestOrientation
 11389  _explainOrientationSuggestion
 11415  _applySuggestedOrientation
 11426  toggleOverhangView
 11438  _viewerLiftRGB
 11445  _viewerLiftColorArray
 11456  _syncViewerColorAttr
 11464  _createViewerRenderer
 11484  load3DModel
 11661  loadSlicerSettings
 11702  _profileTypeMeta
 11710  loadSlicerProfiles
 11725  showSlicerAutoImportPopup
 11771  filterSlicerProfiles
 11776  filterSlicerProfilesByType
 11781  _populatePrinterSelects
 11807  _populateMaterialSelects
 11842  renderSlicerProfiles
 11915  reassignSlicerProfilePrinter
 11929  confirmSlicerProfileMatch
 11933  reassignSlicerProfileType
 11948  importSlicerProfiles
 11973  _confirmSlicerImportWithoutPrinters
 11986  window.openSlicerProfileFilePicker
 11994  window.openSlicerImportAssignModal
 12018  confirmSlicerImportAssign
 12068  autoDetectSlicerProfiles
 12097  importSlicerProfileJson
 12125  saveSlicerProfilesWatchDir
 12159  refreshSlicerProfiles
 12183  deleteSlicerProfile
 12202  _t3
 12210  requestProfileRecommendation
 12248  _fmtDurationSec
 12256  renderProfileSuggestions
 12295  _useSuggestedProfile
 12314  _refineSuggestionTime
 12349  renderProfileRecommendation
 12379  openNestingModal
 12392  runNesting
 12425  renderNestingPreview
 12461  requestBatchProfileRecommendation
 12500  sendNestedPlateToSlicer
 12507  _hexToRgb
 12511  _shadeColor
 12518  applyCustomAccent
 12525  clearCustomAccent
 12531  _getPaletteId
 12536  _getCustomColors
 12544  _saveCustomColors
 12550  applyCustomColors
 12555  _syncThemeColorMeta
 12561  applyPalette
 12568  _rgb2hsl
 12579  _hsl2hex
 12585  _paletteFromPixels
 12610  _buildPalette
 12628  _getMatchedPalette
 12635  _isMatchedActive
 12640  _applyMatchedPalette
 12647  _syncMatchedCard
 12658  _matchColorsToBackground
 12681  _cssColorToHex
 12691  _currentBgUrl
 12697  _getBgOpts
 12705  _bgFocusX
 12715  applyBackgroundImage
 12738  _downscaleImageToDataUrl
 12754  setBackgroundImageFromFile
 12768  resetBackgroundImage
 12772  removeBackgroundImage
 12777  refreshBackgroundControls
 12789  _wireBackgroundControls
 12814  buildThemeEditor
 12938  refreshThemeEditor
 12956  applyTheme
 12966  applyFabricant
 12969  initSettings
 13053  _accordIsPopup
 13056  _accordPopupKey
 13057  _accordClosePopup
 13067  _accordOpenPopup
 13080  toggleAccord
 13107  normalizeSpoolmanUrl
 13122  saveSpoolmanUrl
 13148  loadSpoolmanSettings
 13172  deleteSpoolmanUrl
 13196  loadOllamaSettings
 13224  applyAiEnabledUI
 13254  applyOrientationSuggestAiState
 13263  applyProfileRecommendAiState
 13275  applySosprintAiState
 13288  toggleAiEnabled
 13307  applyAutoScanUI
 13315  toggleAutoScanEnabled
 13334  saveAutoScanInterval
 13357  loadAutoScanSettings
 13371  loadThumbColorSetting
 13382  loadThumbPerfSetting
 13392  window.applyThumbPerf
 13405  _syncSplashTheme
 13423  _thumbIsManual
 13424  _syncThumbColorControls
 13432  window.setThumbManual
 13444  _followThumbColor
 13456  resetThumbColor
 13463  applyThumbColor
 13496  loadManualInventorySettings
 13508  toggleManualInventoryEnabled
 13534  applyLaunchAtStartupUI
 13543  toggleLaunchAtStartup
 13569  toggleLaunchMinimized
 13591  loadStartupSettings
 13621  formatCost
 13627  applyCurrencySymbols
 13633  _sourceLabelFor
 13640  renderSpoolsList
 13671  loadCostSpoolsFromInventory
 13705  updateSpoolPrice
 13712  setDefaultSpool
 13719  applyCommercialFlag
 13732  window.onCommercialToggle
 13742  onSettingsPrinterPowerSelectChange
 13752  loadPrintCostSettings
 13788  savePrintCostSettings
 13854  _renderQuoteLogoPreview
 13877  _fillQuoteSettingsForm
 13893  onQuoteLogoSelected
 13922  removeQuoteLogo
 13928  window.fillQuoteTermsDefault
 13930  saveQuoteSettings
 13971  toggleOllamaGuide
 13978  copyOllamaCmd
 13989  copyOllamaGuideCmd
 13995  ollamaErrorMessage
 14009  _aiProviderInfo
 14013  loadAiProviderSettings
 14024  refreshAiProviderUI
 14056  onAiProviderChange
 14086  saveAiProviderKey
 14107  deleteAiProviderKey
 14121  saveAiProviderModel
 14134  _aiCloudStatus
 14144  listAiProviderModels
 14164  testAiProvider
 14188  testOllamaConnection
 14238  recommendOllamaModel
 14304  saveOllamaSettings
 14320  ollamaAutoTag
 14381  ollamaAddSuggestedTag
 14426  mergeSosprintHypotheses
 14436  getSosprintFormValues
 14447  _sosprintSettingsMode
 14452  _sosprintProfileState
 14456  updateSosprintSettingsVisibility
 14470  getSosprintPrintSettings
 14495  renderSosprintGcode
 14518  clearSosprintGcode
 14525  setSosprintGcode
 14530  analyzeSosprintGcode
 14570  loadSosprintProfiles
 14594  onSosprintProfileChange
 14610  onSosprintProfileStateChange
 14614  setSosprintPrintSettings
 14646  setSosprintPhoto
 14672  clearSosprintPhoto
 14744  runSosprintDiagnosis
 14889  renderSosprintSuspects
 14918  renderSosprintQuestionStep
 14946  resetSosprintInvestigation
 14956  resetSosprintResolveBox
 15082  loadSosprintHistory
 15131  resumeSosprintConversation
 15196  deleteSosprintConversation
 15400  getSpoolmanUrl
 15411  loadSpoolmanPage
 15479  loadSpoolmanServer
 15515  loadManualSpoolInventory
 15549  _manualSpoolFilterValue
 15557  _manualSpoolFilterState
 15566  _populateManualSpoolFilterOptions
 15586  _applyManualSpoolFiltersAndSort
 15610  _bindManualSpoolFilterListeners
 15636  renderManualSpoolGrid
 15644  _renderManualSpoolCards
 15738  openSpoolInventoryModal
 15821  saveSpoolInventoryEntry
 15856  openSpoolImportModal
 15889  previewSpoolImport
 15925  confirmSpoolImport
 15947  toggleArchiveManualSpool
 15960  deleteManualSpoolFromInventory
 15977  _tf
 15983  applyRoleUI
 16003  _extrasGetPrinters
 16012  _extrasPrinterOptions
 16017  _extrasNumInput
 16021  _initSpoolDetailExtras
 16037  _extrasFmtDate
 16041  _loadSpoolDrying
 16052  _dryPost
 16066  _renderSpoolDrying
 16139  _calibSummary
 16151  _loadSpoolCalib
 16164  _renderSpoolCalib
 16224  _loadSlicerCalibBox
 16253  _partCatLabel
 16258  openPartsModal
 16288  loadParts
 16336  _partsShowForm
 16371  _maintenancePartOptions
 16380  _maintenancePartOptionsHtml
 16386  _refreshMaintenancePartSelect
 16392  _handleMaintenanceResetPart
 16402  checkPartsLowAlerts
 16416  checkDryingDueAlerts
 16431  checkStellioExtrasAlerts
 16438  loadGuests
 16476  loadAccounts
 16492  createAccount
 16517  createGuest
 16535  _prePrintWarningHtml
 16560  _pushShowProviderFields
 16565  loadPushSettings
 16580  _collectPushSettings
 16590  savePushSettings
 16598  testPush
 16608  _collectMqttSettings
 16624  loadMqttSettings
 16644  refreshMqttStatus
 16656  saveMqttSettings
 16664  testMqtt
 16682  _reportFmtGrams
 16683  _reportFmtHours
 16684  _reportDelta
 16696  _reportTitle
 16700  _reportLoadFreq
 16703  _reportSaveFreq
 16705  _reportIso
 16706  _reportParseIso
 16708  _reportModel
 16734  _reportPeriodLabel
 16750  openMonthlyReport
 16800  _reportShift
 16812  loadReport
 16849  exportReportCsv
 16862  exportReport
 16900  _loadSpoolReport
 16936  loadModelUpdates
 16956  _renderModelUpdates
 17008  autoCheckModelUpdates
 17024  _detailFromSpoolman
 17049  _detailFromManual
 17068  _detailFromTigerTag
 17090  _typicalTempsFor
 17095  showSpoolDetailPopup
 17205  renderSpoolmanGrid
 17258  updateAccountBadge
 17274  showAccountKeyConfigured
 17280  showAccountKeyInput
 17301  saveAccountKey
 17326  nexprintBrowserLogin
 17372  platformBrowserLogin
 17422  makerWorldStep1
 17452  makerWorldStep2
 17474  makerWorldReset
 17484  makerWorldShowLogin
 17492  makerWorldOnConnected
 17509  makerWorldDisconnect
 17525  tigerTagAutoDetectStudio
 17551  tigerTagPasswordLogin
 17580  loadTigerTagStudioDir
 17589  saveTigerTagStudioDir
 17620  tigerTagOnConnected
 17632  tigerTagShowLogin
 17640  tigerTagDisconnect
 17657  loadTigerTagSpools
 17676  startTigerTagAutoRefresh
 17691  _materialRank
 17706  _materialSections
 17728  _observeMaterialGrid
 17739  _fitMaterialBodies
 17773  _spoolGroupKey
 17777  _spoolGroupBadge
 17785  _openSpoolGroupPopup
 17811  _deleteSpoolFromGroup
 17827  renderTigerTagGrid
 17878  loadAccountBadges
 17925  setupNavDragAndDrop
 17962  getNavOrderFromList
 17965  applyNavOrderToSidebar
 17973  applyNavOrderToList
 17981  onNavOrderChanged
 17995  loadNavOrder
 18018  setupEventListeners
 18079  loadSecurityQuestionFor
 18160  showRecoveryCodeModal
 18220  updateHeaderVisibilityForPage
 18257  resetGlobalSearch
 18322  openMobileSidebar
 18327  closeMobileSidebar
 18332  toggleMobileSidebar
 18362  setPluginUpdatesBadge
 18376  refreshPluginUpdatesBadge
 18393  _pluginsSeenGet
 18396  setPluginNewBadge
 18404  _pluginsCheckNew
 18410  markPluginsSeen
 18426  applyLibraryView
 18486  _uploadDroppedFiles
 18523  window.__stellioHandleDroppedPaths
 18677  handleFilePicker
 18712  rebuildFilteredFiles
 18743  _photoErr
 18754  _photoResize
 18762  _photoRefreshIndex
 18784  window._photoIndexCtl
 18789  window.openPhotoSearch
 18850  cancelSemanticSearch
 18872  isSemanticQuery
 18880  setSearchMode
 18905  runSemanticSearch
 18982  handleSearchInput
 19031  clearSearchInput
 19043  getRecentSearches
 19051  saveRecentSearch
 19060  removeRecentSearch
 19065  clearRecentSearches
 19069  renderRecentSearchesDropdown
 19107  setupRecentSearches
 19136  openMobileSearch
 19141  closeMobileSearch
 19149  toggleNavItem
 19240  _openInPcSlicer
 19263  _slicerLabel
 19265  _confirmSendToSlicer
 19432  window.selectFolderFiles
 19449  updateFolderSelectionBar
 19470  window.sendFolderSelectionToSlicer
 19480  window.clearFolderSelection
 19491  window.testFolderFiles
 19492  window.testBatchSend
 19493  window.testBatchPreview
 19511  loadRepairFiles
 19532  _repairCountLabel
 19536  updateRepairHero
 19553  renderRepairFiles
 19571  scanUnanalyzedFiles
 19621  updateRepairBadge
 19629  showRepairDiff
 19674  window.repairFile
 19719  window.repairAndRegenThumb
 19768  loadConverterFiles
 19783  getConverterFilteredList
 19798  renderConverterFiles
 19830  window.toggleConverterFileSelection
 19838  updateConverterActionState
 19860  window.convertSingleFile
 20243  checkPrinterCompatibility
 20279  displayCompatibilityIndicator
 20329  window.addPrinter
 20424  window.loadBambuddyPrinters
 20445  window.editPrinter
 20513  window.loadStats
 20632  _getRatingReasonLabels
 20644  _renderHistoryCostBadge
 20658  toggleCostEditor
 20681  saveHistoryCost
 20717  _renderHistoryRatingBlock
 20740  _resetHistoryRating
 20755  toggleFailureReasonPicker
 20769  _onFailureReasonChange
 20782  confirmFailureRating
 20792  rateHistoryEntry
 20814  _populateHistoryPlatformFilter
 20827  window.applyHistoryFilters
 20831  window.resetHistoryFilters
 20843  _historyFilterParams
 20856  _historyWeekLabel
 20867  _renderHistoryPager
 20880  window.historyGoToWeek
 20886  window.loadHistory
 21001  _refreshHistoryDay
 21010  _historyTraceChip
 21018  _historyTraceButton
 21026  window.toggleHistoryDay
 21034  _checkHistoryFileExists
 21044  window.viewHistoryFile
 21052  window.reprintHistoryFile
 21061  loadDownloadHistory
 21107  _blinkFileCard
 21127  _resolveLibraryPath
 21137  window.goToFileInLibrary
 21206  window.clearDownloadHistory
 21218  window.deleteHistoryEntry
 21232  window.clearAllHistory
 21249  loadPrinters
 21260  formatDuration
 21270  renderPrinters
 21324  _setupPrinterCardCameras
 21342  _startPrinterCardCamera
 21359  _stopPrinterCardCamera
 21372  _isResin
 21373  _printerOfflineLogoHtml
 21379  _setPrinterCardOffline
 21400  stopAllPrinterCardCameras
 21406  _costElecLabel
 21408  getPrinterIcon
 21416  _renderSpoolChips
 21443  _miniWidgetSuppressed
 21447  _applyMiniWidgetVisibility
 21459  _updateMiniPrinterWidget
 21486  window.dismissMiniPrinterWidget
 21492  window._openMiniWidgetTarget
 21502  _normalizePrintJobName
 21512  _findLibraryFileForPrintJob
 21527  _printJobThumbError
 21533  _updatePrinterCardJob
 21564  initAccountCardsCollapsible
 21593  refreshAllPrinters
 21680  _checkMaintenanceBadge
 21703  openMaintenanceModal
 21852  renderMaintenanceBrandRecommendations
 21875  onMaintenanceBrandChange
 21891  quickAddRecommendedTask
 21908  loadMaintenanceTasks
 21936  renderMaintenanceTasks
 21979  toggleEditMaintenanceTask
 22003  saveMaintenanceTaskEdit
 22027  addMaintenanceTask
 22051  resetMaintenanceTask
 22065  deleteMaintenanceTask
 22079  addManualHours
 22101  startMaintenanceDueChecker
 22107  checkMaintenanceDueGlobal
 22124  showMaintenanceAlertPopup
 22148  checkLowStockOnStartup
 22160  showLowStockToast
 22196  showLowStockListPopup
 22230  _openShopUrl
 22234  showLowStockShopPopup
 22372  openPrinterMonitor
 22396  initMonitorUI
 22458  fetchAndUpdateMonitor
 22465  updateMonitorUI
 22540  _formatPrinterFinishedAt
 22553  loadPrinterCamera
 22587  closePrinterMonitor
 22601  renderTempRow
 22610  refreshPrinterStatus
 22615  deletePrinter
 22633  window.openAddPrinterModal
 22650  _printerTypeLabel
 22655  window.discoverPrinters
 22695  window.applyDiscoveredPrinter
 22721  window.togglePrinterFields
 22770  window.manualCheckUpdate
 23105  window.showQuitConfirmation
 23152  loadAppVersion
 23178  onDiagnosticAccordToggle
 23193  refreshDebugSessionStatus
 23207  enableDebugSessionAndRestart
 23235  startDiagnosticConsolePoll
 23245  stopDiagnosticConsolePoll
 23251  pollDiagnosticConsole
 23286  _journalFolder
 23292  openJournalModal
 23298  loadJournal
 23329  undoJournalEntry
 23341  _loadDashboardHealth
 23362  openHealthAlertsPopup
 23396  _trashKindLabel
 23400  _trashLeft
 23406  _trashSub
 23415  _fetchTrashItems
 23424  _updateTrashBadge
 23430  refreshTrashBadge
 23436  showTrashedToast
 23451  _loadDashboardTrash
 23471  _trashRefreshViews
 23480  restoreTrashItem
 23496  window.restoreTrashBatch
 23498  purgeTrashItem
 23511  emptyTrash
 23524  saveTrashRetention
 23532  openTrashModal
 23538  loadTrashModal
 23567  _loadDashboardChangelog
 23587  _healthDuration
 23592  _healthRows
 23614  refreshDiagnosticHealth
 23635  copyDiagnosticHealth
 23653  cancelIntegrityCheck
 23659  cancelThumbQueue
 23671  clearDiagnosticConsole
 23677  exportDiagnosticLogs
 25635  _applyCostSpoolSelection
 25647  _applyCostPrinterSelection
 26540  _isHiddenPlatePath
 26544  projectFileThumb
 26555  window.openProjectFile3D
 26570  window.openProjectFileInSlicer
 26576  refreshProjectsViews
 26585  _pickerShowError
 26591  _pickerClearError
 26603  renderProjectsGrid
 26639  window.setProjectsFilter
 26646  loadProjects
 26666  renderProjectCard
 26700  window.openProjectFormModal
 26744  window.saveProjectForm
 26782  window.deleteProjectConfirm
 26796  window.openProjectDetailModal
 26820  _gcodeItemHtml
 26850  window.openProjectGcodeInSlicer
 26863  window.downloadProjectGcode
 26889  _projectGcodeSectionHtml
 26902  window.uploadProjectGcodes
 26923  window.openFileGcodesModal
 26945  _renderFileGcodes
 26963  window.uploadFileGcodes
 26984  window.deleteFileGcode
 26994  window.saveProjectGcodeNotes
 27002  window.deleteProjectGcode
 27011  refreshProjectDetail
 27065  _scheduleProjectDetailRefresh
 27094  window.updateProjectFileQty
 27114  window.setProjectFileNeeded
 27129  window.removeProjectFile
 27143  window.openProjectFilePicker
 27150  window.openAddToProjectModal
 27229  window.openProjectFormForFile
 27236  window.confirmAddFileToProjects
 27256  window.confirmAddFilesToProject
 27277  window.openSelectionProjectModal
 27310  window.selectionOpenNewProject
 27317  window.selectionOpenExistingProjectList
 27346  window.confirmSendSelectionToProjects
 27368  _detectMobileBrowserContext
 27383  _renderPwaBrowserHint
 27415  window.openRemoteQRModal
 27421  window.openApkQRModal
 27443  window.copyApkDownloadUrl
 27454  window.setQrFormat
 27466  _loadQrCode
 27499  window.toggleRemoteAccessEnabled
 27526  window.loadRemoteAccess
 27605  window.saveFixedRemoteAccess
 27637  window.disableFixedRemoteAccess
 27658  window.saveCustomRemoteAccess
 27691  window.disableCustomRemoteAccess
 27712  window.copyRemoteUrl
 27855  suggestBedSize
 27865  applyBedSizeSuggestion
 27892  _reportRoundRect
 27896  _reportFit
 27902  _reportLoadImage
 27910  _renderPrintReportCanvas
 28002  window.openPrintReport
 28062  _workshopStatusInfo
 28069  _workshopTileHtml
 28096  _workshopRefresh
 28118  _workshopTick
 28122  _workshopKeepAwake
 28125  window.openWorkshopMode
 28182  window.onPrinterMeterKindChange
 28195  _collectMeterConfig
 28208  _fillMeterFields
 28221  window.testPrinterMeter
 28252  _refreshMeters
 28269  _startMeterPolling
 28274  window.openEnergyModal
 28294  _renderEnergy
 28327  window.deleteEnergySession
 28336  _fmtBytes
 28337  window.openTimelapseModal
 28357  _renderTimelapseList
 28392  window.saveTimelapseInterval
 28400  window.deleteTimelapse
 28408  loadTimelapsesPage
 28437  window.openStatusLinksModal
 28506  _acctCollapsedState
 28507  _acctSaveCollapsed
 28508  _acctResetOpen
 28510  refreshAcctModelsNav
 28537  _acctDate
 28543  _acctCard
 28571  loadAcctModels
 28617  _acctDestPopup
 28694  _acctDownloadUrls
 28756  runAcctDiagnostic
 28780  loadPrintablesAccount
 28792  savePrintablesAccount
 28805  disconnectPrintables
 28815  exportSpoolTag
 28828  _ofdLoadStatus
 28852  _ofdSearch
 28878  _ofdAdd
 28893  _ofdRefresh
 28905  _ofdImportFile
 28920  _optPick
 28939  _optImport
 28954  _ofdTab
 28965  openFilamentCatalogModal
 29151  _fetchPrintedFiles
 29157  _printedBaseName
 29158  _printedBadges
 29165  _printedWhen
 29170  removePrintedFile
 29186  loadPrintedPage
 29193  renderPrintedPage
 29237  _loadDashboardPrinted
 29328  runMerge3mf
 29404  _refreshLicenseBadge
 29418  _initLicenseBadge
 29513  _getUsageProfile
 29514  applyUsageProfile
 29698  window.StellioServerSlice
 29844  window.StellioExt
 30196  _collapseAllSections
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

### `interface/suite.js` (41 fonctions de premier niveau)

```
     7  api
    17  table
    34  loadSrcs
    39  pagerHtml
    48  ensurePicker
    60  closePicker
    61  pickModel
   115  wire
   129  pct
   135  waitJob
   213  cloudView
   379  bigprintGroups
   418  refreshBigPrintNav
   556  openSkipped
   602  installFlow
   888  plateEditor
  1126  refreshSvgLibNav
  1135  svglFiltered
  1140  svglCard
  1150  svglPaint
  1160  svglOpenInPlugin
  1167  svglEditName
  1187  svglEditTags
  1343  serverEdition
  1345  build
  1348  addReset
  1363  show
  1378  onShow
  1387  onShowPlugins
  1396  open
  1413  pvTheme
  1418  pvPost
  1419  pvApi
  1441  pvOpenPlugin
  1478  busyRunning
  1508  openPluginView
  1524  paintPluginNav
  1530  refreshPluginNav
  1539  wirePluginNav
  1551  applyHostFeatures
  1577  registerTab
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
| `de.json` | 4344 |
| `en.json` | 4344 |
| `es.json` | 4344 |
| `fr.json` | 4344 |
| `it.json` | 4344 |
| `ja.json` | 4344 |
| `pt.json` | 4344 |
| `zh.json` | 4344 |

## 8. Autres dossiers

| Dossier | Contenu | Fichiers |
|---|---|---|
| `tests/` | tests Pytest (API, navigateur avec Playwright) et vérifications du relais en Node (`*.mjs`) | 147 |
| `tools/` | outils de maintenance (génération de cartes, signature de plugins, notes de version, démarrage à blanc) | 451 |
| `sdk/` | SDK Python et JavaScript de l'API publique | 15 |
| `browser-extension/` | extension « Envoyer vers Stellio » (Chrome, Edge, Firefox) | 9 |
| `relay/` | relais Cloudflare Worker des signalements (issues GitHub) et nettoyage des pièces jointes | 5 |
| `apk-src/` | application Android compagnon (Java) | 22 |
| `packaging/` | lanceur et fichiers de construction des installateurs | 3 |
| `docs/` | documentation (architecture, sécurité, API, plugins, confidentialité, traductions du README) | 265 |
| `.github/` | workflows de construction, de signature et de publication | 14 |

Tests : 136 fichiers `tests/test_*.py`. Instantané des routes : `docs/routes.json` (`python tests/route_contract.py --update` après un ajout de route).
