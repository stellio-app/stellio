# CODEMAP — Stellio v1.4.8

Carte de navigation du code, **générée** par `tools/gen_codemap.py` (numéros de ligne exacts pour cette version). Ne pas la modifier à la main : relancer le script. L'ancienne carte rédigée à la main (jusqu'à la 1.0.7, numéros de ligne périmés) est conservée dans `docs/CODEMAP-historique.md`.

## 1. Vue d'ensemble

| Élément | Fichier | Lignes |
|---|---|---|
| Serveur Flask (routes, base SQLite, services) | `main.py` | 31539 |
| Interface (une seule page) | `interface/index.html` | 6121 |
| Logique de l'interface | `interface/script.js` | 30486 |
| Styles | `interface/style.css` | 11619 |

- Version : `CURRENT_VERSION = "1.4.8"` (`main.py` l.2245).
- Pas de framework front : les pages sont des `<div class="page" id="page-*">` affichées/masquées, les fenêtres ont l'id `modal-*`.
- Toutes les chaînes de l'interface passent par l'i18n (`languages/*.json`, `data-i18n` / `I18N.t`).

## 2. `main.py` — routes

| Ligne | Méthodes | Chemin | Fonction |
|---|---|---|---|
| 6263 | POST | `/api/csp-report` | `api_csp_report` |
| 9747 | POST | `/api/files/analyze` | `api_analyze_file` |
| 9839 | GET | `/` | `index` |
| 9839 | GET | `/index.html` | `index` |
| 9844 | GET | `/script.js` | `ui_script` |
| 9849 | GET | `/paged.js` | `ui_paged_script` |
| 9854 | GET | `/v113.js` | `ui_v113_script` |
| 9860 | GET | `/planning.js` | `ui_planning_script` |
| 9867 | GET | `/suite.js` | `suite_js` |
| 9872 | GET | `/assistant.js` | `ui_assistant_script` |
| 9877 | GET | `/api_tokens.js` | `ui_api_tokens_script` |
| 9882 | GET | `/loginlog.js` | `ui_loginlog_script` |
| 9887 | GET | `/trace.js` | `ui_trace_script` |
| 9891 | GET | `/management.js` | `ui_management_script` |
| 9895 | GET | `/filament_tags.js` | `ui_filament_tags_script` |
| 9900 | GET | `/style.css` | `ui_style` |
| 9905 | GET | `/sw.js` | `ui_service_worker` |
| 9965 | GET | `/api/auth/first-launch` | `api_first_launch` |
| 10021 | POST | `/api/auth/register` | `api_register` |
| 10077 | POST | `/api/auth/login` | `api_login` |
| 10126 | POST | `/api/auth/logout` | `api_logout` |
| 10142 | GET | `/api/auth/me` | `api_me` |
| 10162 | POST | `/api/auth/first-login` | `api_first_login` |
| 10200 | GET | `/api/auth/accounts` | `api_accounts_list` |
| 10216 | POST | `/api/auth/accounts` | `api_accounts_create` |
| 10253 | GET | `/api/auth/guests` | `api_guests_list` |
| 10268 | POST | `/api/auth/guests` | `api_guests_create` |
| 10292 | PUT | `/api/auth/guests/<int:guest_id>` | `api_guests_update` |
| 10313 | DELETE | `/api/auth/guests/<int:guest_id>` | `api_guests_delete` |
| 10329 | GET | `/api/auth/security-question` | `api_get_security_question` |
| 10361 | POST | `/api/auth/recovery-code/regenerate` | `api_regenerate_recovery_code` |
| 10381 | POST | `/api/auth/reset-with-recovery` | `api_reset_with_recovery` |
| 10428 | GET | `/api/app-config` | `api_app_config` |
| 10438 | GET | `/api/sources` | `api_get_sources` |
| 10517 | GET | `/api/sources/status` | `api_sources_status` |
| 10571 | GET | `/api/sources/suggestions` | `api_source_suggestions` |
| 10623 | POST | `/api/sources` | `api_add_source` |
| 10667 | POST | `/api/sources/drop` | `api_add_sources_from_drop` |
| 10738 | POST | `/api/files/upload-drop` | `api_upload_dropped_files` |
| 10818 | PUT | `/api/sources/<int:source_id>` | `api_update_source` |
| 10871 | DELETE | `/api/sources/<int:source_id>` | `api_delete_source` |
| 10945 | GET | `/api/accounts` | `api_get_accounts` |
| 10963 | GET | `/api/accounts/<platform>` | `api_get_account` |
| 10986 | GET | `/api/accounts/<platform>/key` | `api_get_account_key` |
| 11010 | POST | `/api/accounts/thingiverse/validate` | `validate_thingiverse_account` |
| 11097 | POST | `/api/accounts` | `api_save_account` |
| 11275 | POST | `/api/accounts/nexprint/browser-login` | `api_nexprint_browser_login` |
| 11358 | GET | `/api/accounts/nexprint/browser-login/status` | `api_nexprint_browser_login_status` |
| 11530 | POST | `/api/accounts/<platform>/browser-login` | `api_platform_browser_login` |
| 11637 | GET | `/api/accounts/<platform>/browser-login/status` | `api_platform_browser_login_status` |
| 11646 | POST | `/api/accounts/printables` | `api_save_printables_account` |
| 11670 | DELETE | `/api/accounts/<platform>` | `api_delete_account` |
| 11744 | GET | `/api/file/mesh` | `api_file_mesh` |
| 11883 | GET | `/api/file/plate-count` | `api_file_plate_count` |
| 12120 | POST | `/api/files/split-plates` | `api_split_plates` |
| 12199 | GET | `/api/files/split-plates/<job_id>` | `api_split_plates_status` |
| 12210 | POST | `/api/files/split-plates/<job_id>/cancel` | `api_split_plates_cancel` |
| 12368 | POST | `/api/ui/activity` | `api_ui_activity` |
| 12377 | GET | `/api/thumb` | `api_get_thumb` |
| 12552 | GET | `/api/thumb/failures` | `api_thumb_failures` |
| 12564 | POST | `/api/thumb/check` | `api_check_thumb` |
| 12707 | GET | `/api/journal` | `api_journal_list` |
| 12737 | POST | `/api/journal/undo` | `api_journal_undo` |
| 12780 | POST | `/api/thumb/cancel` | `api_thumb_cancel` |
| 12806 | GET | `/api/thumb/progress` | `api_thumb_progress` |
| 12845 | POST | `/api/thumb/pause` | `api_thumb_pause` |
| 12856 | GET | `/api/thumb/summary` | `api_thumb_summary` |
| 12866 | POST | `/api/thumb/generate-now` | `api_generate_thumb_now` |
| 12905 | POST | `/api/thumb/regen-batch` | `api_regen_thumb_batch` |
| 12946 | POST | `/api/analysis/run` | `api_analysis_run` |
| 12954 | POST | `/api/files/analyze-now` | `api_analyze_now` |
| 12966 | GET | `/api/tags` | `api_get_tags` |
| 12978 | POST | `/api/tags` | `api_create_tag` |
| 13002 | PUT | `/api/tags/<int:tag_id>` | `api_update_tag` |
| 13027 | DELETE | `/api/tags/<int:tag_id>` | `api_delete_tag` |
| 13045 | POST | `/api/tags/restore` | `api_restore_tag` |
| 13070 | POST | `/api/files/tags` | `api_assign_tags` |
| 13098 | POST | `/api/files/tags/bulk-add` | `api_assign_tags_bulk_add` |
| 13853 | GET | `/api/files/print-columns` | `api_file_print_columns` |
| 13975 | GET | `/api/files/summary` | `api_files_summary` |
| 14004 | POST | `/api/files/lookup` | `api_files_lookup` |
| 14036 | GET | `/api/files` | `api_get_files` |
| 14240 | GET | `/api/files/changes` | `api_check_changes` |
| 14280 | POST | `/api/files/invalidate-cache` | `api_invalidate_cache_route` |
| 14286 | GET | `/api/scan/status` | `api_scan_status` |
| 14292 | GET | `/api/scan/delta` | `scan_delta` |
| 14314 | POST | `/api/files/share` | `api_create_share_link` |
| 14350 | GET | `/api/slicer-fetch/<token>/<path:fname>` | `slicer_fetch_file` |
| 14382 | GET | `/share/<token>` | `download_shared_file` |
| 14429 | GET | `/api/peer/handshake` | `api_peer_handshake` |
| 14439 | POST | `/api/peer/receive-file` | `api_peer_receive_file` |
| 14678 | POST | `/api/files/open-with` | `api_open_file_with` |
| 14717 | GET | `/api/files/exists` | `api_file_exists` |
| 14775 | POST | `/api/files/restore-batch` | `api_restore_trash_batch` |
| 14856 | POST | `/api/files/rename` | `api_rename_file` |
| 14925 | GET | `/api/files/duplicates` | `api_find_duplicates` |
| 15039 | GET | `/api/files/duplicates/similar` | `api_find_similar_duplicates` |
| 15136 | GET | `/api/stats` | `api_get_stats` |
| 15278 | GET | `/api/print-history` | `api_get_print_history` |
| 15383 | DELETE | `/api/print-history/<int:entry_id>` | `api_delete_print_history` |
| 15401 | DELETE | `/api/print-history/clear` | `api_clear_print_history` |
| 15441 | POST | `/api/print-history/manual` | `api_manual_print_history` |
| 15541 | GET | `/api/printed-files` | `api_printed_files` |
| 15565 | DELETE | `/api/print-history/by-file` | `api_print_history_delete_by_file` |
| 15630 | POST | `/api/print-history/sent` | `api_print_history_mark_sent` |
| 15659 | GET | `/api/print-history/by-file` | `api_print_history_by_file` |
| 15691 | POST | `/api/print-history/<int:entry_id>/rate` | `api_rate_print_history` |
| 15732 | POST | `/api/print-history/<int:entry_id>/cost` | `api_set_print_history_cost` |
| 15776 | GET | `/api/print-photos` | `api_get_print_photos` |
| 15806 | POST | `/api/print-photos` | `api_add_print_photo` |
| 15858 | GET | `/api/print-photos/<int:photo_id>/image` | `api_get_print_photo_image` |
| 15877 | PATCH | `/api/print-photos/<int:photo_id>` | `api_update_print_photo` |
| 15895 | DELETE | `/api/print-photos/<int:photo_id>` | `api_delete_print_photo` |
| 15916 | POST | `/api/browse-folder` | `api_browse_folder` |
| 15938 | POST | `/api/files/move` | `api_move_file` |
| 16032 | POST | `/api/files/decompress` | `api_decompress_archive` |
| 16097 | POST | `/api/archive/extract-entry` | `api_archive_extract_entry` |
| 16136 | POST | `/api/files/cleanup-archive` | `api_cleanup_archive` |
| 17132 | POST | `/api/slicer/pre-slice-estimate` | `api_request_slice_estimate` |
| 17177 | GET | `/api/slicer/pre-slice-estimate` | `api_get_slice_estimate` |
| 17576 | GET | `/api/slicer/process-profiles` | `api_slicer_process_profiles` |
| 17631 | POST | `/api/slicer/send` | `api_send_to_slicer` |
| 17859 | POST | `/api/slicer/send-batch` | `api_slicer_send_batch` |
| 17974 | POST | `/api/picker/folder` | `api_pick_folder` |
| 17994 | POST | `/api/picker/file` | `api_pick_file` |
| 18019 | POST | `/api/test-connection` | `api_test_connection` |
| 18117 | POST | `/api/download/create-folder` | `api_create_download_folder` |
| 18279 | GET | `/api/download/progress/<int:download_id>` | `api_download_progress` |
| 18294 | POST | `/api/download/cancel/<int:download_id>` | `api_download_cancel` |
| 18834 | POST | `/api/accounts/makerworld/login` | `makerworld_login_step1` |
| 18867 | POST | `/api/accounts/makerworld/verify` | `makerworld_login_step2` |
| 18896 | DELETE | `/api/accounts/makerworld/disconnect` | `makerworld_disconnect` |
| 19432 | POST | `/api/download/preview` | `api_download_preview` |
| 19477 | POST | `/api/download` | `api_download_file` |
| 20229 | GET | `/api/download-history` | `api_get_download_history` |
| 20248 | DELETE | `/api/download-history/clear` | `api_clear_download_history` |
| 20264 | GET | `/api/file/data` | `api_get_file_data` |
| 20320 | GET | `/api/model-notes` | `api_model_notes_get` |
| 20335 | PUT | `/api/model-notes` | `api_model_notes_put` |
| 20360 | GET | `/api/favorites` | `api_get_favorites` |
| 20380 | POST | `/api/favorites` | `api_toggle_favorite` |
| 20418 | GET | `/api/print-queue` | `api_get_print_queue` |
| 20436 | POST | `/api/print-queue` | `api_add_to_print_queue` |
| 20471 | DELETE | `/api/print-queue` | `api_remove_from_print_queue` |
| 20494 | POST | `/api/print-queue/reorder` | `api_reorder_print_queue` |
| 20518 | POST | `/api/presence/heartbeat` | `api_presence_heartbeat` |
| 20544 | GET | `/api/presence/active` | `api_presence_active` |
| 20572 | GET | `/api/notifications` | `api_get_notifications` |
| 20800 | POST | `/api/notifications` | `api_create_notification` |
| 20842 | POST | `/api/notifications/<int:notif_id>/read` | `api_mark_notification_read` |
| 20908 | GET | `/api/notifications/all` | `api_notifications_all` |
| 20941 | POST | `/api/notifications/clear-read` | `api_notifications_clear_read` |
| 20953 | POST | `/api/notifications/read-all` | `api_mark_all_notifications_read` |
| 20972 | DELETE | `/api/notifications/<int:notif_id>` | `api_delete_notification` |
| 21001 | GET | `/api/projects` | `api_get_projects` |
| 21043 | POST | `/api/projects` | `api_create_project` |
| 21076 | GET | `/api/projects/<int:project_id>` | `api_get_project` |
| 21122 | PUT | `/api/projects/<int:project_id>` | `api_update_project` |
| 21153 | DELETE | `/api/projects/<int:project_id>` | `api_delete_project` |
| 21189 | POST | `/api/projects/restore` | `api_restore_project` |
| 21222 | POST | `/api/projects/<int:project_id>/files` | `api_add_project_files` |
| 21256 | PUT | `/api/projects/<int:project_id>/files` | `api_update_project_file` |
| 21855 | GET | `/api/feedback/config` | `api_feedback_config` |
| 21866 | GET | `/api/system/modules` | `api_system_modules` |
| 22153 | GET | `/api/diagnostic/health` | `api_diagnostic_health` |
| 22176 | GET,PUT,DELETE | `/api/work/draft/<kind>` | `api_work_draft` |
| 22225 | GET | `/api/diagnostic/files` | `api_diagnostic_files` |
| 22251 | POST | `/api/diagnostic/files/repair` | `api_diagnostic_files_repair` |
| 22276 | GET | `/api/logs/export` | `api_export_logs` |
| 22288 | POST | `/api/logs/export-native` | `api_export_logs_native` |
| 22321 | GET | `/api/logs/tail` | `api_logs_tail` |
| 22361 | GET | `/api/debug/session` | `api_debug_session_status` |
| 22367 | POST | `/api/debug/enable` | `api_debug_session_enable` |
| 22380 | GET | `/api/settings` | `api_get_settings` |
| 22417 | POST | `/api/settings/undo` | `api_undo_settings` |
| 22431 | POST | `/api/settings` | `api_save_settings` |
| 22570 | GET | `/api/suggestions` | `api_get_suggestions` |
| 22631 | GET | `/api/onboarding/status` | `api_onboarding_status` |
| 22665 | POST | `/api/onboarding/dismiss` | `api_onboarding_dismiss` |
| 22678 | GET | `/api/changelog/latest` | `api_changelog_latest` |
| 22704 | GET | `/api/changelog/recent` | `api_changelog_recent` |
| 22725 | POST | `/api/changelog/seen` | `api_changelog_seen` |
| 23475 | GET | `/api/update/check` | `api_check_update` |
| 23499 | GET | `/api/update/version` | `api_get_version` |
| 23508 | POST | `/api/update/download` | `api_download_update` |
| 23536 | POST | `/api/update/install` | `api_install_update` |
| 23565 | GET | `/api/update/last-failure` | `api_update_last_failure` |
| 23574 | POST | `/api/update/last-failure/dismiss` | `api_update_last_failure_dismiss` |
| 23581 | GET | `/api/printers` | `api_get_printers` |
| 23621 | POST | `/api/printers` | `api_add_printer` |
| 23683 | GET | `/api/printers/discover` | `api_discover_printers` |
| 23746 | GET | `/api/printers/<int:pid>/job-thumb` | `api_printer_job_thumb` |
| 23774 | GET | `/api/printers/<int:pid>/status` | `api_printer_status` |
| 23829 | POST | `/api/printers/<int:pid>/upload` | `api_printer_upload` |
| 23860 | PUT | `/api/printers/<int:pid>/brand` | `api_printer_set_brand` |
| 23884 | PUT | `/api/printers/<int:pid>/power` | `api_printer_set_power` |
| 23913 | GET | `/api/printers/<int:pid>/camera/stream` | `api_printer_camera_stream` |
| 23958 | PUT | `/api/printers/<int:pid>` | `api_edit_printer` |
| 24045 | DELETE | `/api/printers/<int:pid>` | `api_delete_printer` |
| 24167 | POST | `/api/bambuddy/printers` | `api_bambuddy_printers` |
| 24200 | GET | `/api/printers/<int:pid>/camera/bambuddy` | `api_printer_camera_bambuddy` |
| 24603 | GET | `/api/printers/<int:pid>/camera` | `api_printer_camera` |
| 24671 | GET | `/api/printers/<int:pid>/maintenance` | `api_printer_maintenance_list` |
| 24728 | POST | `/api/printers/<int:pid>/maintenance` | `api_printer_maintenance_create` |
| 24767 | POST | `/api/printers/maintenance/<int:task_id>/reset` | `api_printer_maintenance_reset` |
| 24807 | PUT | `/api/printers/maintenance/<int:task_id>` | `api_printer_maintenance_update` |
| 24846 | DELETE | `/api/printers/maintenance/<int:task_id>` | `api_printer_maintenance_delete` |
| 24864 | POST | `/api/printers/<int:pid>/hours/add` | `api_printer_add_hours` |
| 24890 | GET | `/api/printers/maintenance/due` | `api_printer_maintenance_due` |
| 25087 | POST | `/api/app/quit` | `api_quit_app` |
| 25115 | POST | `/api/app/save-cache` | `api_save_cache` |
| 25351 | POST | `/api/sos-print/gcode/analyze` | `api_sos_print_gcode_analyze` |
| 25389 | POST | `/api/ollama/sos-print/questions` | `api_ollama_sos_print_questions` |
| 25505 | POST | `/api/ollama/sos-print/next-question` | `api_ollama_sos_print_next_question` |
| 25758 | POST | `/api/ollama/sos-print` | `api_ollama_sos_print` |
| 26025 | GET | `/api/sos-print/conversations` | `api_sos_print_conversations_list` |
| 26048 | GET | `/api/sos-print/conversations/<int:conv_id>` | `api_sos_print_conversation_get` |
| 26057 | DELETE | `/api/sos-print/conversations/<int:conv_id>` | `api_sos_print_conversation_delete` |
| 26085 | GET | `/api/sos-print/conversations/photo/<path:filename>` | `api_sos_print_conversation_photo` |
| 26107 | POST | `/api/sos-print/conversations/<int:conv_id>/photo` | `api_sos_print_conversation_add_photo` |
| 26132 | POST | `/api/sos-print/conversations/<int:conv_id>/resolve` | `api_sos_print_conversation_resolve` |
| 26164 | POST | `/api/sos-print/conversations/<int:conv_id>/reopen` | `api_sos_print_conversation_reopen` |
| 26174 | POST | `/api/ollama/semantic-search` | `api_ollama_semantic_search` |
| 26502 | POST | `/api/ollama/recommend-profile` | `api_ollama_recommend_profile` |
| 26753 | POST | `/api/nesting/arrange` | `api_nesting_arrange` |
| 26856 | POST | `/api/ollama/recommend-profile-batch` | `api_ollama_recommend_profile_batch` |
| 27031 | GET | `/api/ai/restock-check` | `api_ai_restock_check` |
| 27219 | GET | `/api/eco/estimate` | `api_eco_estimate` |
| 27385 | POST | `/api/accounts/tigertag/login` | `tigertag_password_login` |
| 27594 | POST | `/api/accounts/tigertag/auto-detect-studio` | `tigertag_auto_detect_studio` |
| 27676 | GET | `/api/filament/spools` | `api_filament_spools` |
| 27810 | GET | `/api/links` | `api_links` |
| 27953 | GET | `/api/filament/buy-links` | `api_filament_buy_links` |
| 28091 | GET | `/api/reports/monthly` | `api_report_monthly` |
| 28110 | GET | `/api/reports/period` | `api_report_period` |
| 28218 | POST | `/api/reports/export` | `api_report_export` |
| 28231 | POST | `/api/reports/export-native` | `api_report_export_native` |
| 28265 | GET | `/api/filament/spool-report` | `api_spool_report` |
| 28585 | POST | `/api/model-updates/check` | `api_model_updates_check` |
| 28599 | GET | `/api/model-updates` | `api_model_updates_list` |
| 28626 | POST | `/api/model-updates/<int:item_id>/dismiss` | `api_model_updates_dismiss` |
| 29252 | GET | `/api/filament/shop-availability` | `api_filament_shop_availability` |
| 29266 | GET | `/api/filament/low-stock` | `api_filament_low_stock` |
| 29430 | GET | `/api/filament/restock` | `api_filament_restock` |
| 29499 | POST | `/api/filament/restock/flag` | `api_filament_restock_flag` |
| 29526 | POST | `/api/filament/restock/snooze` | `api_filament_restock_snooze` |
| 29625 | POST | `/api/files/pre-print-check` | `api_pre_print_check` |
| 29718 | GET | `/api/filament/compatibility` | `api_filament_compatibility` |
| 29800 | GET | `/api/filament/printable-files` | `api_filament_printable_files` |
| 29850 | GET | `/api/filament/printable-now` | `api_filament_printable_now` |
| 29923 | GET | `/api/filament/tigertag` | `api_list_tigertag_spools` |
| 30130 | POST | `/api/filament/manual/import/preview` | `api_manual_spools_import_preview` |
| 30152 | POST | `/api/filament/manual/import` | `api_manual_spools_import` |
| 30269 | GET | `/api/slicers/installed` | `api_slicers_installed` |
| 30283 | GET | `/api/slicers/discover` | `api_slicers_discover` |
| 30317 | POST | `/api/slicers/discover/decline` | `api_slicers_discover_decline` |
| 30325 | GET | `/manifest.json` | `pwa_manifest` |
| 30360 | GET | `/api/network-info` | `api_network_info` |
| 30371 | GET | `/api/ping` | `api_ping` |
| 30594 | GET | `/api/qrcode` | `api_qrcode` |
| 30664 | GET | `/api/remote-access` | `api_remote_access` |
| 30674 | POST | `/api/remote-access/toggle` | `api_remote_access_toggle` |
| 30732 | POST | `/api/remote-access/custom` | `api_remote_access_custom` |
| 30754 | POST | `/api/remote-access/disable-custom` | `api_remote_access_disable_custom` |
| 30771 | POST | `/api/remote-access/configure` | `api_remote_access_configure` |
| 30799 | POST | `/api/remote-access/disable-fixed` | `api_remote_access_disable_fixed` |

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
   967  class _LazyImport
  1061  def _user_is_active
  1073  def _queue_thumb_task
  1089  def _release_thumb_inflight
  1094  def _is_ignored_recently
  1103  def _load_repair_ignored
  1112  def _save_repair_ignored
  1121  def mark_repair_attempted
  1130  def _release_persistent_renderer
  1140  def _effective_cpu_count
  1166  def _smb_host_of
  1175  def _smb_register_for_path
  1200  def _smb_register_all_sources
  1213  def _smb_host_is_paused
  1217  def _smb_host_mark_down
  1230  def _machine_is_modest
  1241  def _rss_cap_bytes
  1251  def _process_rss
  1262  def _trim_memory
  1286  def _trim_memory_if_needed
  1295  def _low_memory
  1321  def _thumb_resources_line
  1338  def _machine_saturated
  1346  def _thumb_floor_workers
  1350  def _thumb_allowed_workers
  1395  def _thumb_session_note_start
  1408  def _thumb_session_note_result
  1416  def _thumb_session_maybe_finish
  1432  def get_thumb_timeout
  1445  def _wv_dialog
  1451  def _wv_save_dialog
  1468  def _webview2_runtime_version
  1539  def _find_chromium_app_browser
  1554  def _open_app_window_fallback
  1575  def _tell_window_fallback
  1598  def _start_tray_icon
  1748  def _lower_thread_priority
  1770  def _prevent_system_sleep
  1810  def _lan_access_enabled
  1826  def _server_bind_host
  1835  def get_base_path
  1838  def get_data_path
  1853  def _detect_server_edition
  1870  def _port_is_free
  1882  def _port_held_by_stellio
  1892  def _resolve_server_port
  1917  def _local_port
  1973  def _trash_retention_seconds
  1982  def _trash_save_manifest
  1995  def _trash_load_registry
  2013  def _purge_expired_trash
  2035  def journal_log
  2058  def _journal_convert_results
  2065  def _move_file_to_trash
  2109  class _SafeConsoleHandler
  2127  def setup_logging
  2229  def _update_guard_restart
  2255  def _install_sync_fetch_zip
  2271  def _install_sync_repair_async
  2320  def _check_required_modules
  2386  def _modules_report_get
  2396  def _modules_report_background
  2411  def formatSize
  2422  def _setup_rar_tool
  2452  def _setup_ffmpeg_tool
  2501  def load_settings
  2511  def save_settings
  2522  def _get_startup_launch_command
  2533  def _get_startup_launch_args
  2544  def _macos_launch_agent_path
  2547  def _linux_autostart_desktop_path
  2550  def _read_startup_registry_command
  2564  def is_startup_enabled
  2572  def is_startup_minimized
  2586  def set_startup_enabled
  2670  def save_cache_on_exit
  2702  def _cleanup_expired_shares
  2714  def _cleanup_slicer_fetch_links
  2721  def _smb_kwargs_for_path
  2745  def encrypt_password
  2756  def _decrypt_v2
  2764  def decrypt_password
  2812  def _is_encrypted_format
  2815  def _is_legacy_encrypted
  2818  def decrypt_account_secret
  2826  def _safe_int
  2834  def migrate_account_passwords_to_random_iv
  2875  def upgrade_legacy_secrets_to_gcm
  2919  def migrate_printer_api_keys
  2941  def get_db
  2950  def _tags_for_paths
  2966  def init_db
  3355  def migrate_print_history
  3399  def migrate_printer_maintenance
  3432  def migrate_stellio_extras
  3549  def migrate_print_photos
  3563  def migrate_manual_filament_spools
  3595  def migrate_users_recovery_code
  3620  def stamp_schema_version
  3686  def _build_bambu_result_from_state
  3754  class BambuPersistentConnection
  3842  def _ensure_bambu_connection
  3862  def _stop_bambu_connection
  3869  def _generate_bambu_mjpeg_stream
  3934  def _generate_bambu_auto_stream
  3945  def _generate_bambu_rtsp_mjpeg_stream
  3999  def _elegoo_sdcp_discover
  4020  def _elegoo_cc2_serial_from_http
  4035  def _elegoo_cc2_deep_merge
  4043  def _elegoo_cc2_register_ok
  4050  def _elegoo_cc2_discover
  4069  def _hosted
  4079  def _safe_quote_pdf_filename
  4088  def _ensure_quote_columns
  4095  def _migrate_legacy_quote_logo
  4101  def _discover_usb_if_loaded
  4106  def _discover_bambu_ssdp
  4153  def _sdcp_is_resin
  4163  def _discover_photon
  4206  def _discover_elegoo_broadcast
  4279  def _discover_flashforge
  4318  def _get_all_lan_prefixes
  4337  def _scan_lan_for_printers
  4424  def _build_elegoo_sdcp_result
  4448  class ElegooSDCPConnection
  4585  def _ensure_elegoo_sdcp_connection
  4605  def _stop_elegoo_sdcp_connection
  4612  def _build_creality_result
  4647  class CrealityConnection
  4732  def _ensure_creality_connection
  4747  def _stop_creality_connection
  4754  def _build_flashforge_result
  4777  class FlashForgePersistentConnection
  4852  def _ensure_flashforge_connection
  4872  def _stop_flashforge_connection
  4889  def _klipper_gcode_meta
  4915  def _klipper_gcode_bounds
  4922  def _build_elegoo_cc2_result
  4950  class ElegooCC2Connection
  5093  def _ensure_elegoo_cc2_connection
  5118  def _fetch_klipper_spoolman_active_spool
  5154  def _stop_elegoo_cc2_connection
  5168  def _clean_external_url
  5184  def _printers_ext_reload
  5211  def _local_printer_reachable
  5226  def _pbase
  5237  def _pbase_is_external
  5241  def _extra_printer_port
  5249  class PrinterManager
  5735  def parse_printer_config
  5754  def is_first_launch
  5762  def hash_pw
  5767  def _scrypt_hex
  5770  def hash_pw_strong
  5774  def verify_pw_strong
  5795  def _is_legacy_hash
  5804  def generate_recovery_code
  5811  def normalize_answer
  5814  def hash_answer
  5817  def verify_answer
  5820  def login_required
  5838  def _block_source_files
  5862  def _request_is_https
  5872  class _AutoSecureSessionInterface
  5885  def _desktop_url
  5892  def _own_ip_addresses
  5917  def _browser_blocked_response
  5936  def _is_extension_origin
  5941  def _extension_cors_preflight
  5954  def _extension_cors_headers
  5968  def _json_field_type_error
  5984  def _reject_invalid_json_body
  6007  def _desktop_only_guard
  6031  def _desktop_only_cookie
  6038  def _csrf_protect
  6083  def _is_viewer
  6086  def _viewer_sanitize
  6095  def _viewer_guard
  6135  def _gzip_big_json
  6163  def _gzip_static_files
  6202  def _csp_strict
  6207  def _set_security_headers
  6263  def api_csp_report
  6276  def _handle_payload_too_large
  6280  def _handle_internal_error
  6290  def _step_to_trimesh
  6319  def _amf_to_trimesh
  6394  def _stl_huge_limit
  6409  class ModelTooLargeError
  6413  def _stl_is_huge
  6423  def _stl_binary_count
  6440  def _stl_looks_ascii
  6445  def _stl_is_ascii
  6458  def _stl_ascii_chunks
  6502  def _stl_iter_chunks
  6521  def stl_stream_stats
  6542  def stl_cluster_decimate
  6580  def _check_mesh_fits_in_memory
  6595  def load_model_mesh
  6634  class UnsafeArchiveError
  6637  def _assert_safe_member_path
  6654  def _assert_archive_limits
  6660  def _assert_member_sizes
  6667  def safe_extract_zip
  6675  def safe_extract_tar
  6693  def safe_extract_rar
  6703  def safe_extract_7z
  6717  def is_virtual_archive_path
  6720  def split_virtual_archive_path
  6724  def read_archive_entry_bytes
  6745  def get_cache_key
  6749  def load_file_cache
  6776  def _read_cache_json_safe
  6797  def _atomic_replace
  6815  def save_file_cache
  6843  def note_deleted_paths
  6855  def drop_recently_deleted
  6875  def invalidate_cache
  6883  def _migrate_file_cache_schema
  6955  def _backfill_multiplate_tags
  7017  def _norm_source_path
  7021  def _cache_add_downloaded_file
  7085  def _invalidate_cache_after_download
  7097  def mark_download_complete_and_refresh_thumbnail
  7115  def process_generation_queue
  7320  def _get_transformed_scene_geometries
  7340  def _concatenate_filtering_outliers
  7378  def _parse_3mf_plate_object_ids
  7410  def get_3mf_plate_count
  7419  def _plate_count_memoized
  7432  def _hex_to_rgb
  7443  def _decode_paint_state
  7477  def _read_3mf_color_context
  7524  def _read_3mf_material_groups
  7542  def _export_colored_stl
  7566  def _fast_parse_mesh_block
  7629  def _resolve_3mf_plate_mesh
  7966  def load_3mf_mesh
  8108  def _build_multiplate_overview_mesh
  8173  def create_fallback_thumbnail
  8211  def _draw_fallback_cube
  8226  def _thumb_base_rgb
  8237  def _clean_preview_background
  8271  def _prusa_mono_filament_rgb
  8291  def _extract_3mf_embedded_preview
  8341  def _extract_3mf_plate_montage
  8408  def _consume_thumb_timeout
  8417  def _live_thumb_ghosts
  8424  def _render_cancelled
  8429  def _wait_for_thumb_ghosts
  8453  def _thumb_sig
  8461  def _thumb_json_load
  8470  def _thumb_json_save
  8480  def _thumb_crash_init
  8500  def _thumb_crashed_before
  8509  def _thumb_inflight_mark
  8524  def _thumb_isolate_all_default
  8539  def _thumb_ui_gate_open
  8543  def _thumb_ui_gate_open_later
  8555  def _thumb_ui_gate_wait
  8560  def _thumb_worker_cmd
  8566  def _thumb_crash_record
  8574  def _render_thumb_isolated
  8623  def generate_thumbnail_pyrender
  8703  def _thumb_tmp_path
  8713  def _thumb_tmp_dir
  8724  def _sweep_thumb_tmp
  8747  def _thumb_tmp_space_ok
  8756  def _generate_thumbnail_pyrender_impl
  9041  def _raster_zbuffer
  9112  def _generate_thumbnail_raster
  9219  def _mesh_open_edge_count
  9246  def mesh_really_needs_repair
  9265  def _analysis_hash
  9269  def _analysis_stat
  9277  def analysis_db_get
  9298  def analysis_db_put
  9318  def analyze_3d_file_stored
  9333  def analysis_background_worker
  9396  def thumb_render_migration_worker
  9507  def _record_integrity_hint
  9523  def _take_integrity_hint
  9532  def _analyze_huge_stl
  9553  def _unc_host_unavailable
  9567  def _smb_kwargs_for_any_path
  9585  def analyze_3d_file
  9654  def _flush_analysis_pending
  9678  def _queue_analysis_for_cache
  9699  def get_cached_3d_analysis
  9747  def api_analyze_file
  9831  def _ui_file
  9839  def index
  9844  def ui_script
  9849  def ui_paged_script
  9854  def ui_v113_script
  9860  def ui_planning_script
  9867  def suite_js
  9872  def ui_assistant_script
  9877  def ui_api_tokens_script
  9882  def ui_loginlog_script
  9887  def ui_trace_script
  9891  def ui_management_script
  9895  def ui_filament_tags_script
  9900  def ui_style
  9905  def ui_service_worker
  9916  def _macos_ui_lang
  9928  def _system_ui_lang
  9965  def api_first_launch
  9976  def _check_rate_limit
  9990  def _record_failed_attempt
  9995  def _client_ip
  9998  def _check_ip_rate_limit
 10011  def _record_ip_failure
 10015  def _clear_attempts
 10021  def api_register
 10077  def api_login
 10126  def api_logout
 10132  def _accounts_count
 10142  def api_me
 10152  def _first_login_guard
 10162  def api_first_login
 10186  def _first_account_id
 10191  def _is_account_owner
 10200  def api_accounts_list
 10216  def api_accounts_create
 10253  def api_guests_list
 10268  def api_guests_create
 10292  def api_guests_update
 10313  def api_guests_delete
 10329  def api_get_security_question
 10352  def _decoy_security_question_key
 10361  def api_regenerate_recovery_code
 10381  def api_reset_with_recovery
 10428  def api_app_config
 10438  def api_get_sources
 10454  def _network_up
 10478  def _smb_host_reachable
 10490  def _check_one_source_available
 10517  def api_sources_status
 10552  def _count_3d_files
 10571  def api_source_suggestions
 10623  def api_add_source
 10667  def api_add_sources_from_drop
 10738  def api_upload_dropped_files
 10818  def api_update_source
 10871  def api_delete_source
 10945  def api_get_accounts
 10963  def api_get_account
 10986  def api_get_account_key
 11010  def validate_thingiverse_account
 11097  def api_save_account
 11168  def _nexprint_save_token
 11183  def _nexprint_save_credentials
 11199  def _nexprint_load_credentials
 11217  def _nexprint_autofill_js
 11257  def _nexprint_cookie_from_window
 11275  def api_nexprint_browser_login
 11358  def api_nexprint_browser_login_status
 11386  def _host_matches
 11391  def _clean_cookie_header
 11398  def _bl_save_token
 11413  def _bl_save_credentials
 11428  def _bl_load_credentials
 11445  def _bl_autofill_js
 11498  def _bl_scan_jwt
 11508  def _bl_cookies_from_window
 11530  def api_platform_browser_login
 11637  def api_platform_browser_login_status
 11646  def api_save_printables_account
 11670  def api_delete_account
 11685  def _viewer_cache_file
 11698  def _viewer_cache_store
 11730  def _viewer_build_3mf
 11744  def api_file_mesh
 11883  def api_file_plate_count
 11918  def _unique_file_path
 11928  def _rewrite_3mf_model_settings
 11969  def _rewrite_3mf_build_items
 11989  def _rewrite_3mf_xml_parts
 12016  def _split_3mf_plate_to_3mf
 12057  def _split_3mf_plate_to_stl
 12069  class _JobCancelled
 12076  def _purge_split_jobs
 12084  def _run_split_plates
 12120  def api_split_plates
 12199  def api_split_plates_status
 12210  def api_split_plates_cancel
 12224  def _is_hidden_plate_path
 12228  def _thumb_base_path
 12233  def _has_thumb_on_disk
 12238  def _write_thumb_from_3mf_preview
 12258  def _hide_dir_on_windows
 12267  def _rescan_sources_in_background
 12288  def _expand_multiplate_3mf_for_project
 12347  def _expand_project_file_items
 12368  def api_ui_activity
 12377  def api_get_thumb
 12406  def update_cache_thumb_status
 12426  def _schedule_trailing_thumb_flush
 12438  def _run_trailing_thumb_flush
 12448  def flush_pending_thumb_updates
 12485  def pregenerate_thumbnails_on_startup
 12552  def api_thumb_failures
 12564  def api_check_thumb
 12607  def reconcile_thumbnails_with_disk
 12692  def _journal_entry_can_undo
 12707  def api_journal_list
 12737  def api_journal_undo
 12780  def api_thumb_cancel
 12806  def api_thumb_progress
 12845  def api_thumb_pause
 12856  def api_thumb_summary
 12866  def api_generate_thumb_now
 12905  def api_regen_thumb_batch
 12946  def api_analysis_run
 12954  def api_analyze_now
 12966  def api_get_tags
 12978  def api_create_tag
 13002  def api_update_tag
 13027  def api_delete_tag
 13045  def api_restore_tag
 13070  def api_assign_tags
 13098  def api_assign_tags_bulk_add
 13128  def extract_archive_to_disk
 13200  def scan_local_folder
 13263  def scan_smb_folder_recursive
 13351  def _get_or_create_tag
 13365  def _auto_tag_new_files
 13417  def _source_allowed_exts
 13434  def _filter_files_for_source
 13441  def _drop_disabled_type_files
 13463  def _do_background_scan
 13688  def _auto_scan_scheduler
 13722  def _md5_path
 13732  def _cache_listing_shared
 13758  def _read_cache_for_listing
 13772  def _fold
 13777  def _dir_of
 13789  def _listing_sort_spec
 13795  def _listing_sorted
 13809  def _file_print_columns
 13853  def api_file_print_columns
 13867  def _enrich_listing_page
 13916  def _listing_visible
 13921  def _is_bigprint_entry
 13928  def _listing_bp_paths
 13939  def _files_page_fast
 13975  def api_files_summary
 14004  def api_files_lookup
 14036  def api_get_files
 14240  def api_check_changes
 14280  def api_invalidate_cache_route
 14286  def api_scan_status
 14292  def scan_delta
 14314  def api_create_share_link
 14350  def slicer_fetch_file
 14382  def download_shared_file
 14399  def _get_or_create_local_peer_key
 14406  def _get_primary_user_id
 14414  def require_peer_key
 14429  def api_peer_handshake
 14439  def api_peer_receive_file
 14514  class _bulk_source_scope
 14527  def _get_all_source_paths
 14548  def _is_path_within_sources
 14604  def _get_source_root_paths
 14617  def _cleanup_empty_parent_dirs
 14639  def _show_open_with_dialog_windows
 14678  def api_open_file_with
 14717  def api_file_exists
 14775  def api_restore_trash_batch
 14783  def api_restore_trash_batch_core
 14856  def api_rename_file
 14925  def api_find_duplicates
 14972  def _analysis_db_get_many
 14997  def _similar_signature
 15001  def _group_similar
 15020  def _geometric_signatures_match
 15039  def api_find_similar_duplicates
 15136  def api_get_stats
 15278  def api_get_print_history
 15383  def api_delete_print_history
 15401  def api_clear_print_history
 15416  def _sync_print_success_links
 15441  def api_manual_print_history
 15541  def api_printed_files
 15565  def api_print_history_delete_by_file
 15607  def _multiplate_sent_from_parts
 15630  def api_print_history_mark_sent
 15659  def api_print_history_by_file
 15691  def api_rate_print_history
 15732  def api_set_print_history_cost
 15776  def api_get_print_photos
 15806  def api_add_print_photo
 15858  def api_get_print_photo_image
 15877  def api_update_print_photo
 15895  def api_delete_print_photo
 15916  def api_browse_folder
 15938  def api_move_file
 16032  def api_decompress_archive
 16097  def api_archive_extract_entry
 16136  def api_cleanup_archive
 16151  def get_slice_temp_dir
 16165  def _export_reoriented_mesh
 16197  def _slicer_reads_cad_natively
 16205  def _prepare_model_for_slicer
 16237  def _popen_kwargs_silent
 16243  def _slicer_search_roots
 16256  def _find_exe_by_glob
 16267  def _find_exe_in_registry
 16286  def _locate_slicer
 16292  def _macos_search_roots
 16297  def _macos_bundle_executable
 16326  def _find_app_bundle
 16339  def _locate_slicer_macos
 16534  def locate_slicer_by_id
 16560  def _detect_cura
 16598  def detect_installed_slicers
 16634  def get_cached_installed_slicers
 16641  def _parse_duration_to_seconds
 16656  def _seconds_to_result
 16673  def _extract_gcode_from_gcode3mf
 16703  def _filament_length_m_to_weight_g
 16708  def _extract_weight_time_from_gcode_text
 16745  def parse_bambu_orca_gcode3mf
 16752  def parse_slic3r_derived_gcode
 16768  def parse_cura_gcode
 16779  def parse_generic_output
 16789  def _json_profile_type
 16797  def run_silent_slice
 16929  def _slice_cache_set
 16935  def process_slice_estimate_queue
 17040  def detect_platform_from_path
 17052  def _cura_launch_path
 17086  def find_slicer_by_name
 17097  def _clean_scale_pct
 17105  def _slice_estimate_key
 17113  def _attached_gcode_estimate
 17132  def api_request_slice_estimate
 17168  def _get_cached_slice_estimate_seconds
 17177  def api_get_slice_estimate
 17221  def _resolve_slicer_family
 17241  def _profile_fits_family
 17250  def _normalize_hex_colour
 17257  def _assigned_spool_for_files
 17274  def _filament_profiles_with_colour
 17322  def _load_template_3mf_cfg
 17341  def _embed_profiles_for_slicer
 17388  def _build_3mf_with_settings
 17462  def _resolve_slicer_profile_paths
 17531  def _is_resin_printer_row
 17536  def _installed_resin_slicer_value
 17549  def _slicer_for_printer
 17576  def api_slicer_process_profiles
 17607  def _launch_slicer
 17631  def api_send_to_slicer
 17859  def api_slicer_send_batch
 17974  def api_pick_folder
 17994  def api_pick_file
 18019  def api_test_connection
 18086  def _find_covering_source
 18117  def api_create_download_folder
 18279  def api_download_progress
 18294  def api_download_cancel
 18312  def printables_get_model_files
 18350  def printables_get_download_link
 18400  class NexprintError
 18406  def _nexprint_clean_token
 18416  def _nexprint_json
 18440  def _nexprint_auth_strategies
 18450  def nexprint_get_model_files
 18604  def makerworld_get_model_files
 18815  def _makerworld_save_token
 18834  def makerworld_login_step1
 18867  def makerworld_login_step2
 18896  def makerworld_disconnect
 18914  class ModelPageError
 18920  def _is_public_http_url
 18938  def model_page_get_files
 19001  def _cookie_header_to_dict
 19010  def crealitycloud_get_model_files
 19082  def snapmaker_get_model_files
 19153  def _download_model_page_platform
 19259  def _makerworld_token_for_user
 19271  def _makerworld_url_parts
 19286  def _dl_tag
 19294  def _dl_select
 19299  def _dl_target_dir
 19321  def _dl_existing_names
 19329  def _dl_file_name
 19333  def _dl_choices
 19357  def _thingiverse_list_files
 19377  def _dl_account_secret
 19389  def _dl_listing
 19422  def _normalize_download_url
 19432  def api_download_preview
 19477  def api_download_file
 20178  def _ensure_download_folder_registered
 20213  def save_download_history
 20229  def api_get_download_history
 20248  def api_clear_download_history
 20264  def api_get_file_data
 20297  def _follow_model_notes
 20320  def api_model_notes_get
 20335  def api_model_notes_put
 20360  def api_get_favorites
 20380  def api_toggle_favorite
 20418  def api_get_print_queue
 20436  def api_add_to_print_queue
 20471  def api_remove_from_print_queue
 20494  def api_reorder_print_queue
 20518  def api_presence_heartbeat
 20544  def api_presence_active
 20564  def _notif_kind
 20572  def api_get_notifications
 20600  def _register_toast_identity
 20618  def _send_windows_toast
 20643  def _toast_worker
 20653  def _send_native_notification
 20669  def _send_native_notification_now
 20698  def _server_t
 20713  def _webhook_emit
 20734  def _webhook_active
 20745  def _push_notify_async
 20752  def _push_wanted
 20766  def _normalize_dedup_key
 20771  def _dedupe_notifications_once
 20800  def api_create_notification
 20842  def api_mark_notification_read
 20862  def _notif_category
 20884  def _notif_source
 20908  def api_notifications_all
 20941  def api_notifications_clear_read
 20953  def api_mark_all_notifications_read
 20972  def api_delete_notification
 20989  def _project_effective_status
 21001  def api_get_projects
 21043  def api_create_project
 21076  def api_get_project
 21122  def api_update_project
 21153  def api_delete_project
 21189  def api_restore_project
 21222  def api_add_project_files
 21256  def api_update_project_file
 21329  def _acct_redact
 21338  def _acct_log
 21344  def _acct_json_shape
 21352  def _is_latin1
 21360  def _acct_probe
 21397  def _acct_extract_list
 21415  def _acct_deep_items
 21437  def _acct_ts
 21442  def _acct_first
 21450  def _acct_norm_thingiverse
 21468  def _acct_norm_makerworld
 21495  def _acct_norm_generic
 21546  def _acct_token_for
 21567  def _acct_run_candidates
 21605  def _acct_cands
 21653  def _load_mesh_for_conversion
 21751  def _feedback_repo
 21755  def _feedback_relay
 21761  def _feedback_load
 21773  def _feedback_save
 21780  def _feedback_status
 21793  def _feedback_public
 21807  def _gh_headers
 21815  def _feedback_refresh
 21849  def _feedback_find
 21855  def api_feedback_config
 21866  def api_system_modules
 21895  def _redact_secrets
 21909  def _get_ram_info
 21935  def _printers_tech_summary
 21958  def _collect_diagnostic_info
 22042  def build_diagnostic_zip_bytes
 22058  def _log_tail_counts
 22081  def _collect_health_info
 22153  def api_diagnostic_health
 22167  def _work_draft_path
 22176  def api_work_draft
 22218  def _files_manifest
 22225  def api_diagnostic_files
 22251  def api_diagnostic_files_repair
 22276  def api_export_logs
 22288  def api_export_logs_native
 22321  def api_logs_tail
 22361  def api_debug_session_status
 22367  def api_debug_session_enable
 22380  def api_get_settings
 22417  def api_undo_settings
 22431  def api_save_settings
 22550  def load_changelog
 22570  def api_get_suggestions
 22631  def api_onboarding_status
 22665  def api_onboarding_dismiss
 22678  def api_changelog_latest
 22704  def api_changelog_recent
 22725  def api_changelog_seen
 22739  def _fetch_expected_sha256
 22770  def _extract_release_notes_for_lang
 22790  def get_current_app_language
 22798  def get_current_version
 22804  def _release_age_minutes
 22813  def check_for_updates
 22904  def _find_real_content_dir
 22916  def _ps_quote
 22920  def _build_windows_relay_batch
 22982  def _unix_guard_prepare
 22994  def _sh_quote
 22998  def _unix_guard_check_block
 23028  def _version_from_name
 23033  def install_update
 23338  def _update_private_dir
 23348  def _update_url_allowed
 23356  def _update_forbidden
 23370  def _update_file_sha256
 23378  def download_update
 23437  def _check_for_updates_cached
 23450  def _repair_smb_sources
 23466  def _prewarm_update_check
 23475  def api_check_update
 23499  def api_get_version
 23508  def api_download_update
 23536  def api_install_update
 23565  def api_update_last_failure
 23574  def api_update_last_failure_dismiss
 23581  def api_get_printers
 23602  def _extract_bed_config
 23621  def api_add_printer
 23683  def api_discover_printers
 23726  def _klipper_fetch_job_thumbnail
 23746  def api_printer_job_thumb
 23774  def api_printer_status
 23829  def api_printer_upload
 23860  def api_printer_set_brand
 23884  def api_printer_set_power
 23913  def api_printer_camera_stream
 23958  def api_edit_printer
 24045  def api_delete_printer
 24068  def _bambuddy_base
 24082  def _bambuddy_get
 24089  def _bambuddy_clean_config
 24106  def _bambuddy_printer_id
 24113  def _bambuddy_status
 24167  def api_bambuddy_printers
 24200  def api_printer_camera_bambuddy
 24232  def _resolve_printer_camera
 24386  def _ensure_v086_tables
 24429  def _printer_status_cached
 24447  def _extract_jpeg
 24456  def _grab_mjpeg_frame
 24479  def _timelapse_grab_frame
 24549  def _compute_quality_drift
 24603  def api_printer_camera
 24620  def _fetch_moonraker_total_print_hours
 24634  def _serialize_maintenance_task
 24671  def api_printer_maintenance_list
 24728  def api_printer_maintenance_create
 24767  def api_printer_maintenance_reset
 24807  def api_printer_maintenance_update
 24846  def api_printer_maintenance_delete
 24864  def api_printer_add_hours
 24890  def api_printer_maintenance_due
 24939  def _ensure_workshop_tables
 24982  def _least_loaded_printer
 24996  def _num
 25021  def _cleanup_before_exit
 25049  def _desktop_relaunch_command
 25066  def _spawn_delayed_relaunch
 25087  def api_quit_app
 25115  def api_save_cache
 25161  def _visual_ollama_opts
 25166  def _visual_local_check
 25171  def _material_ref_block
 25176  def _autofill_actual_print_time
 25214  def _sosprint_status_with_timeout
 25228  def _sosprint_printer_env_block
 25351  def api_sos_print_gcode_analyze
 25389  def api_ollama_sos_print_questions
 25505  def api_ollama_sos_print_next_question
 25728  def _prepare_sosprint_photo_b64
 25740  def _save_sosprint_conversation_photo
 25758  def api_ollama_sos_print
 25986  def _sosprint_serialize_conversation
 26025  def api_sos_print_conversations_list
 26048  def api_sos_print_conversation_get
 26057  def api_sos_print_conversation_delete
 26085  def api_sos_print_conversation_photo
 26107  def api_sos_print_conversation_add_photo
 26132  def api_sos_print_conversation_resolve
 26164  def api_sos_print_conversation_reopen
 26174  def api_ollama_semantic_search
 26294  def _analyze_mesh_for_recommendation
 26328  def _get_profile_success_stats
 26370  def _build_slim_profiles_with_history
 26382  def _resolve_recommended_profile_id
 26392  def _profile_matches_printer
 26398  def _filter_profiles_by_selection
 26410  def _find_selected_filament_profile
 26421  def _build_filament_context_note
 26439  def _format_duration_fr
 26445  def _estimate_print_seconds
 26483  def _build_process_filament_note
 26502  def api_ollama_recommend_profile
 26623  def _pack_footprints_shelf
 26658  def _pack_footprints
 26686  def _get_polygon_footprint
 26695  def _pack_polygons
 26753  def api_nesting_arrange
 26856  def api_ollama_recommend_profile_batch
 26946  def _get_spoolman_slots
 26951  def _slot_usable_g
 26960  def _slot_needs_spool_change
 26966  def _get_spool_remaining_g
 26990  def _check_restock_for_files
 27031  def api_ai_restock_check
 27043  def _get_required_weight_for_file
 27079  def _compute_estimated_cost
 27156  def _get_material_for_file
 27177  def _compute_eco_estimate
 27219  def api_eco_estimate
 27230  def _get_bambu_ams_slots
 27269  def _get_manual_filament_slots
 27329  def _tigertag_lookup_email
 27371  def _tigertag_login_throttled
 27385  def tigertag_password_login
 27451  def _tigertag_server_extra_roots
 27475  def _tigertag_studio_platform_bases
 27485  def _tigertag_studio_candidate_roots
 27513  def _tigertag_studio_scan_tokens
 27594  def tigertag_auto_detect_studio
 27676  def api_filament_spools
 27735  def _shop_site_key
 27747  def _load_ofd_shops
 27761  def _merge_ofd_shops
 27785  def load_useful_links
 27789  def _load_useful_links_base
 27810  def api_links
 27829  def _low_stock_thresholds
 27843  def _is_low_stock
 27852  def _spool_search_query
 27863  def _brand_key
 27868  def _shop_brand_aliases
 27885  def _shop_matches_brand
 27903  def _brand_shop_query
 27918  def _spool_buy_info
 27953  def api_filament_buy_links
 27994  def _prev_month
 28002  def _report_period_bounds
 28020  def _monthly_report_data
 28028  def _report_data_range
 28091  def api_report_monthly
 28110  def api_report_period
 28136  def build_report_pdf_bytes
 28218  def api_report_export
 28231  def api_report_export_native
 28265  def api_spool_report
 28322  def _model_ref_from_url
 28337  def _parse_remote_dt
 28354  def _fingerprint
 28359  def _printables_fetch_state
 28393  def _makerworld_fetch_state
 28418  def _thingiverse_fetch_state
 28438  def _insert_notification_once
 28454  def _model_updates_collect
 28474  def _thingiverse_token_for
 28488  def _check_one_model_update
 28554  def _model_updates_run
 28585  def api_model_updates_check
 28599  def api_model_updates_list
 28626  def api_model_updates_dismiss
 28647  def _append_stock_aware_warnings
 28728  def _filament_info_for_file
 28793  def _shop_norm
 28798  def _shop_tokens
 28802  def _hex_to_color_group
 28834  def _build_spool_spec
 28863  def _eval_product
 28884  def _shop_http_get
 28895  def _shop_platform
 28909  def _shop_origin
 28915  def _shop_base
 28925  def _price_str
 28933  def _shop_search_shopify
 28966  def _html_text
 28971  def _prestashop_parse_html
 28993  def _page_availability
 29005  def _shop_search_prestashop
 29053  def _shop_search_woocommerce
 29078  def _check_shop
 29110  def load_filament_shops
 29123  def _search_spool_in_shops
 29252  def api_filament_shop_availability
 29266  def api_filament_low_stock
 29326  def _restock_threshold_g
 29334  def _restock_key
 29338  def _restock_collect_spools
 29383  def _restock_forecast_days
 29391  def _forecast_daily_use
 29430  def api_filament_restock
 29499  def api_filament_restock_flag
 29526  def api_filament_restock_snooze
 29553  def _bed_fit
 29571  def _append_bed_fit_warnings
 29625  def api_pre_print_check
 29718  def api_filament_compatibility
 29788  def _slot_matches_material
 29800  def api_filament_printable_files
 29850  def api_filament_printable_now
 29923  def api_list_tigertag_spools
 29971  def _spool_import_norm
 29977  def _spool_import_color_hex
 30002  def _spool_import_read_table
 30040  def _spool_import_to_float
 30053  def _spool_import_cell_text
 30063  def _spool_import_parse
 30130  def api_manual_spools_import_preview
 30152  def api_manual_spools_import
 30195  def _consume_filament_slot
 30218  def get_local_ip
 30269  def api_slicers_installed
 30283  def api_slicers_discover
 30317  def api_slicers_discover_decline
 30325  def pwa_manifest
 30360  def api_network_info
 30371  def api_ping
 30399  def get_remote_state
 30404  def _set_remote_state
 30409  def _get_cloudflared_path
 30442  def start_remote_access
 30545  def restart_remote_access
 30551  def _kill_orphan_cloudflared
 30574  def stop_remote_access
 30594  def api_qrcode
 30664  def api_remote_access
 30674  def api_remote_access_toggle
 30696  def _remote_start_kwargs
 30704  def _normalize_custom_remote_url
 30732  def api_remote_access_custom
 30754  def api_remote_access_disable_custom
 30771  def api_remote_access_configure
 30799  def api_remote_access_disable_fixed
```

## 4. `modules/` — modules Python séparés de `main.py`

Chaque module expose `init(globals())`, appelé par `main.py` une fois ses services définis (voir `modules/__init__.py`).

| Module | Lignes | Rôle | Routes déclarées |
|---|---|---|---|
| `modules/_gcode_diag.py` | 559 | Stellio — analyse d'un fichier G-code pour le diagnostic S.O.S Print. | — |
| `modules/_goo.py` | 288 | Lecture des fichiers .goo (imprimantes résine Elegoo / Anycubic Photon Mono, format « GOO » v3). | — |
| `modules/_hashing.py` | 22 | Empreintes non cryptographiques (clés de cache, identifiants de fichiers). | — |
| `modules/_smb_paths.py` | 61 | Nettoyage des chemins de partages réseau (SMB) : séparateurs en double saisis dans l'hôte ou le partage, et réparation des sources déjà enregistrées ainsi. | — |
| `modules/access_control.py` | 461 | Stellio — équipes, rôles et permissions (1.1.7). | `/api/team`, `/api/team/me`, `/api/team/members/<int:guest_id>/role`, `/api/team/permissions` … (+7) |
| `modules/account_platforms.py` | 740 | Stellio — Plateformes de comptes (Thingiverse, MakerWorld, Creality Cloud, Printables, Nexprint, Snapmaker) : likes et créations | `/api/account-models/overview`, `/api/account-models/<kind>`, `/api/account-models/sync`, `/api/account-models/debug` |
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
| `modules/plugin_security.py` | 495 | Stellio — durcissement des plugins externes (1.1.8) : signature, audit automatique, restrictions. | `/api/plugins/security` |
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
| `interface/index.html` | 6121 |
| `interface/loginlog.js` | 38 |
| `interface/management.js` | 371 |
| `interface/paged.js` | 217 |
| `interface/planning.js` | 248 |
| `interface/script.js` | 30486 |
| `interface/style.css` | 11619 |
| `interface/suite.js` | 1730 |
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
  2985  page-repair
  3051  page-trace
  3060  page-plugin-view
  3064  page-plugins
  3071  page-suite
  3078  page-planning
  3113  modal-planning-settings
  3120  page-bigprint
  3243  page-converter
  3335  page-sosprint
  3611  page-acct-likes
  3621  page-acct-creations
  3631  page-printers
  3646  page-resin
  3649  page-spoolman
  3849  modal-select-type
  3871  modal-backup-options
  3922  modal-local-manual
  3948  modal-smb
  3993  modal-nfs
  4030  modal-slicer-import-assign
  4049  modal-slicer
  4110  modal-merge3mf
  4148  modal-nesting
  4207  modal-confirm
  4225  modal-3d-viewer
  4288  modal-partners
  4300  modal-feedback-code
  4332  modal-feedback-code-view
  4349  modal-feedback
  4427  modal-about
  4495  modal-trash
  4519  modal-journal
  4544  modal-shortcuts
  4584  modal-source-types
  4613  modal-rename-source
  4637  modal-filters
  4831  modal-tag-manager
  4881  modal-bulk-tag
  4911  modal-download
  5122  modal-add-remote-instance
  5157  modal-add-printer
  5434  modal-already-printed
  5467  modal-file-actions
  5589  modal-file-metadata
  5599  modal-print-photos
  5631  modal-photo-source
  5654  modal-share-file
  5691  modal-move-file
  5720  modal-delete-file
  5738  modal-rename-file
  5760  modal-split-plates
  5798  modal-duplicates
  5833  modal-qrcode-remote
  5886  modal-qrcode-apk
  5932  modal-whats-new
  5963  modal-bulk-rename
  6034  modal-repair-diff
  6099  modal-bp-picker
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
  3158  setupSwitchUser
  3183  showApp
  3262  checkWhatsNew
  3278  dismissWhatsNew
  3292  _syncAppHeight
  3307  loadDashboard
  3345  _loadOnboardingChecklist
  3376  window._runOnboardingAction
  3380  window.dismissOnboardingChecklist
  3389  _getStoredDashboardConfig
  3400  _normalizeDashboardConfig
  3406  _paintDashboardConfig
  3425  applyDashboardConfig
  3463  _getCurrentDashboardOrder
  3467  _getCurrentDashboardHidden
  3473  _saveDashboardConfig
  3492  _widgetLabel
  3497  _renderHiddenWidgetsPanel
  3516  window.hideDashboardWidget
  3521  window.showDashboardWidget
  3526  window.toggleDashboardEditMode
  3548  _setupDashboardDragAndDrop
  3588  _loadDashboardSos
  3621  _loadDashboardFavorites
  3654  _loadDashboardGcodes
  3684  window.openGcodeDetails
  3744  _loadDashboardProjects
  3771  _isProjectDone
  3775  _loadDashboardDoneProjects
  3811  _dashGalleryStop
  3815  _dashGalleryStart
  3827  _dashGalleryGo
  3838  window.dashboardGalleryStep
  3844  window.dashboardGalleryOpen
  3849  _loadDashboardGallery
  3892  _quoteDateLabel
  3898  _loadDashboardQuotes
  3945  _quoteLabels
  3973  _quoteDiscountCalc
  3981  _quoteApplyTotals
  4004  _quoteParseMoney
  4009  _quoteLongDate
  4013  _quoteFormOverlay
  4035  _quoteFetchPayload
  4041  _quoteBaseValues
  4054  window.openQuoteEditModal
  4123  window.openQuoteInvoiceModal
  4201  _quoteStatusLabel
  4202  _quoteTypeLabel
  4203  _isoOffset
  4207  _isoToLong
  4208  _isoToShort
  4211  _quoteClientsLoad
  4224  _quoteClientDetails
  4231  _quoteClientInfo
  4238  _quotePost
  4244  _quoteRefreshViews
  4248  window.setQuoteStatus
  4256  window.openQuoteRowMenu
  4284  window.openQuoteDepositModal
  4355  window.openQuoteCreditModal
  4407  window.openQuoteEmailModal
  4480  window.openClientsModal
  4496  _clientsRenderList
  4519  window._clientsImport
  4525  window._clientsRenderForm
  4581  window.openAccountingExportModal
  4612  _collectSmtpSettings
  4619  loadSmtpSettings
  4632  window.saveSmtpSettings
  4636  window.testSmtp
  4645  _ordersApi
  4651  _orderStatusLabel
  4654  window.openOrdersModal
  4669  _ordersRender
  4717  _orderMarginHtml
  4729  window._orderAdd
  4740  window._orderSet
  4745  window._orderTrack
  4817  window._orderDelete
  4824  loadWorkshopSettings
  4833  window.saveWorkshopSettings
  4843  _renderQuoteHistory
  4887  window.openQuoteHistoryModal
  4912  window.openQuotePdf
  4937  window.downloadStoredQuote
  4962  window.deleteStoredQuote
  4980  _loadDashboardTimelapses
  5019  _loadDashboardMqtt
  5058  window.openMqttEntitiesModal
  5114  _loadDashboardStats
  5139  _loadDashboardMaintenance
  5175  _loadDashboardQueue
  5203  _loadDashboardDownloads
  5236  _loadDashboardInstances
  5268  _loadDashboardAccounts
  5320  _loadDashboardUpdate
  5339  _filamentSwatchStyle
  5349  _renderDashboardUpdate
  5365  _loadDashboardSuggestions
  5421  goToFileInLibrary
  5436  loadNotifications
  5455  _updateNotifBadge
  5462  _notifText
  5478  _renderNotifList
  5509  _formatRelativeTime
  5517  window.toggleNotificationPanel
  5541  window.handleNotificationClick
  5554  window.openAllNotifications
  5560  window.markAllNotificationsRead
  5570  window.deleteNotificationItem
  5580  createNotification
  5595  startNotificationPolling
  5602  _getPresenceClientId
  5615  _currentPageName
  5619  _sendPresenceHeartbeat
  5640  _renderPresenceIndicator
  5656  startPresence
  5663  isFileViewedByOther
  5670  updateBrowserNotifStatus
  5688  window.requestBrowserNotifPermission
  5696  maybeFireBrowserNotifications
  5715  getTourSteps
  5792  window.startTour
  5800  _tourDemoThumb
  5805  _tourDemoData
  5821  _tourAddDemoCard
  5840  _tourRemoveDemo
  5847  _tourOpenDemoModal
  5867  _showTourStepAt
  5900  _isTourTargetVisible
  5906  _positionTourStep
  5948  window.nextTourStep
  5952  window.prevTourStep
  5956  window.skipTour
  5960  endTour
  5971  _markWhatsNewSeen
  5980  maybePromptAddSource
  6007  window.closeAddSourcePrompt
  6008  window.confirmAddSourcePrompt
  6013  maybeAutoStartTour
  6022  _staticCommands
  6036  _navCommands
  6052  _fileCommands
  6067  _tagCommands
  6088  _filamentCommands
  6102  _slicerProfileCommands
  6116  _loadCommandPaletteCaches
  6131  _filterAndScore
  6139  _rebuildCommandResults
  6186  _highlightSelectedCommand
  6193  _executeCommand
  6200  window.openCommandPalette
  6210  window.closeCommandPalette
  6233  _loadDashboardPrinters
  6281  _stopDashboardCameras
  6290  _renderDashboardCameras
  6338  _ensureModal
  6352  _closeCameraPopup
  6358  openCameraPopup
  6393  openCameraPicker
  6429  _loadDashboardHistory
  6458  _ensureLowStockThresholds
  6475  _isLowStockUI
  6482  loadLowStockSettings
  6495  window.saveLowStockSettings
  6524  _loadDashboardStock
  6574  _restockKeyOf
  6578  window.toggleRestockFlag
  6595  _loadDashboardRestock
  6647  _restockLabel
  6652  window.restockOrder
  6659  window.restockSnooze
  6679  _recentAdded
  6680  _recentRank
  6681  _recentFilesTop
  6682  _recentSignature
  6683  _recentTrackNewFiles
  6700  _loadDashboardRecentFiles
  6733  _ensureBigPrint
  6755  showToast
  6772  showProgressToast
  6800  postFormWithProgress
  6822  showUndoToast
  6868  showGenericUndoToast
  6964  checkSpoolmanAutoDiscovery
  6996  checkSlicerDefaultDiscovery
  7006  showSlicerDefaultPopup
  7082  checkAccountsStatusOnStartup
  7117  startAutoFileMonitor
  7156  escapeHtml
  7162  escapeJs
  7172  formatSize
  7178  openLinksModal
  7215  openModal
  7221  loadSourceSuggestions
  7268  closeModal
  7276  pickPhoto
  7313  loadFileMetadata
  7324  addSource
  7343  loadRemoteInstances
  7360  discoverRemoteInstances
  7392  addDiscoveredRemoteInstance
  7400  _renderRemoteInstances
  7424  copyLocalPeerKey
  7433  openAddRemoteInstanceModal
  7478  pingRemoteInstance
  7495  deleteRemoteInstance
  7507  sendFileToRemoteInstance
  7525  _openSendToInstancePicker
  7557  _doSendToRemoteInstance
  7561  _sendToRemoteInstanceNow
  7577  _openRemoteFolderPicker
  7667  loadSources
  7679  renderSources
  7690  window.openSourceTypes
  7704  window.toggleAllSourceTypes
  7709  window.saveSourceTypes
  7734  window.editSourceName
  7745  showConfirmModal
  7758  deleteSource
  7789  _kickFileAnalysis
  7800  loadFiles
  7876  warnUnavailableSources
  7883  pollScanProgress
  7957  updateScanBadge
  7975  showScanBadge
  7995  hideScanBadge
  8007  updateFooterCounts
  8032  _detailSortFn
  8052  _folderFilesSort
  8057  _headerSortValue
  8061  refreshFilePrintColumns
  8084  _detailDate
  8089  _detailDuration
  8106  buildDetailsHeader
  8135  applySorting
  8171  _applyThumbPausedUI
  8185  toggleThumbPause
  8196  startThumbProgressMonitor
  8268  _applySourceMap
  8278  _markNetworkSourcesDown
  8284  loadSourceStatus
  8306  _sourceStateHtml
  8310  _refreshSourceBadges
  8320  _loadDashboardSources
  8328  _renderDashboardSources
  8374  _fileInfoFetchMeta
  8394  _fileInfoLoadCostSettings
  8415  window.openFileInfoModal
  8722  renderFileCard
  8815  window.toggleSelectionMode
  8830  window.toggleFileSelection
  8852  window.selectAllFiles
  8858  updateSelectionCount
  8864  _stockConfirmMessage
  8868  _batchSpoolStep
  8938  _slicerBatchPost
  8952  window.sendSelectedToSlicer
  8979  window.deleteSelectedFiles
  9022  _pollRegeneratedThumbs
  9066  window.regenSelectedThumbnails
  9099  buildLibraryEmptyStateHTML
  9129  _libFolderCollapsed
  9130  _libFolderSave
  9150  renderFiles
  9210  buildFolderBlock
  9234  armMoreSentinel
  9261  renderChunk
  9301  window._libRenderEnsure
  9317  startPendingThumbPolling
  9363  startThumbnailGeneration
  9369  processBatch
  9410  updateFileThumbnail
  9434  startThumbAutoRefresh
  9470  startThumbFailureMonitor
  9491  showThumbSummaryModal
  9544  loadTags
  9555  renderTagFilters
  9566  updateSidebarCounts
  9580  openTagModal
  9583  openTagManagerModal
  9642  createGlobalTag
  9673  applyTagsToFile
  9702  openBulkTagModal
  9719  openBulkRenameModal
  9738  _toggleBulkRenameFields
  9744  _computeBulkRenameName
  9772  window.updateBulkRenamePreview
  9794  window.applyBulkRename
  9840  applyTagsToSelection
  9870  window.deleteTag
  9898  window.editTag
  9923  updateThingiverseFooterStatus
  9930  _fillDownloadSources
  9946  loadDownloadSources
  9969  openDownloadModal
  9982  chooseDownloadFiles
 10024  handleDownload
 10052  startDownload
 10103  createDownloadToast
 10116  updateDownloadToast
 10133  removeDownloadToast
 10143  reorganizeDownloadToasts
 10154  cancelDownload
 10167  window.openCreateFolderModal
 10308  window.browseDownloadLocation
 10323  _factsFilterFromDom
 10330  _factsFilterToDom
 10338  _filterByFacts
 10358  refreshFactsStatus
 10366  runFactsIndex
 10389  _filterByAdvancedFilters
 10408  applyFilters
 10428  toggleAstuceSubmenu
 10441  openFiltersModal
 10463  applyFiltersFromModal
 10502  resetFilters
 10546  renderSmartCollections
 10562  window.toggleSmartCollection
 10569  _loadSavedFilters
 10577  _persistSavedFilters
 10581  renderSavedFiltersList
 10598  window.saveCurrentFilterSet
 10621  window.applySavedFilterSet
 10645  window.deleteSavedFilterSet
 10651  renderFilterTagsModal
 10672  openFileWith
 10698  _fillPrinterSlicerSelect
 10711  _slicerLabelFor
 10716  _refreshSlicerPrinterHint
 10738  sendToSlicer
 10757  _loadSlicerQuickEstimate
 10798  _runPrePrintCheck
 10822  _loadProcessProfileSelect
 10860  _spoolDotHex
 10864  _spoolDotGradient
 10871  _spoolDotStyle
 10878  _slicerSpoolRefresh
 10904  _slicerSpoolRenderOptions
 10913  window.filterSlicerSpools
 10916  _loadSlicerSpoolBox
 10949  window.onSlicerSpoolChange
 10976  recenterViewerCamera
 10985  disposeViewer3D
 11045  _sourceUnavailableReason
 11063  showSourceUnavailablePopup
 11086  open3DViewer
 11111  sendViewerFileToSlicer
 11119  updatePlateNavUI
 11136  goToPlate
 11144  close3DViewer
 11169  makeAxisLabelSprite
 11191  buildAxisGizmo
 11215  _getViewerOrientationMatrix
 11227  setViewerOrientation
 11257  computeOverhangVertexColors
 11300  _scoreMeshOrientation
 11350  computeOrientationSuggestions
 11382  suggestBestOrientation
 11419  _explainOrientationSuggestion
 11445  _applySuggestedOrientation
 11456  toggleOverhangView
 11468  _viewerLiftRGB
 11475  _viewerLiftColorArray
 11486  _syncViewerColorAttr
 11494  _createViewerRenderer
 11514  load3DModel
 11691  loadSlicerSettings
 11732  _profileTypeMeta
 11740  loadSlicerProfiles
 11755  showSlicerAutoImportPopup
 11801  filterSlicerProfiles
 11806  filterSlicerProfilesByType
 11811  _populatePrinterSelects
 11837  _populateMaterialSelects
 11872  renderSlicerProfiles
 11945  reassignSlicerProfilePrinter
 11959  confirmSlicerProfileMatch
 11963  reassignSlicerProfileType
 11978  importSlicerProfiles
 12003  _confirmSlicerImportWithoutPrinters
 12016  window.openSlicerProfileFilePicker
 12024  window.openSlicerImportAssignModal
 12048  confirmSlicerImportAssign
 12098  autoDetectSlicerProfiles
 12127  importSlicerProfileJson
 12155  saveSlicerProfilesWatchDir
 12189  refreshSlicerProfiles
 12213  deleteSlicerProfile
 12232  _t3
 12240  requestProfileRecommendation
 12278  _fmtDurationSec
 12286  renderProfileSuggestions
 12325  _useSuggestedProfile
 12344  _refineSuggestionTime
 12379  renderProfileRecommendation
 12409  openNestingModal
 12422  runNesting
 12455  renderNestingPreview
 12491  requestBatchProfileRecommendation
 12530  sendNestedPlateToSlicer
 12537  _hexToRgb
 12541  _shadeColor
 12548  applyCustomAccent
 12555  clearCustomAccent
 12561  _getPaletteId
 12566  _getCustomColors
 12574  _saveCustomColors
 12580  applyCustomColors
 12585  _syncThemeColorMeta
 12591  applyPalette
 12598  _rgb2hsl
 12609  _hsl2hex
 12615  _paletteFromPixels
 12640  _buildPalette
 12658  _getMatchedPalette
 12665  _isMatchedActive
 12670  _applyMatchedPalette
 12677  _syncMatchedCard
 12688  _matchColorsToBackground
 12711  _cssColorToHex
 12721  _currentBgUrl
 12727  _getBgOpts
 12735  _bgFocusX
 12745  applyBackgroundImage
 12768  _downscaleImageToDataUrl
 12784  setBackgroundImageFromFile
 12798  resetBackgroundImage
 12802  removeBackgroundImage
 12807  refreshBackgroundControls
 12819  _wireBackgroundControls
 12844  buildThemeEditor
 12968  refreshThemeEditor
 12986  applyTheme
 12996  applyFabricant
 12999  initSettings
 13083  _accordIsPopup
 13086  _accordPopupKey
 13087  _accordClosePopup
 13097  _accordOpenPopup
 13110  toggleAccord
 13137  normalizeSpoolmanUrl
 13152  saveSpoolmanUrl
 13178  loadSpoolmanSettings
 13202  deleteSpoolmanUrl
 13226  loadOllamaSettings
 13254  applyAiEnabledUI
 13284  applyOrientationSuggestAiState
 13293  applyProfileRecommendAiState
 13305  applySosprintAiState
 13318  toggleAiEnabled
 13337  applyAutoScanUI
 13345  toggleAutoScanEnabled
 13364  saveAutoScanInterval
 13387  loadAutoScanSettings
 13401  loadThumbColorSetting
 13412  loadThumbPerfSetting
 13422  window.applyThumbPerf
 13435  _syncSplashTheme
 13453  _thumbIsManual
 13454  _syncThumbColorControls
 13462  window.setThumbManual
 13474  _followThumbColor
 13486  resetThumbColor
 13493  applyThumbColor
 13526  loadManualInventorySettings
 13538  toggleManualInventoryEnabled
 13564  applyLaunchAtStartupUI
 13573  toggleLaunchAtStartup
 13599  toggleLanAccess
 13620  toggleLaunchMinimized
 13642  loadStartupSettings
 13674  formatCost
 13680  applyCurrencySymbols
 13686  _sourceLabelFor
 13693  renderSpoolsList
 13724  loadCostSpoolsFromInventory
 13758  updateSpoolPrice
 13765  setDefaultSpool
 13772  applyCommercialFlag
 13785  window.onCommercialToggle
 13795  onSettingsPrinterPowerSelectChange
 13805  loadPrintCostSettings
 13841  savePrintCostSettings
 13907  _renderQuoteLogoPreview
 13930  _fillQuoteSettingsForm
 13946  onQuoteLogoSelected
 13975  removeQuoteLogo
 13981  window.fillQuoteTermsDefault
 13983  saveQuoteSettings
 14024  toggleOllamaGuide
 14031  copyOllamaCmd
 14042  copyOllamaGuideCmd
 14048  ollamaErrorMessage
 14062  _aiProviderInfo
 14066  loadAiProviderSettings
 14077  refreshAiProviderUI
 14109  onAiProviderChange
 14139  saveAiProviderKey
 14160  deleteAiProviderKey
 14174  saveAiProviderModel
 14187  _aiCloudStatus
 14197  listAiProviderModels
 14217  testAiProvider
 14241  testOllamaConnection
 14291  recommendOllamaModel
 14357  saveOllamaSettings
 14373  ollamaAutoTag
 14434  ollamaAddSuggestedTag
 14479  mergeSosprintHypotheses
 14489  getSosprintFormValues
 14500  _sosprintSettingsMode
 14505  _sosprintProfileState
 14509  updateSosprintSettingsVisibility
 14523  getSosprintPrintSettings
 14548  renderSosprintGcode
 14571  clearSosprintGcode
 14578  setSosprintGcode
 14583  analyzeSosprintGcode
 14623  loadSosprintProfiles
 14647  onSosprintProfileChange
 14663  onSosprintProfileStateChange
 14667  setSosprintPrintSettings
 14699  setSosprintPhoto
 14725  clearSosprintPhoto
 14797  runSosprintDiagnosis
 14942  renderSosprintSuspects
 14971  renderSosprintQuestionStep
 14999  resetSosprintInvestigation
 15009  resetSosprintResolveBox
 15135  loadSosprintHistory
 15184  resumeSosprintConversation
 15249  deleteSosprintConversation
 15453  getSpoolmanUrl
 15464  loadSpoolmanPage
 15532  loadSpoolmanServer
 15568  loadManualSpoolInventory
 15602  _manualSpoolFilterValue
 15610  _manualSpoolFilterState
 15619  _populateManualSpoolFilterOptions
 15639  _applyManualSpoolFiltersAndSort
 15663  _bindManualSpoolFilterListeners
 15689  renderManualSpoolGrid
 15697  _renderManualSpoolCards
 15791  openSpoolInventoryModal
 15874  saveSpoolInventoryEntry
 15909  openSpoolImportModal
 15942  previewSpoolImport
 15978  confirmSpoolImport
 16000  toggleArchiveManualSpool
 16013  deleteManualSpoolFromInventory
 16030  _tf
 16036  applyRoleUI
 16056  _extrasGetPrinters
 16065  _extrasPrinterOptions
 16070  _extrasNumInput
 16074  _initSpoolDetailExtras
 16090  _extrasFmtDate
 16094  _loadSpoolDrying
 16105  _dryPost
 16119  _renderSpoolDrying
 16192  _calibSummary
 16204  _loadSpoolCalib
 16217  _renderSpoolCalib
 16277  _loadSlicerCalibBox
 16306  _partCatLabel
 16311  openPartsModal
 16341  loadParts
 16389  _partsShowForm
 16424  _maintenancePartOptions
 16433  _maintenancePartOptionsHtml
 16439  _refreshMaintenancePartSelect
 16445  _handleMaintenanceResetPart
 16455  checkPartsLowAlerts
 16469  checkDryingDueAlerts
 16484  checkStellioExtrasAlerts
 16491  loadGuests
 16529  loadAccounts
 16545  createAccount
 16570  createGuest
 16588  _prePrintWarningHtml
 16613  _pushShowProviderFields
 16618  loadPushSettings
 16633  _collectPushSettings
 16643  savePushSettings
 16651  testPush
 16661  _collectMqttSettings
 16677  loadMqttSettings
 16697  refreshMqttStatus
 16709  saveMqttSettings
 16717  testMqtt
 16735  _reportFmtGrams
 16736  _reportFmtHours
 16737  _reportDelta
 16749  _reportTitle
 16753  _reportLoadFreq
 16756  _reportSaveFreq
 16758  _reportIso
 16759  _reportParseIso
 16761  _reportModel
 16787  _reportPeriodLabel
 16803  openMonthlyReport
 16853  _reportShift
 16865  loadReport
 16902  exportReportCsv
 16915  exportReport
 16953  _loadSpoolReport
 16989  loadModelUpdates
 17009  _renderModelUpdates
 17061  autoCheckModelUpdates
 17077  _detailFromSpoolman
 17102  _detailFromManual
 17121  _detailFromTigerTag
 17143  _typicalTempsFor
 17148  showSpoolDetailPopup
 17258  renderSpoolmanGrid
 17311  updateAccountBadge
 17327  showAccountKeyConfigured
 17333  showAccountKeyInput
 17354  saveAccountKey
 17379  nexprintBrowserLogin
 17425  platformBrowserLogin
 17475  makerWorldStep1
 17505  makerWorldStep2
 17527  makerWorldReset
 17537  makerWorldShowLogin
 17545  makerWorldOnConnected
 17562  makerWorldDisconnect
 17578  tigerTagAutoDetectStudio
 17604  tigerTagPasswordLogin
 17633  loadTigerTagStudioDir
 17642  saveTigerTagStudioDir
 17673  tigerTagOnConnected
 17685  tigerTagShowLogin
 17693  tigerTagDisconnect
 17710  loadTigerTagSpools
 17729  startTigerTagAutoRefresh
 17744  _materialRank
 17759  _materialSections
 17781  _observeMaterialGrid
 17792  _fitMaterialBodies
 17826  _spoolGroupKey
 17830  _spoolGroupBadge
 17838  _openSpoolGroupPopup
 17864  _deleteSpoolFromGroup
 17880  renderTigerTagGrid
 17931  loadAccountBadges
 17978  setupNavDragAndDrop
 18015  getNavOrderFromList
 18018  applyNavOrderToSidebar
 18026  applyNavOrderToList
 18034  onNavOrderChanged
 18048  loadNavOrder
 18071  setupEventListeners
 18132  loadSecurityQuestionFor
 18213  showRecoveryCodeModal
 18273  updateHeaderVisibilityForPage
 18310  resetGlobalSearch
 18375  openMobileSidebar
 18380  closeMobileSidebar
 18385  toggleMobileSidebar
 18415  setPluginUpdatesBadge
 18429  refreshPluginUpdatesBadge
 18446  _pluginsSeenGet
 18449  setPluginNewBadge
 18457  _pluginsCheckNew
 18463  markPluginsSeen
 18479  applyLibraryView
 18539  _uploadDroppedFiles
 18576  window.__stellioHandleDroppedPaths
 18730  handleFilePicker
 18765  rebuildFilteredFiles
 18796  _photoErr
 18807  _photoResize
 18815  _photoRefreshIndex
 18837  window._photoIndexCtl
 18842  window.openPhotoSearch
 18903  cancelSemanticSearch
 18925  isSemanticQuery
 18933  setSearchMode
 18958  runSemanticSearch
 19035  handleSearchInput
 19084  clearSearchInput
 19096  getRecentSearches
 19104  saveRecentSearch
 19113  removeRecentSearch
 19118  clearRecentSearches
 19122  renderRecentSearchesDropdown
 19160  setupRecentSearches
 19189  openMobileSearch
 19194  closeMobileSearch
 19202  toggleNavItem
 19293  _openInPcSlicer
 19316  _slicerLabel
 19318  _confirmSendToSlicer
 19489  window.selectFolderFiles
 19506  updateFolderSelectionBar
 19527  window.sendFolderSelectionToSlicer
 19537  window.clearFolderSelection
 19548  window.testFolderFiles
 19549  window.testBatchSend
 19550  window.testBatchPreview
 19568  loadRepairFiles
 19589  _repairCountLabel
 19593  updateRepairHero
 19610  renderRepairFiles
 19628  scanUnanalyzedFiles
 19678  updateRepairBadge
 19686  showRepairDiff
 19731  window.repairFile
 19776  window.repairAndRegenThumb
 19825  loadConverterFiles
 19840  getConverterFilteredList
 19855  renderConverterFiles
 19887  window.toggleConverterFileSelection
 19895  updateConverterActionState
 19912  _converterFillTemplates
 19928  _converterEmbedInit
 19980  _converterEmbedPayload
 20001  _converterEmbedNote
 20013  window.convertSingleFile
 20403  checkPrinterCompatibility
 20439  displayCompatibilityIndicator
 20489  window.addPrinter
 20584  window.loadBambuddyPrinters
 20605  window.editPrinter
 20673  window.loadStats
 20792  _getRatingReasonLabels
 20804  _renderHistoryCostBadge
 20818  toggleCostEditor
 20841  saveHistoryCost
 20877  _renderHistoryRatingBlock
 20900  _resetHistoryRating
 20915  toggleFailureReasonPicker
 20929  _onFailureReasonChange
 20942  confirmFailureRating
 20952  rateHistoryEntry
 20974  _populateHistoryPlatformFilter
 20987  window.applyHistoryFilters
 20991  window.resetHistoryFilters
 21003  _historyFilterParams
 21016  _historyWeekLabel
 21027  _renderHistoryPager
 21040  window.historyGoToWeek
 21046  window.loadHistory
 21161  _refreshHistoryDay
 21170  _historyTraceChip
 21178  _historyTraceButton
 21186  window.toggleHistoryDay
 21194  _checkHistoryFileExists
 21204  window.viewHistoryFile
 21212  window.reprintHistoryFile
 21221  loadDownloadHistory
 21267  _blinkFileCard
 21287  _resolveLibraryPath
 21297  window.goToFileInLibrary
 21366  window.clearDownloadHistory
 21378  window.deleteHistoryEntry
 21392  window.clearAllHistory
 21409  loadPrinters
 21420  formatDuration
 21430  renderPrinters
 21484  _setupPrinterCardCameras
 21502  _startPrinterCardCamera
 21519  _stopPrinterCardCamera
 21532  _isResin
 21533  _printerOfflineLogoHtml
 21539  _setPrinterCardOffline
 21560  stopAllPrinterCardCameras
 21566  _costElecLabel
 21568  getPrinterIcon
 21576  _renderSpoolChips
 21603  _miniWidgetSuppressed
 21607  _applyMiniWidgetVisibility
 21619  _updateMiniPrinterWidget
 21646  window.dismissMiniPrinterWidget
 21652  window._openMiniWidgetTarget
 21662  _normalizePrintJobName
 21672  _findLibraryFileForPrintJob
 21687  _printJobThumbError
 21693  _updatePrinterCardJob
 21724  initAccountCardsCollapsible
 21753  refreshAllPrinters
 21840  _checkMaintenanceBadge
 21863  openMaintenanceModal
 22012  renderMaintenanceBrandRecommendations
 22035  onMaintenanceBrandChange
 22051  quickAddRecommendedTask
 22068  loadMaintenanceTasks
 22096  renderMaintenanceTasks
 22139  toggleEditMaintenanceTask
 22163  saveMaintenanceTaskEdit
 22187  addMaintenanceTask
 22211  resetMaintenanceTask
 22225  deleteMaintenanceTask
 22239  addManualHours
 22261  startMaintenanceDueChecker
 22267  checkMaintenanceDueGlobal
 22284  showMaintenanceAlertPopup
 22308  checkLowStockOnStartup
 22320  showLowStockToast
 22356  showLowStockListPopup
 22390  _openShopUrl
 22394  showLowStockShopPopup
 22532  openPrinterMonitor
 22556  initMonitorUI
 22618  fetchAndUpdateMonitor
 22625  updateMonitorUI
 22700  _formatPrinterFinishedAt
 22713  loadPrinterCamera
 22747  closePrinterMonitor
 22761  renderTempRow
 22770  refreshPrinterStatus
 22775  deletePrinter
 22793  window.openAddPrinterModal
 22810  _printerTypeLabel
 22815  window.discoverPrinters
 22855  window.applyDiscoveredPrinter
 22881  window.togglePrinterFields
 22930  window.manualCheckUpdate
 23265  window.showQuitConfirmation
 23312  loadAppVersion
 23338  onDiagnosticAccordToggle
 23353  refreshDebugSessionStatus
 23367  enableDebugSessionAndRestart
 23395  startDiagnosticConsolePoll
 23405  stopDiagnosticConsolePoll
 23411  pollDiagnosticConsole
 23446  _journalFolder
 23452  openJournalModal
 23458  loadJournal
 23489  undoJournalEntry
 23501  _loadDashboardHealth
 23522  openHealthAlertsPopup
 23556  _trashKindLabel
 23560  _trashLeft
 23566  _trashSub
 23575  _fetchTrashItems
 23584  _updateTrashBadge
 23590  refreshTrashBadge
 23596  showTrashedToast
 23611  _loadDashboardTrash
 23631  _trashRefreshViews
 23640  restoreTrashItem
 23656  window.restoreTrashBatch
 23658  purgeTrashItem
 23671  emptyTrash
 23684  saveTrashRetention
 23692  openTrashModal
 23698  loadTrashModal
 23727  _loadDashboardChangelog
 23747  _healthDuration
 23752  _healthRows
 23774  refreshDiagnosticHealth
 23797  _diagFileStatusLabel
 23801  renderDiagnosticFiles
 23831  scanDiagnosticFiles
 23844  repairDiagnosticFiles
 23861  copyDiagnosticHealth
 23879  cancelIntegrityCheck
 23885  cancelThumbQueue
 23897  clearDiagnosticConsole
 23903  exportDiagnosticLogs
 25862  _applyCostSpoolSelection
 25874  _applyCostPrinterSelection
 26767  _isHiddenPlatePath
 26771  projectFileThumb
 26782  window.openProjectFile3D
 26797  window.openProjectFileInSlicer
 26803  refreshProjectsViews
 26812  _pickerShowError
 26818  _pickerClearError
 26830  renderProjectsGrid
 26866  window.setProjectsFilter
 26873  loadProjects
 26893  renderProjectCard
 26927  window.openProjectFormModal
 26971  window.saveProjectForm
 27009  window.deleteProjectConfirm
 27023  window.openProjectDetailModal
 27047  _gcodeItemHtml
 27077  window.openProjectGcodeInSlicer
 27090  window.downloadProjectGcode
 27116  _projectGcodeSectionHtml
 27129  window.uploadProjectGcodes
 27150  window.openFileGcodesModal
 27172  _renderFileGcodes
 27190  window.uploadFileGcodes
 27211  window.deleteFileGcode
 27221  window.saveProjectGcodeNotes
 27229  window.deleteProjectGcode
 27238  refreshProjectDetail
 27292  _scheduleProjectDetailRefresh
 27321  window.updateProjectFileQty
 27341  window.setProjectFileNeeded
 27356  window.removeProjectFile
 27370  window.openProjectFilePicker
 27377  window.openAddToProjectModal
 27456  window.openProjectFormForFile
 27463  window.confirmAddFileToProjects
 27483  window.confirmAddFilesToProject
 27504  window.openSelectionProjectModal
 27537  window.selectionOpenNewProject
 27544  window.selectionOpenExistingProjectList
 27573  window.confirmSendSelectionToProjects
 27595  _detectMobileBrowserContext
 27610  _renderPwaBrowserHint
 27642  window.openRemoteQRModal
 27648  window.openApkQRModal
 27670  window.copyApkDownloadUrl
 27681  window.setQrFormat
 27693  _loadQrCode
 27726  window.toggleRemoteAccessEnabled
 27753  window.loadRemoteAccess
 27832  window.saveFixedRemoteAccess
 27864  window.disableFixedRemoteAccess
 27885  window.saveCustomRemoteAccess
 27918  window.disableCustomRemoteAccess
 27939  window.copyRemoteUrl
 28082  suggestBedSize
 28092  applyBedSizeSuggestion
 28119  _reportRoundRect
 28123  _reportFit
 28129  _reportLoadImage
 28137  _renderPrintReportCanvas
 28229  window.openPrintReport
 28289  _workshopStatusInfo
 28296  _workshopTileHtml
 28323  _workshopRefresh
 28345  _workshopTick
 28349  _workshopKeepAwake
 28352  window.openWorkshopMode
 28409  window.onPrinterMeterKindChange
 28422  _collectMeterConfig
 28435  _fillMeterFields
 28448  window.testPrinterMeter
 28479  _refreshMeters
 28496  _startMeterPolling
 28501  window.openEnergyModal
 28521  _renderEnergy
 28554  window.deleteEnergySession
 28563  _fmtBytes
 28564  window.openTimelapseModal
 28584  _renderTimelapseList
 28619  window.saveTimelapseInterval
 28627  window.deleteTimelapse
 28635  loadTimelapsesPage
 28664  window.openStatusLinksModal
 28733  _acctCollapsedState
 28734  _acctSaveCollapsed
 28735  _acctResetOpen
 28737  refreshAcctModelsNav
 28764  _acctDate
 28770  _acctCard
 28798  loadAcctModels
 28844  _acctDestPopup
 28921  _acctDownloadUrls
 28983  runAcctDiagnostic
 29007  loadPrintablesAccount
 29019  savePrintablesAccount
 29032  disconnectPrintables
 29042  exportSpoolTag
 29055  _ofdLoadStatus
 29079  _ofdSearch
 29105  _ofdAdd
 29120  _ofdRefresh
 29132  _ofdImportFile
 29147  _optPick
 29166  _optImport
 29181  _ofdTab
 29192  openFilamentCatalogModal
 29380  _fetchPrintedFiles
 29386  _printedBaseName
 29387  _printedBadges
 29394  _printedWhen
 29399  removePrintedFile
 29415  loadPrintedPage
 29422  renderPrintedPage
 29466  _loadDashboardPrinted
 29557  runMerge3mf
 29633  _refreshLicenseBadge
 29647  _initLicenseBadge
 29744  _getUsageProfile
 29745  applyUsageProfile
 29929  window.StellioServerSlice
 30075  window.StellioExt
 30427  _collapseAllSections
 30467  _slicerFillTemplates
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
    62  loadSrcs
    67  pagerHtml
    76  ensurePicker
    88  closePicker
    89  pickModel
   143  wire
   157  pct
   163  waitJob
   241  cloudView
   407  bigprintGroups
   446  refreshBigPrintNav
   584  openSkipped
   630  installFlow
   947  plateEditor
  1219  refreshSvgLibNav
  1228  svglFiltered
  1233  svglCard
  1243  svglPaint
  1253  svglOpenInPlugin
  1260  svglEditName
  1280  svglEditTags
  1436  serverEdition
  1438  build
  1441  addReset
  1456  show
  1471  onShow
  1480  onShowPlugins
  1489  open
  1506  pvTheme
  1511  pvPost
  1512  pvApi
  1534  pvOpenPlugin
  1553  stOpenFileInPlugin
  1561  renderFilePluginActions
  1628  busyRunning
  1658  openPluginView
  1674  paintPluginNav
  1680  refreshPluginNav
  1689  wirePluginNav
  1701  applyHostFeatures
  1727  registerTab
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
| `de.json` | 4423 |
| `en.json` | 4423 |
| `es.json` | 4423 |
| `fr.json` | 4423 |
| `it.json` | 4423 |
| `ja.json` | 4423 |
| `pt.json` | 4423 |
| `zh.json` | 4423 |

## 8. Autres dossiers

| Dossier | Contenu | Fichiers |
|---|---|---|
| `tests/` | tests Pytest (API, navigateur avec Playwright) et vérifications du relais en Node (`*.mjs`) | 157 |
| `tools/` | outils de maintenance (génération de cartes, signature de plugins, notes de version, démarrage à blanc) | 452 |
| `sdk/` | SDK Python et JavaScript de l'API publique | 15 |
| `browser-extension/` | extension « Envoyer vers Stellio » (Chrome, Edge, Firefox) | 9 |
| `relay/` | relais Cloudflare Worker des signalements (issues GitHub) et nettoyage des pièces jointes | 5 |
| `apk-src/` | application Android compagnon (Java) | 22 |
| `packaging/` | lanceur et fichiers de construction des installateurs | 3 |
| `docs/` | documentation (architecture, sécurité, API, plugins, confidentialité, traductions du README) | 265 |
| `.github/` | workflows de construction, de signature et de publication | 14 |

Tests : 146 fichiers `tests/test_*.py`. Instantané des routes : `docs/routes.json` (`python tests/route_contract.py --update` après un ajout de route).
