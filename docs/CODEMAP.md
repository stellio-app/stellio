# CODEMAP — Stellio v1.4.7

Carte de navigation du code, **générée** par `tools/gen_codemap.py` (numéros de ligne exacts pour cette version). Ne pas la modifier à la main : relancer le script. L'ancienne carte rédigée à la main (jusqu'à la 1.0.7, numéros de ligne périmés) est conservée dans `docs/CODEMAP-historique.md`.

## 1. Vue d'ensemble

| Élément | Fichier | Lignes |
|---|---|---|
| Serveur Flask (routes, base SQLite, services) | `main.py` | 31416 |
| Interface (une seule page) | `interface/index.html` | 6121 |
| Logique de l'interface | `interface/script.js` | 30484 |
| Styles | `interface/style.css` | 11538 |

- Version : `CURRENT_VERSION = "1.4.7"` (`main.py` l.2245).
- Pas de framework front : les pages sont des `<div class="page" id="page-*">` affichées/masquées, les fenêtres ont l'id `modal-*`.
- Toutes les chaînes de l'interface passent par l'i18n (`languages/*.json`, `data-i18n` / `I18N.t`).

## 2. `main.py` — routes

| Ligne | Méthodes | Chemin | Fonction |
|---|---|---|---|
| 6218 | POST | `/api/csp-report` | `api_csp_report` |
| 9702 | POST | `/api/files/analyze` | `api_analyze_file` |
| 9794 | GET | `/` | `index` |
| 9794 | GET | `/index.html` | `index` |
| 9799 | GET | `/script.js` | `ui_script` |
| 9804 | GET | `/paged.js` | `ui_paged_script` |
| 9809 | GET | `/v113.js` | `ui_v113_script` |
| 9815 | GET | `/planning.js` | `ui_planning_script` |
| 9822 | GET | `/suite.js` | `suite_js` |
| 9827 | GET | `/assistant.js` | `ui_assistant_script` |
| 9832 | GET | `/api_tokens.js` | `ui_api_tokens_script` |
| 9837 | GET | `/loginlog.js` | `ui_loginlog_script` |
| 9842 | GET | `/trace.js` | `ui_trace_script` |
| 9846 | GET | `/management.js` | `ui_management_script` |
| 9850 | GET | `/filament_tags.js` | `ui_filament_tags_script` |
| 9855 | GET | `/style.css` | `ui_style` |
| 9860 | GET | `/sw.js` | `ui_service_worker` |
| 9920 | GET | `/api/auth/first-launch` | `api_first_launch` |
| 9976 | POST | `/api/auth/register` | `api_register` |
| 10032 | POST | `/api/auth/login` | `api_login` |
| 10081 | POST | `/api/auth/logout` | `api_logout` |
| 10097 | GET | `/api/auth/me` | `api_me` |
| 10117 | POST | `/api/auth/first-login` | `api_first_login` |
| 10155 | GET | `/api/auth/accounts` | `api_accounts_list` |
| 10171 | POST | `/api/auth/accounts` | `api_accounts_create` |
| 10208 | GET | `/api/auth/guests` | `api_guests_list` |
| 10223 | POST | `/api/auth/guests` | `api_guests_create` |
| 10247 | PUT | `/api/auth/guests/<int:guest_id>` | `api_guests_update` |
| 10268 | DELETE | `/api/auth/guests/<int:guest_id>` | `api_guests_delete` |
| 10284 | GET | `/api/auth/security-question` | `api_get_security_question` |
| 10316 | POST | `/api/auth/recovery-code/regenerate` | `api_regenerate_recovery_code` |
| 10336 | POST | `/api/auth/reset-with-recovery` | `api_reset_with_recovery` |
| 10383 | GET | `/api/app-config` | `api_app_config` |
| 10393 | GET | `/api/sources` | `api_get_sources` |
| 10472 | GET | `/api/sources/status` | `api_sources_status` |
| 10526 | GET | `/api/sources/suggestions` | `api_source_suggestions` |
| 10578 | POST | `/api/sources` | `api_add_source` |
| 10622 | POST | `/api/sources/drop` | `api_add_sources_from_drop` |
| 10693 | POST | `/api/files/upload-drop` | `api_upload_dropped_files` |
| 10773 | PUT | `/api/sources/<int:source_id>` | `api_update_source` |
| 10826 | DELETE | `/api/sources/<int:source_id>` | `api_delete_source` |
| 10900 | GET | `/api/accounts` | `api_get_accounts` |
| 10918 | GET | `/api/accounts/<platform>` | `api_get_account` |
| 10941 | GET | `/api/accounts/<platform>/key` | `api_get_account_key` |
| 10965 | POST | `/api/accounts/thingiverse/validate` | `validate_thingiverse_account` |
| 11052 | POST | `/api/accounts` | `api_save_account` |
| 11230 | POST | `/api/accounts/nexprint/browser-login` | `api_nexprint_browser_login` |
| 11313 | GET | `/api/accounts/nexprint/browser-login/status` | `api_nexprint_browser_login_status` |
| 11485 | POST | `/api/accounts/<platform>/browser-login` | `api_platform_browser_login` |
| 11592 | GET | `/api/accounts/<platform>/browser-login/status` | `api_platform_browser_login_status` |
| 11601 | POST | `/api/accounts/printables` | `api_save_printables_account` |
| 11625 | DELETE | `/api/accounts/<platform>` | `api_delete_account` |
| 11699 | GET | `/api/file/mesh` | `api_file_mesh` |
| 11838 | GET | `/api/file/plate-count` | `api_file_plate_count` |
| 12075 | POST | `/api/files/split-plates` | `api_split_plates` |
| 12154 | GET | `/api/files/split-plates/<job_id>` | `api_split_plates_status` |
| 12165 | POST | `/api/files/split-plates/<job_id>/cancel` | `api_split_plates_cancel` |
| 12323 | POST | `/api/ui/activity` | `api_ui_activity` |
| 12332 | GET | `/api/thumb` | `api_get_thumb` |
| 12507 | GET | `/api/thumb/failures` | `api_thumb_failures` |
| 12519 | POST | `/api/thumb/check` | `api_check_thumb` |
| 12662 | GET | `/api/journal` | `api_journal_list` |
| 12692 | POST | `/api/journal/undo` | `api_journal_undo` |
| 12735 | POST | `/api/thumb/cancel` | `api_thumb_cancel` |
| 12761 | GET | `/api/thumb/progress` | `api_thumb_progress` |
| 12800 | POST | `/api/thumb/pause` | `api_thumb_pause` |
| 12811 | GET | `/api/thumb/summary` | `api_thumb_summary` |
| 12821 | POST | `/api/thumb/generate-now` | `api_generate_thumb_now` |
| 12860 | POST | `/api/thumb/regen-batch` | `api_regen_thumb_batch` |
| 12901 | POST | `/api/analysis/run` | `api_analysis_run` |
| 12909 | POST | `/api/files/analyze-now` | `api_analyze_now` |
| 12921 | GET | `/api/tags` | `api_get_tags` |
| 12933 | POST | `/api/tags` | `api_create_tag` |
| 12957 | PUT | `/api/tags/<int:tag_id>` | `api_update_tag` |
| 12982 | DELETE | `/api/tags/<int:tag_id>` | `api_delete_tag` |
| 13000 | POST | `/api/tags/restore` | `api_restore_tag` |
| 13025 | POST | `/api/files/tags` | `api_assign_tags` |
| 13053 | POST | `/api/files/tags/bulk-add` | `api_assign_tags_bulk_add` |
| 13808 | GET | `/api/files/print-columns` | `api_file_print_columns` |
| 13930 | GET | `/api/files/summary` | `api_files_summary` |
| 13959 | POST | `/api/files/lookup` | `api_files_lookup` |
| 13991 | GET | `/api/files` | `api_get_files` |
| 14195 | GET | `/api/files/changes` | `api_check_changes` |
| 14235 | POST | `/api/files/invalidate-cache` | `api_invalidate_cache_route` |
| 14241 | GET | `/api/scan/status` | `api_scan_status` |
| 14247 | GET | `/api/scan/delta` | `scan_delta` |
| 14269 | POST | `/api/files/share` | `api_create_share_link` |
| 14305 | GET | `/api/slicer-fetch/<token>/<path:fname>` | `slicer_fetch_file` |
| 14337 | GET | `/share/<token>` | `download_shared_file` |
| 14384 | GET | `/api/peer/handshake` | `api_peer_handshake` |
| 14394 | POST | `/api/peer/receive-file` | `api_peer_receive_file` |
| 14633 | POST | `/api/files/open-with` | `api_open_file_with` |
| 14672 | GET | `/api/files/exists` | `api_file_exists` |
| 14730 | POST | `/api/files/restore-batch` | `api_restore_trash_batch` |
| 14811 | POST | `/api/files/rename` | `api_rename_file` |
| 14880 | GET | `/api/files/duplicates` | `api_find_duplicates` |
| 14994 | GET | `/api/files/duplicates/similar` | `api_find_similar_duplicates` |
| 15091 | GET | `/api/stats` | `api_get_stats` |
| 15233 | GET | `/api/print-history` | `api_get_print_history` |
| 15338 | DELETE | `/api/print-history/<int:entry_id>` | `api_delete_print_history` |
| 15356 | DELETE | `/api/print-history/clear` | `api_clear_print_history` |
| 15396 | POST | `/api/print-history/manual` | `api_manual_print_history` |
| 15496 | GET | `/api/printed-files` | `api_printed_files` |
| 15520 | DELETE | `/api/print-history/by-file` | `api_print_history_delete_by_file` |
| 15585 | POST | `/api/print-history/sent` | `api_print_history_mark_sent` |
| 15614 | GET | `/api/print-history/by-file` | `api_print_history_by_file` |
| 15646 | POST | `/api/print-history/<int:entry_id>/rate` | `api_rate_print_history` |
| 15687 | POST | `/api/print-history/<int:entry_id>/cost` | `api_set_print_history_cost` |
| 15731 | GET | `/api/print-photos` | `api_get_print_photos` |
| 15761 | POST | `/api/print-photos` | `api_add_print_photo` |
| 15813 | GET | `/api/print-photos/<int:photo_id>/image` | `api_get_print_photo_image` |
| 15832 | PATCH | `/api/print-photos/<int:photo_id>` | `api_update_print_photo` |
| 15850 | DELETE | `/api/print-photos/<int:photo_id>` | `api_delete_print_photo` |
| 15871 | POST | `/api/browse-folder` | `api_browse_folder` |
| 15893 | POST | `/api/files/move` | `api_move_file` |
| 15987 | POST | `/api/files/decompress` | `api_decompress_archive` |
| 16052 | POST | `/api/archive/extract-entry` | `api_archive_extract_entry` |
| 16091 | POST | `/api/files/cleanup-archive` | `api_cleanup_archive` |
| 17054 | POST | `/api/slicer/pre-slice-estimate` | `api_request_slice_estimate` |
| 17099 | GET | `/api/slicer/pre-slice-estimate` | `api_get_slice_estimate` |
| 17498 | GET | `/api/slicer/process-profiles` | `api_slicer_process_profiles` |
| 17531 | POST | `/api/slicer/send` | `api_send_to_slicer` |
| 17749 | POST | `/api/slicer/send-batch` | `api_slicer_send_batch` |
| 17864 | POST | `/api/picker/folder` | `api_pick_folder` |
| 17884 | POST | `/api/picker/file` | `api_pick_file` |
| 17909 | POST | `/api/test-connection` | `api_test_connection` |
| 18007 | POST | `/api/download/create-folder` | `api_create_download_folder` |
| 18169 | GET | `/api/download/progress/<int:download_id>` | `api_download_progress` |
| 18184 | POST | `/api/download/cancel/<int:download_id>` | `api_download_cancel` |
| 18724 | POST | `/api/accounts/makerworld/login` | `makerworld_login_step1` |
| 18757 | POST | `/api/accounts/makerworld/verify` | `makerworld_login_step2` |
| 18786 | DELETE | `/api/accounts/makerworld/disconnect` | `makerworld_disconnect` |
| 19322 | POST | `/api/download/preview` | `api_download_preview` |
| 19367 | POST | `/api/download` | `api_download_file` |
| 20119 | GET | `/api/download-history` | `api_get_download_history` |
| 20138 | DELETE | `/api/download-history/clear` | `api_clear_download_history` |
| 20154 | GET | `/api/file/data` | `api_get_file_data` |
| 20210 | GET | `/api/model-notes` | `api_model_notes_get` |
| 20225 | PUT | `/api/model-notes` | `api_model_notes_put` |
| 20250 | GET | `/api/favorites` | `api_get_favorites` |
| 20270 | POST | `/api/favorites` | `api_toggle_favorite` |
| 20308 | GET | `/api/print-queue` | `api_get_print_queue` |
| 20326 | POST | `/api/print-queue` | `api_add_to_print_queue` |
| 20361 | DELETE | `/api/print-queue` | `api_remove_from_print_queue` |
| 20384 | POST | `/api/print-queue/reorder` | `api_reorder_print_queue` |
| 20408 | POST | `/api/presence/heartbeat` | `api_presence_heartbeat` |
| 20434 | GET | `/api/presence/active` | `api_presence_active` |
| 20462 | GET | `/api/notifications` | `api_get_notifications` |
| 20690 | POST | `/api/notifications` | `api_create_notification` |
| 20732 | POST | `/api/notifications/<int:notif_id>/read` | `api_mark_notification_read` |
| 20798 | GET | `/api/notifications/all` | `api_notifications_all` |
| 20831 | POST | `/api/notifications/clear-read` | `api_notifications_clear_read` |
| 20843 | POST | `/api/notifications/read-all` | `api_mark_all_notifications_read` |
| 20862 | DELETE | `/api/notifications/<int:notif_id>` | `api_delete_notification` |
| 20891 | GET | `/api/projects` | `api_get_projects` |
| 20933 | POST | `/api/projects` | `api_create_project` |
| 20966 | GET | `/api/projects/<int:project_id>` | `api_get_project` |
| 21012 | PUT | `/api/projects/<int:project_id>` | `api_update_project` |
| 21043 | DELETE | `/api/projects/<int:project_id>` | `api_delete_project` |
| 21079 | POST | `/api/projects/restore` | `api_restore_project` |
| 21112 | POST | `/api/projects/<int:project_id>/files` | `api_add_project_files` |
| 21146 | PUT | `/api/projects/<int:project_id>/files` | `api_update_project_file` |
| 21732 | GET | `/api/feedback/config` | `api_feedback_config` |
| 21743 | GET | `/api/system/modules` | `api_system_modules` |
| 22030 | GET | `/api/diagnostic/health` | `api_diagnostic_health` |
| 22053 | GET,PUT,DELETE | `/api/work/draft/<kind>` | `api_work_draft` |
| 22102 | GET | `/api/diagnostic/files` | `api_diagnostic_files` |
| 22128 | POST | `/api/diagnostic/files/repair` | `api_diagnostic_files_repair` |
| 22153 | GET | `/api/logs/export` | `api_export_logs` |
| 22165 | POST | `/api/logs/export-native` | `api_export_logs_native` |
| 22198 | GET | `/api/logs/tail` | `api_logs_tail` |
| 22238 | GET | `/api/debug/session` | `api_debug_session_status` |
| 22244 | POST | `/api/debug/enable` | `api_debug_session_enable` |
| 22257 | GET | `/api/settings` | `api_get_settings` |
| 22294 | POST | `/api/settings/undo` | `api_undo_settings` |
| 22308 | POST | `/api/settings` | `api_save_settings` |
| 22447 | GET | `/api/suggestions` | `api_get_suggestions` |
| 22508 | GET | `/api/onboarding/status` | `api_onboarding_status` |
| 22542 | POST | `/api/onboarding/dismiss` | `api_onboarding_dismiss` |
| 22555 | GET | `/api/changelog/latest` | `api_changelog_latest` |
| 22581 | GET | `/api/changelog/recent` | `api_changelog_recent` |
| 22602 | POST | `/api/changelog/seen` | `api_changelog_seen` |
| 23352 | GET | `/api/update/check` | `api_check_update` |
| 23376 | GET | `/api/update/version` | `api_get_version` |
| 23385 | POST | `/api/update/download` | `api_download_update` |
| 23413 | POST | `/api/update/install` | `api_install_update` |
| 23442 | GET | `/api/update/last-failure` | `api_update_last_failure` |
| 23451 | POST | `/api/update/last-failure/dismiss` | `api_update_last_failure_dismiss` |
| 23458 | GET | `/api/printers` | `api_get_printers` |
| 23498 | POST | `/api/printers` | `api_add_printer` |
| 23560 | GET | `/api/printers/discover` | `api_discover_printers` |
| 23623 | GET | `/api/printers/<int:pid>/job-thumb` | `api_printer_job_thumb` |
| 23651 | GET | `/api/printers/<int:pid>/status` | `api_printer_status` |
| 23706 | POST | `/api/printers/<int:pid>/upload` | `api_printer_upload` |
| 23737 | PUT | `/api/printers/<int:pid>/brand` | `api_printer_set_brand` |
| 23761 | PUT | `/api/printers/<int:pid>/power` | `api_printer_set_power` |
| 23790 | GET | `/api/printers/<int:pid>/camera/stream` | `api_printer_camera_stream` |
| 23835 | PUT | `/api/printers/<int:pid>` | `api_edit_printer` |
| 23922 | DELETE | `/api/printers/<int:pid>` | `api_delete_printer` |
| 24044 | POST | `/api/bambuddy/printers` | `api_bambuddy_printers` |
| 24077 | GET | `/api/printers/<int:pid>/camera/bambuddy` | `api_printer_camera_bambuddy` |
| 24480 | GET | `/api/printers/<int:pid>/camera` | `api_printer_camera` |
| 24548 | GET | `/api/printers/<int:pid>/maintenance` | `api_printer_maintenance_list` |
| 24605 | POST | `/api/printers/<int:pid>/maintenance` | `api_printer_maintenance_create` |
| 24644 | POST | `/api/printers/maintenance/<int:task_id>/reset` | `api_printer_maintenance_reset` |
| 24684 | PUT | `/api/printers/maintenance/<int:task_id>` | `api_printer_maintenance_update` |
| 24723 | DELETE | `/api/printers/maintenance/<int:task_id>` | `api_printer_maintenance_delete` |
| 24741 | POST | `/api/printers/<int:pid>/hours/add` | `api_printer_add_hours` |
| 24767 | GET | `/api/printers/maintenance/due` | `api_printer_maintenance_due` |
| 24964 | POST | `/api/app/quit` | `api_quit_app` |
| 24992 | POST | `/api/app/save-cache` | `api_save_cache` |
| 25228 | POST | `/api/sos-print/gcode/analyze` | `api_sos_print_gcode_analyze` |
| 25266 | POST | `/api/ollama/sos-print/questions` | `api_ollama_sos_print_questions` |
| 25382 | POST | `/api/ollama/sos-print/next-question` | `api_ollama_sos_print_next_question` |
| 25635 | POST | `/api/ollama/sos-print` | `api_ollama_sos_print` |
| 25902 | GET | `/api/sos-print/conversations` | `api_sos_print_conversations_list` |
| 25925 | GET | `/api/sos-print/conversations/<int:conv_id>` | `api_sos_print_conversation_get` |
| 25934 | DELETE | `/api/sos-print/conversations/<int:conv_id>` | `api_sos_print_conversation_delete` |
| 25962 | GET | `/api/sos-print/conversations/photo/<path:filename>` | `api_sos_print_conversation_photo` |
| 25984 | POST | `/api/sos-print/conversations/<int:conv_id>/photo` | `api_sos_print_conversation_add_photo` |
| 26009 | POST | `/api/sos-print/conversations/<int:conv_id>/resolve` | `api_sos_print_conversation_resolve` |
| 26041 | POST | `/api/sos-print/conversations/<int:conv_id>/reopen` | `api_sos_print_conversation_reopen` |
| 26051 | POST | `/api/ollama/semantic-search` | `api_ollama_semantic_search` |
| 26379 | POST | `/api/ollama/recommend-profile` | `api_ollama_recommend_profile` |
| 26630 | POST | `/api/nesting/arrange` | `api_nesting_arrange` |
| 26733 | POST | `/api/ollama/recommend-profile-batch` | `api_ollama_recommend_profile_batch` |
| 26908 | GET | `/api/ai/restock-check` | `api_ai_restock_check` |
| 27096 | GET | `/api/eco/estimate` | `api_eco_estimate` |
| 27262 | POST | `/api/accounts/tigertag/login` | `tigertag_password_login` |
| 27471 | POST | `/api/accounts/tigertag/auto-detect-studio` | `tigertag_auto_detect_studio` |
| 27553 | GET | `/api/filament/spools` | `api_filament_spools` |
| 27687 | GET | `/api/links` | `api_links` |
| 27830 | GET | `/api/filament/buy-links` | `api_filament_buy_links` |
| 27968 | GET | `/api/reports/monthly` | `api_report_monthly` |
| 27987 | GET | `/api/reports/period` | `api_report_period` |
| 28095 | POST | `/api/reports/export` | `api_report_export` |
| 28108 | POST | `/api/reports/export-native` | `api_report_export_native` |
| 28142 | GET | `/api/filament/spool-report` | `api_spool_report` |
| 28462 | POST | `/api/model-updates/check` | `api_model_updates_check` |
| 28476 | GET | `/api/model-updates` | `api_model_updates_list` |
| 28503 | POST | `/api/model-updates/<int:item_id>/dismiss` | `api_model_updates_dismiss` |
| 29129 | GET | `/api/filament/shop-availability` | `api_filament_shop_availability` |
| 29143 | GET | `/api/filament/low-stock` | `api_filament_low_stock` |
| 29307 | GET | `/api/filament/restock` | `api_filament_restock` |
| 29376 | POST | `/api/filament/restock/flag` | `api_filament_restock_flag` |
| 29403 | POST | `/api/filament/restock/snooze` | `api_filament_restock_snooze` |
| 29502 | POST | `/api/files/pre-print-check` | `api_pre_print_check` |
| 29595 | GET | `/api/filament/compatibility` | `api_filament_compatibility` |
| 29677 | GET | `/api/filament/printable-files` | `api_filament_printable_files` |
| 29727 | GET | `/api/filament/printable-now` | `api_filament_printable_now` |
| 29800 | GET | `/api/filament/tigertag` | `api_list_tigertag_spools` |
| 30007 | POST | `/api/filament/manual/import/preview` | `api_manual_spools_import_preview` |
| 30029 | POST | `/api/filament/manual/import` | `api_manual_spools_import` |
| 30146 | GET | `/api/slicers/installed` | `api_slicers_installed` |
| 30160 | GET | `/api/slicers/discover` | `api_slicers_discover` |
| 30194 | POST | `/api/slicers/discover/decline` | `api_slicers_discover_decline` |
| 30202 | GET | `/manifest.json` | `pwa_manifest` |
| 30237 | GET | `/api/network-info` | `api_network_info` |
| 30248 | GET | `/api/ping` | `api_ping` |
| 30471 | GET | `/api/qrcode` | `api_qrcode` |
| 30541 | GET | `/api/remote-access` | `api_remote_access` |
| 30551 | POST | `/api/remote-access/toggle` | `api_remote_access_toggle` |
| 30609 | POST | `/api/remote-access/custom` | `api_remote_access_custom` |
| 30631 | POST | `/api/remote-access/disable-custom` | `api_remote_access_disable_custom` |
| 30648 | POST | `/api/remote-access/configure` | `api_remote_access_configure` |
| 30676 | POST | `/api/remote-access/disable-fixed` | `api_remote_access_disable_fixed` |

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
  5962  def _desktop_only_guard
  5986  def _desktop_only_cookie
  5993  def _csrf_protect
  6038  def _is_viewer
  6041  def _viewer_sanitize
  6050  def _viewer_guard
  6090  def _gzip_big_json
  6118  def _gzip_static_files
  6157  def _csp_strict
  6162  def _set_security_headers
  6218  def api_csp_report
  6231  def _handle_payload_too_large
  6235  def _handle_internal_error
  6245  def _step_to_trimesh
  6274  def _amf_to_trimesh
  6349  def _stl_huge_limit
  6364  class ModelTooLargeError
  6368  def _stl_is_huge
  6378  def _stl_binary_count
  6395  def _stl_looks_ascii
  6400  def _stl_is_ascii
  6413  def _stl_ascii_chunks
  6457  def _stl_iter_chunks
  6476  def stl_stream_stats
  6497  def stl_cluster_decimate
  6535  def _check_mesh_fits_in_memory
  6550  def load_model_mesh
  6589  class UnsafeArchiveError
  6592  def _assert_safe_member_path
  6609  def _assert_archive_limits
  6615  def _assert_member_sizes
  6622  def safe_extract_zip
  6630  def safe_extract_tar
  6648  def safe_extract_rar
  6658  def safe_extract_7z
  6672  def is_virtual_archive_path
  6675  def split_virtual_archive_path
  6679  def read_archive_entry_bytes
  6700  def get_cache_key
  6704  def load_file_cache
  6731  def _read_cache_json_safe
  6752  def _atomic_replace
  6770  def save_file_cache
  6798  def note_deleted_paths
  6810  def drop_recently_deleted
  6830  def invalidate_cache
  6838  def _migrate_file_cache_schema
  6910  def _backfill_multiplate_tags
  6972  def _norm_source_path
  6976  def _cache_add_downloaded_file
  7040  def _invalidate_cache_after_download
  7052  def mark_download_complete_and_refresh_thumbnail
  7070  def process_generation_queue
  7275  def _get_transformed_scene_geometries
  7295  def _concatenate_filtering_outliers
  7333  def _parse_3mf_plate_object_ids
  7365  def get_3mf_plate_count
  7374  def _plate_count_memoized
  7387  def _hex_to_rgb
  7398  def _decode_paint_state
  7432  def _read_3mf_color_context
  7479  def _read_3mf_material_groups
  7497  def _export_colored_stl
  7521  def _fast_parse_mesh_block
  7584  def _resolve_3mf_plate_mesh
  7921  def load_3mf_mesh
  8063  def _build_multiplate_overview_mesh
  8128  def create_fallback_thumbnail
  8166  def _draw_fallback_cube
  8181  def _thumb_base_rgb
  8192  def _clean_preview_background
  8226  def _prusa_mono_filament_rgb
  8246  def _extract_3mf_embedded_preview
  8296  def _extract_3mf_plate_montage
  8363  def _consume_thumb_timeout
  8372  def _live_thumb_ghosts
  8379  def _render_cancelled
  8384  def _wait_for_thumb_ghosts
  8408  def _thumb_sig
  8416  def _thumb_json_load
  8425  def _thumb_json_save
  8435  def _thumb_crash_init
  8455  def _thumb_crashed_before
  8464  def _thumb_inflight_mark
  8479  def _thumb_isolate_all_default
  8494  def _thumb_ui_gate_open
  8498  def _thumb_ui_gate_open_later
  8510  def _thumb_ui_gate_wait
  8515  def _thumb_worker_cmd
  8521  def _thumb_crash_record
  8529  def _render_thumb_isolated
  8578  def generate_thumbnail_pyrender
  8658  def _thumb_tmp_path
  8668  def _thumb_tmp_dir
  8679  def _sweep_thumb_tmp
  8702  def _thumb_tmp_space_ok
  8711  def _generate_thumbnail_pyrender_impl
  8996  def _raster_zbuffer
  9067  def _generate_thumbnail_raster
  9174  def _mesh_open_edge_count
  9201  def mesh_really_needs_repair
  9220  def _analysis_hash
  9224  def _analysis_stat
  9232  def analysis_db_get
  9253  def analysis_db_put
  9273  def analyze_3d_file_stored
  9288  def analysis_background_worker
  9351  def thumb_render_migration_worker
  9462  def _record_integrity_hint
  9478  def _take_integrity_hint
  9487  def _analyze_huge_stl
  9508  def _unc_host_unavailable
  9522  def _smb_kwargs_for_any_path
  9540  def analyze_3d_file
  9609  def _flush_analysis_pending
  9633  def _queue_analysis_for_cache
  9654  def get_cached_3d_analysis
  9702  def api_analyze_file
  9786  def _ui_file
  9794  def index
  9799  def ui_script
  9804  def ui_paged_script
  9809  def ui_v113_script
  9815  def ui_planning_script
  9822  def suite_js
  9827  def ui_assistant_script
  9832  def ui_api_tokens_script
  9837  def ui_loginlog_script
  9842  def ui_trace_script
  9846  def ui_management_script
  9850  def ui_filament_tags_script
  9855  def ui_style
  9860  def ui_service_worker
  9871  def _macos_ui_lang
  9883  def _system_ui_lang
  9920  def api_first_launch
  9931  def _check_rate_limit
  9945  def _record_failed_attempt
  9950  def _client_ip
  9953  def _check_ip_rate_limit
  9966  def _record_ip_failure
  9970  def _clear_attempts
  9976  def api_register
 10032  def api_login
 10081  def api_logout
 10087  def _accounts_count
 10097  def api_me
 10107  def _first_login_guard
 10117  def api_first_login
 10141  def _first_account_id
 10146  def _is_account_owner
 10155  def api_accounts_list
 10171  def api_accounts_create
 10208  def api_guests_list
 10223  def api_guests_create
 10247  def api_guests_update
 10268  def api_guests_delete
 10284  def api_get_security_question
 10307  def _decoy_security_question_key
 10316  def api_regenerate_recovery_code
 10336  def api_reset_with_recovery
 10383  def api_app_config
 10393  def api_get_sources
 10409  def _network_up
 10433  def _smb_host_reachable
 10445  def _check_one_source_available
 10472  def api_sources_status
 10507  def _count_3d_files
 10526  def api_source_suggestions
 10578  def api_add_source
 10622  def api_add_sources_from_drop
 10693  def api_upload_dropped_files
 10773  def api_update_source
 10826  def api_delete_source
 10900  def api_get_accounts
 10918  def api_get_account
 10941  def api_get_account_key
 10965  def validate_thingiverse_account
 11052  def api_save_account
 11123  def _nexprint_save_token
 11138  def _nexprint_save_credentials
 11154  def _nexprint_load_credentials
 11172  def _nexprint_autofill_js
 11212  def _nexprint_cookie_from_window
 11230  def api_nexprint_browser_login
 11313  def api_nexprint_browser_login_status
 11341  def _host_matches
 11346  def _clean_cookie_header
 11353  def _bl_save_token
 11368  def _bl_save_credentials
 11383  def _bl_load_credentials
 11400  def _bl_autofill_js
 11453  def _bl_scan_jwt
 11463  def _bl_cookies_from_window
 11485  def api_platform_browser_login
 11592  def api_platform_browser_login_status
 11601  def api_save_printables_account
 11625  def api_delete_account
 11640  def _viewer_cache_file
 11653  def _viewer_cache_store
 11685  def _viewer_build_3mf
 11699  def api_file_mesh
 11838  def api_file_plate_count
 11873  def _unique_file_path
 11883  def _rewrite_3mf_model_settings
 11924  def _rewrite_3mf_build_items
 11944  def _rewrite_3mf_xml_parts
 11971  def _split_3mf_plate_to_3mf
 12012  def _split_3mf_plate_to_stl
 12024  class _JobCancelled
 12031  def _purge_split_jobs
 12039  def _run_split_plates
 12075  def api_split_plates
 12154  def api_split_plates_status
 12165  def api_split_plates_cancel
 12179  def _is_hidden_plate_path
 12183  def _thumb_base_path
 12188  def _has_thumb_on_disk
 12193  def _write_thumb_from_3mf_preview
 12213  def _hide_dir_on_windows
 12222  def _rescan_sources_in_background
 12243  def _expand_multiplate_3mf_for_project
 12302  def _expand_project_file_items
 12323  def api_ui_activity
 12332  def api_get_thumb
 12361  def update_cache_thumb_status
 12381  def _schedule_trailing_thumb_flush
 12393  def _run_trailing_thumb_flush
 12403  def flush_pending_thumb_updates
 12440  def pregenerate_thumbnails_on_startup
 12507  def api_thumb_failures
 12519  def api_check_thumb
 12562  def reconcile_thumbnails_with_disk
 12647  def _journal_entry_can_undo
 12662  def api_journal_list
 12692  def api_journal_undo
 12735  def api_thumb_cancel
 12761  def api_thumb_progress
 12800  def api_thumb_pause
 12811  def api_thumb_summary
 12821  def api_generate_thumb_now
 12860  def api_regen_thumb_batch
 12901  def api_analysis_run
 12909  def api_analyze_now
 12921  def api_get_tags
 12933  def api_create_tag
 12957  def api_update_tag
 12982  def api_delete_tag
 13000  def api_restore_tag
 13025  def api_assign_tags
 13053  def api_assign_tags_bulk_add
 13083  def extract_archive_to_disk
 13155  def scan_local_folder
 13218  def scan_smb_folder_recursive
 13306  def _get_or_create_tag
 13320  def _auto_tag_new_files
 13372  def _source_allowed_exts
 13389  def _filter_files_for_source
 13396  def _drop_disabled_type_files
 13418  def _do_background_scan
 13643  def _auto_scan_scheduler
 13677  def _md5_path
 13687  def _cache_listing_shared
 13713  def _read_cache_for_listing
 13727  def _fold
 13732  def _dir_of
 13744  def _listing_sort_spec
 13750  def _listing_sorted
 13764  def _file_print_columns
 13808  def api_file_print_columns
 13822  def _enrich_listing_page
 13871  def _listing_visible
 13876  def _is_bigprint_entry
 13883  def _listing_bp_paths
 13894  def _files_page_fast
 13930  def api_files_summary
 13959  def api_files_lookup
 13991  def api_get_files
 14195  def api_check_changes
 14235  def api_invalidate_cache_route
 14241  def api_scan_status
 14247  def scan_delta
 14269  def api_create_share_link
 14305  def slicer_fetch_file
 14337  def download_shared_file
 14354  def _get_or_create_local_peer_key
 14361  def _get_primary_user_id
 14369  def require_peer_key
 14384  def api_peer_handshake
 14394  def api_peer_receive_file
 14469  class _bulk_source_scope
 14482  def _get_all_source_paths
 14503  def _is_path_within_sources
 14559  def _get_source_root_paths
 14572  def _cleanup_empty_parent_dirs
 14594  def _show_open_with_dialog_windows
 14633  def api_open_file_with
 14672  def api_file_exists
 14730  def api_restore_trash_batch
 14738  def api_restore_trash_batch_core
 14811  def api_rename_file
 14880  def api_find_duplicates
 14927  def _analysis_db_get_many
 14952  def _similar_signature
 14956  def _group_similar
 14975  def _geometric_signatures_match
 14994  def api_find_similar_duplicates
 15091  def api_get_stats
 15233  def api_get_print_history
 15338  def api_delete_print_history
 15356  def api_clear_print_history
 15371  def _sync_print_success_links
 15396  def api_manual_print_history
 15496  def api_printed_files
 15520  def api_print_history_delete_by_file
 15562  def _multiplate_sent_from_parts
 15585  def api_print_history_mark_sent
 15614  def api_print_history_by_file
 15646  def api_rate_print_history
 15687  def api_set_print_history_cost
 15731  def api_get_print_photos
 15761  def api_add_print_photo
 15813  def api_get_print_photo_image
 15832  def api_update_print_photo
 15850  def api_delete_print_photo
 15871  def api_browse_folder
 15893  def api_move_file
 15987  def api_decompress_archive
 16052  def api_archive_extract_entry
 16091  def api_cleanup_archive
 16106  def get_slice_temp_dir
 16120  def _export_reoriented_mesh
 16152  def _slicer_reads_cad_natively
 16160  def _prepare_model_for_slicer
 16192  def _popen_kwargs_silent
 16198  def _slicer_search_roots
 16211  def _find_exe_by_glob
 16222  def _find_exe_in_registry
 16241  def _locate_slicer
 16247  def _macos_search_roots
 16252  def _macos_bundle_executable
 16281  def _find_app_bundle
 16294  def _locate_slicer_macos
 16489  def locate_slicer_by_id
 16515  def _detect_cura
 16553  def detect_installed_slicers
 16589  def get_cached_installed_slicers
 16596  def _parse_duration_to_seconds
 16611  def _seconds_to_result
 16628  def _extract_gcode_from_gcode3mf
 16658  def _filament_length_m_to_weight_g
 16663  def _extract_weight_time_from_gcode_text
 16700  def parse_bambu_orca_gcode3mf
 16707  def parse_slic3r_derived_gcode
 16723  def parse_cura_gcode
 16734  def parse_generic_output
 16744  def _json_profile_type
 16752  def run_silent_slice
 16884  def _slice_cache_set
 16890  def process_slice_estimate_queue
 16995  def detect_platform_from_path
 17007  def find_slicer_by_name
 17019  def _clean_scale_pct
 17027  def _slice_estimate_key
 17035  def _attached_gcode_estimate
 17054  def api_request_slice_estimate
 17090  def _get_cached_slice_estimate_seconds
 17099  def api_get_slice_estimate
 17143  def _resolve_slicer_family
 17163  def _profile_fits_family
 17172  def _normalize_hex_colour
 17179  def _assigned_spool_for_files
 17196  def _filament_profiles_with_colour
 17244  def _load_template_3mf_cfg
 17263  def _embed_profiles_for_slicer
 17310  def _build_3mf_with_settings
 17384  def _resolve_slicer_profile_paths
 17453  def _is_resin_printer_row
 17458  def _installed_resin_slicer_value
 17471  def _slicer_for_printer
 17498  def api_slicer_process_profiles
 17531  def api_send_to_slicer
 17749  def api_slicer_send_batch
 17864  def api_pick_folder
 17884  def api_pick_file
 17909  def api_test_connection
 17976  def _find_covering_source
 18007  def api_create_download_folder
 18169  def api_download_progress
 18184  def api_download_cancel
 18202  def printables_get_model_files
 18240  def printables_get_download_link
 18290  class NexprintError
 18296  def _nexprint_clean_token
 18306  def _nexprint_json
 18330  def _nexprint_auth_strategies
 18340  def nexprint_get_model_files
 18494  def makerworld_get_model_files
 18705  def _makerworld_save_token
 18724  def makerworld_login_step1
 18757  def makerworld_login_step2
 18786  def makerworld_disconnect
 18804  class ModelPageError
 18810  def _is_public_http_url
 18828  def model_page_get_files
 18891  def _cookie_header_to_dict
 18900  def crealitycloud_get_model_files
 18972  def snapmaker_get_model_files
 19043  def _download_model_page_platform
 19149  def _makerworld_token_for_user
 19161  def _makerworld_url_parts
 19176  def _dl_tag
 19184  def _dl_select
 19189  def _dl_target_dir
 19211  def _dl_existing_names
 19219  def _dl_file_name
 19223  def _dl_choices
 19247  def _thingiverse_list_files
 19267  def _dl_account_secret
 19279  def _dl_listing
 19312  def _normalize_download_url
 19322  def api_download_preview
 19367  def api_download_file
 20068  def _ensure_download_folder_registered
 20103  def save_download_history
 20119  def api_get_download_history
 20138  def api_clear_download_history
 20154  def api_get_file_data
 20187  def _follow_model_notes
 20210  def api_model_notes_get
 20225  def api_model_notes_put
 20250  def api_get_favorites
 20270  def api_toggle_favorite
 20308  def api_get_print_queue
 20326  def api_add_to_print_queue
 20361  def api_remove_from_print_queue
 20384  def api_reorder_print_queue
 20408  def api_presence_heartbeat
 20434  def api_presence_active
 20454  def _notif_kind
 20462  def api_get_notifications
 20490  def _register_toast_identity
 20508  def _send_windows_toast
 20533  def _toast_worker
 20543  def _send_native_notification
 20559  def _send_native_notification_now
 20588  def _server_t
 20603  def _webhook_emit
 20624  def _webhook_active
 20635  def _push_notify_async
 20642  def _push_wanted
 20656  def _normalize_dedup_key
 20661  def _dedupe_notifications_once
 20690  def api_create_notification
 20732  def api_mark_notification_read
 20752  def _notif_category
 20774  def _notif_source
 20798  def api_notifications_all
 20831  def api_notifications_clear_read
 20843  def api_mark_all_notifications_read
 20862  def api_delete_notification
 20879  def _project_effective_status
 20891  def api_get_projects
 20933  def api_create_project
 20966  def api_get_project
 21012  def api_update_project
 21043  def api_delete_project
 21079  def api_restore_project
 21112  def api_add_project_files
 21146  def api_update_project_file
 21219  def _acct_redact
 21228  def _acct_log
 21234  def _acct_json_shape
 21242  def _acct_probe
 21274  def _acct_extract_list
 21292  def _acct_deep_items
 21314  def _acct_ts
 21319  def _acct_first
 21327  def _acct_norm_thingiverse
 21345  def _acct_norm_makerworld
 21372  def _acct_norm_generic
 21423  def _acct_token_for
 21444  def _acct_run_candidates
 21482  def _acct_cands
 21530  def _load_mesh_for_conversion
 21628  def _feedback_repo
 21632  def _feedback_relay
 21638  def _feedback_load
 21650  def _feedback_save
 21657  def _feedback_status
 21670  def _feedback_public
 21684  def _gh_headers
 21692  def _feedback_refresh
 21726  def _feedback_find
 21732  def api_feedback_config
 21743  def api_system_modules
 21772  def _redact_secrets
 21786  def _get_ram_info
 21812  def _printers_tech_summary
 21835  def _collect_diagnostic_info
 21919  def build_diagnostic_zip_bytes
 21935  def _log_tail_counts
 21958  def _collect_health_info
 22030  def api_diagnostic_health
 22044  def _work_draft_path
 22053  def api_work_draft
 22095  def _files_manifest
 22102  def api_diagnostic_files
 22128  def api_diagnostic_files_repair
 22153  def api_export_logs
 22165  def api_export_logs_native
 22198  def api_logs_tail
 22238  def api_debug_session_status
 22244  def api_debug_session_enable
 22257  def api_get_settings
 22294  def api_undo_settings
 22308  def api_save_settings
 22427  def load_changelog
 22447  def api_get_suggestions
 22508  def api_onboarding_status
 22542  def api_onboarding_dismiss
 22555  def api_changelog_latest
 22581  def api_changelog_recent
 22602  def api_changelog_seen
 22616  def _fetch_expected_sha256
 22647  def _extract_release_notes_for_lang
 22667  def get_current_app_language
 22675  def get_current_version
 22681  def _release_age_minutes
 22690  def check_for_updates
 22781  def _find_real_content_dir
 22793  def _ps_quote
 22797  def _build_windows_relay_batch
 22859  def _unix_guard_prepare
 22871  def _sh_quote
 22875  def _unix_guard_check_block
 22905  def _version_from_name
 22910  def install_update
 23215  def _update_private_dir
 23225  def _update_url_allowed
 23233  def _update_forbidden
 23247  def _update_file_sha256
 23255  def download_update
 23314  def _check_for_updates_cached
 23327  def _repair_smb_sources
 23343  def _prewarm_update_check
 23352  def api_check_update
 23376  def api_get_version
 23385  def api_download_update
 23413  def api_install_update
 23442  def api_update_last_failure
 23451  def api_update_last_failure_dismiss
 23458  def api_get_printers
 23479  def _extract_bed_config
 23498  def api_add_printer
 23560  def api_discover_printers
 23603  def _klipper_fetch_job_thumbnail
 23623  def api_printer_job_thumb
 23651  def api_printer_status
 23706  def api_printer_upload
 23737  def api_printer_set_brand
 23761  def api_printer_set_power
 23790  def api_printer_camera_stream
 23835  def api_edit_printer
 23922  def api_delete_printer
 23945  def _bambuddy_base
 23959  def _bambuddy_get
 23966  def _bambuddy_clean_config
 23983  def _bambuddy_printer_id
 23990  def _bambuddy_status
 24044  def api_bambuddy_printers
 24077  def api_printer_camera_bambuddy
 24109  def _resolve_printer_camera
 24263  def _ensure_v086_tables
 24306  def _printer_status_cached
 24324  def _extract_jpeg
 24333  def _grab_mjpeg_frame
 24356  def _timelapse_grab_frame
 24426  def _compute_quality_drift
 24480  def api_printer_camera
 24497  def _fetch_moonraker_total_print_hours
 24511  def _serialize_maintenance_task
 24548  def api_printer_maintenance_list
 24605  def api_printer_maintenance_create
 24644  def api_printer_maintenance_reset
 24684  def api_printer_maintenance_update
 24723  def api_printer_maintenance_delete
 24741  def api_printer_add_hours
 24767  def api_printer_maintenance_due
 24816  def _ensure_workshop_tables
 24859  def _least_loaded_printer
 24873  def _num
 24898  def _cleanup_before_exit
 24926  def _desktop_relaunch_command
 24943  def _spawn_delayed_relaunch
 24964  def api_quit_app
 24992  def api_save_cache
 25038  def _visual_ollama_opts
 25043  def _visual_local_check
 25048  def _material_ref_block
 25053  def _autofill_actual_print_time
 25091  def _sosprint_status_with_timeout
 25105  def _sosprint_printer_env_block
 25228  def api_sos_print_gcode_analyze
 25266  def api_ollama_sos_print_questions
 25382  def api_ollama_sos_print_next_question
 25605  def _prepare_sosprint_photo_b64
 25617  def _save_sosprint_conversation_photo
 25635  def api_ollama_sos_print
 25863  def _sosprint_serialize_conversation
 25902  def api_sos_print_conversations_list
 25925  def api_sos_print_conversation_get
 25934  def api_sos_print_conversation_delete
 25962  def api_sos_print_conversation_photo
 25984  def api_sos_print_conversation_add_photo
 26009  def api_sos_print_conversation_resolve
 26041  def api_sos_print_conversation_reopen
 26051  def api_ollama_semantic_search
 26171  def _analyze_mesh_for_recommendation
 26205  def _get_profile_success_stats
 26247  def _build_slim_profiles_with_history
 26259  def _resolve_recommended_profile_id
 26269  def _profile_matches_printer
 26275  def _filter_profiles_by_selection
 26287  def _find_selected_filament_profile
 26298  def _build_filament_context_note
 26316  def _format_duration_fr
 26322  def _estimate_print_seconds
 26360  def _build_process_filament_note
 26379  def api_ollama_recommend_profile
 26500  def _pack_footprints_shelf
 26535  def _pack_footprints
 26563  def _get_polygon_footprint
 26572  def _pack_polygons
 26630  def api_nesting_arrange
 26733  def api_ollama_recommend_profile_batch
 26823  def _get_spoolman_slots
 26828  def _slot_usable_g
 26837  def _slot_needs_spool_change
 26843  def _get_spool_remaining_g
 26867  def _check_restock_for_files
 26908  def api_ai_restock_check
 26920  def _get_required_weight_for_file
 26956  def _compute_estimated_cost
 27033  def _get_material_for_file
 27054  def _compute_eco_estimate
 27096  def api_eco_estimate
 27107  def _get_bambu_ams_slots
 27146  def _get_manual_filament_slots
 27206  def _tigertag_lookup_email
 27248  def _tigertag_login_throttled
 27262  def tigertag_password_login
 27328  def _tigertag_server_extra_roots
 27352  def _tigertag_studio_platform_bases
 27362  def _tigertag_studio_candidate_roots
 27390  def _tigertag_studio_scan_tokens
 27471  def tigertag_auto_detect_studio
 27553  def api_filament_spools
 27612  def _shop_site_key
 27624  def _load_ofd_shops
 27638  def _merge_ofd_shops
 27662  def load_useful_links
 27666  def _load_useful_links_base
 27687  def api_links
 27706  def _low_stock_thresholds
 27720  def _is_low_stock
 27729  def _spool_search_query
 27740  def _brand_key
 27745  def _shop_brand_aliases
 27762  def _shop_matches_brand
 27780  def _brand_shop_query
 27795  def _spool_buy_info
 27830  def api_filament_buy_links
 27871  def _prev_month
 27879  def _report_period_bounds
 27897  def _monthly_report_data
 27905  def _report_data_range
 27968  def api_report_monthly
 27987  def api_report_period
 28013  def build_report_pdf_bytes
 28095  def api_report_export
 28108  def api_report_export_native
 28142  def api_spool_report
 28199  def _model_ref_from_url
 28214  def _parse_remote_dt
 28231  def _fingerprint
 28236  def _printables_fetch_state
 28270  def _makerworld_fetch_state
 28295  def _thingiverse_fetch_state
 28315  def _insert_notification_once
 28331  def _model_updates_collect
 28351  def _thingiverse_token_for
 28365  def _check_one_model_update
 28431  def _model_updates_run
 28462  def api_model_updates_check
 28476  def api_model_updates_list
 28503  def api_model_updates_dismiss
 28524  def _append_stock_aware_warnings
 28605  def _filament_info_for_file
 28670  def _shop_norm
 28675  def _shop_tokens
 28679  def _hex_to_color_group
 28711  def _build_spool_spec
 28740  def _eval_product
 28761  def _shop_http_get
 28772  def _shop_platform
 28786  def _shop_origin
 28792  def _shop_base
 28802  def _price_str
 28810  def _shop_search_shopify
 28843  def _html_text
 28848  def _prestashop_parse_html
 28870  def _page_availability
 28882  def _shop_search_prestashop
 28930  def _shop_search_woocommerce
 28955  def _check_shop
 28987  def load_filament_shops
 29000  def _search_spool_in_shops
 29129  def api_filament_shop_availability
 29143  def api_filament_low_stock
 29203  def _restock_threshold_g
 29211  def _restock_key
 29215  def _restock_collect_spools
 29260  def _restock_forecast_days
 29268  def _forecast_daily_use
 29307  def api_filament_restock
 29376  def api_filament_restock_flag
 29403  def api_filament_restock_snooze
 29430  def _bed_fit
 29448  def _append_bed_fit_warnings
 29502  def api_pre_print_check
 29595  def api_filament_compatibility
 29665  def _slot_matches_material
 29677  def api_filament_printable_files
 29727  def api_filament_printable_now
 29800  def api_list_tigertag_spools
 29848  def _spool_import_norm
 29854  def _spool_import_color_hex
 29879  def _spool_import_read_table
 29917  def _spool_import_to_float
 29930  def _spool_import_cell_text
 29940  def _spool_import_parse
 30007  def api_manual_spools_import_preview
 30029  def api_manual_spools_import
 30072  def _consume_filament_slot
 30095  def get_local_ip
 30146  def api_slicers_installed
 30160  def api_slicers_discover
 30194  def api_slicers_discover_decline
 30202  def pwa_manifest
 30237  def api_network_info
 30248  def api_ping
 30276  def get_remote_state
 30281  def _set_remote_state
 30286  def _get_cloudflared_path
 30319  def start_remote_access
 30422  def restart_remote_access
 30428  def _kill_orphan_cloudflared
 30451  def stop_remote_access
 30471  def api_qrcode
 30541  def api_remote_access
 30551  def api_remote_access_toggle
 30573  def _remote_start_kwargs
 30581  def _normalize_custom_remote_url
 30609  def api_remote_access_custom
 30631  def api_remote_access_disable_custom
 30648  def api_remote_access_configure
 30676  def api_remote_access_disable_fixed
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
| `interface/script.js` | 30484 |
| `interface/style.css` | 11538 |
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
 19487  window.selectFolderFiles
 19504  updateFolderSelectionBar
 19525  window.sendFolderSelectionToSlicer
 19535  window.clearFolderSelection
 19546  window.testFolderFiles
 19547  window.testBatchSend
 19548  window.testBatchPreview
 19566  loadRepairFiles
 19587  _repairCountLabel
 19591  updateRepairHero
 19608  renderRepairFiles
 19626  scanUnanalyzedFiles
 19676  updateRepairBadge
 19684  showRepairDiff
 19729  window.repairFile
 19774  window.repairAndRegenThumb
 19823  loadConverterFiles
 19838  getConverterFilteredList
 19853  renderConverterFiles
 19885  window.toggleConverterFileSelection
 19893  updateConverterActionState
 19910  _converterFillTemplates
 19926  _converterEmbedInit
 19978  _converterEmbedPayload
 19999  _converterEmbedNote
 20011  window.convertSingleFile
 20401  checkPrinterCompatibility
 20437  displayCompatibilityIndicator
 20487  window.addPrinter
 20582  window.loadBambuddyPrinters
 20603  window.editPrinter
 20671  window.loadStats
 20790  _getRatingReasonLabels
 20802  _renderHistoryCostBadge
 20816  toggleCostEditor
 20839  saveHistoryCost
 20875  _renderHistoryRatingBlock
 20898  _resetHistoryRating
 20913  toggleFailureReasonPicker
 20927  _onFailureReasonChange
 20940  confirmFailureRating
 20950  rateHistoryEntry
 20972  _populateHistoryPlatformFilter
 20985  window.applyHistoryFilters
 20989  window.resetHistoryFilters
 21001  _historyFilterParams
 21014  _historyWeekLabel
 21025  _renderHistoryPager
 21038  window.historyGoToWeek
 21044  window.loadHistory
 21159  _refreshHistoryDay
 21168  _historyTraceChip
 21176  _historyTraceButton
 21184  window.toggleHistoryDay
 21192  _checkHistoryFileExists
 21202  window.viewHistoryFile
 21210  window.reprintHistoryFile
 21219  loadDownloadHistory
 21265  _blinkFileCard
 21285  _resolveLibraryPath
 21295  window.goToFileInLibrary
 21364  window.clearDownloadHistory
 21376  window.deleteHistoryEntry
 21390  window.clearAllHistory
 21407  loadPrinters
 21418  formatDuration
 21428  renderPrinters
 21482  _setupPrinterCardCameras
 21500  _startPrinterCardCamera
 21517  _stopPrinterCardCamera
 21530  _isResin
 21531  _printerOfflineLogoHtml
 21537  _setPrinterCardOffline
 21558  stopAllPrinterCardCameras
 21564  _costElecLabel
 21566  getPrinterIcon
 21574  _renderSpoolChips
 21601  _miniWidgetSuppressed
 21605  _applyMiniWidgetVisibility
 21617  _updateMiniPrinterWidget
 21644  window.dismissMiniPrinterWidget
 21650  window._openMiniWidgetTarget
 21660  _normalizePrintJobName
 21670  _findLibraryFileForPrintJob
 21685  _printJobThumbError
 21691  _updatePrinterCardJob
 21722  initAccountCardsCollapsible
 21751  refreshAllPrinters
 21838  _checkMaintenanceBadge
 21861  openMaintenanceModal
 22010  renderMaintenanceBrandRecommendations
 22033  onMaintenanceBrandChange
 22049  quickAddRecommendedTask
 22066  loadMaintenanceTasks
 22094  renderMaintenanceTasks
 22137  toggleEditMaintenanceTask
 22161  saveMaintenanceTaskEdit
 22185  addMaintenanceTask
 22209  resetMaintenanceTask
 22223  deleteMaintenanceTask
 22237  addManualHours
 22259  startMaintenanceDueChecker
 22265  checkMaintenanceDueGlobal
 22282  showMaintenanceAlertPopup
 22306  checkLowStockOnStartup
 22318  showLowStockToast
 22354  showLowStockListPopup
 22388  _openShopUrl
 22392  showLowStockShopPopup
 22530  openPrinterMonitor
 22554  initMonitorUI
 22616  fetchAndUpdateMonitor
 22623  updateMonitorUI
 22698  _formatPrinterFinishedAt
 22711  loadPrinterCamera
 22745  closePrinterMonitor
 22759  renderTempRow
 22768  refreshPrinterStatus
 22773  deletePrinter
 22791  window.openAddPrinterModal
 22808  _printerTypeLabel
 22813  window.discoverPrinters
 22853  window.applyDiscoveredPrinter
 22879  window.togglePrinterFields
 22928  window.manualCheckUpdate
 23263  window.showQuitConfirmation
 23310  loadAppVersion
 23336  onDiagnosticAccordToggle
 23351  refreshDebugSessionStatus
 23365  enableDebugSessionAndRestart
 23393  startDiagnosticConsolePoll
 23403  stopDiagnosticConsolePoll
 23409  pollDiagnosticConsole
 23444  _journalFolder
 23450  openJournalModal
 23456  loadJournal
 23487  undoJournalEntry
 23499  _loadDashboardHealth
 23520  openHealthAlertsPopup
 23554  _trashKindLabel
 23558  _trashLeft
 23564  _trashSub
 23573  _fetchTrashItems
 23582  _updateTrashBadge
 23588  refreshTrashBadge
 23594  showTrashedToast
 23609  _loadDashboardTrash
 23629  _trashRefreshViews
 23638  restoreTrashItem
 23654  window.restoreTrashBatch
 23656  purgeTrashItem
 23669  emptyTrash
 23682  saveTrashRetention
 23690  openTrashModal
 23696  loadTrashModal
 23725  _loadDashboardChangelog
 23745  _healthDuration
 23750  _healthRows
 23772  refreshDiagnosticHealth
 23795  _diagFileStatusLabel
 23799  renderDiagnosticFiles
 23829  scanDiagnosticFiles
 23842  repairDiagnosticFiles
 23859  copyDiagnosticHealth
 23877  cancelIntegrityCheck
 23883  cancelThumbQueue
 23895  clearDiagnosticConsole
 23901  exportDiagnosticLogs
 25860  _applyCostSpoolSelection
 25872  _applyCostPrinterSelection
 26765  _isHiddenPlatePath
 26769  projectFileThumb
 26780  window.openProjectFile3D
 26795  window.openProjectFileInSlicer
 26801  refreshProjectsViews
 26810  _pickerShowError
 26816  _pickerClearError
 26828  renderProjectsGrid
 26864  window.setProjectsFilter
 26871  loadProjects
 26891  renderProjectCard
 26925  window.openProjectFormModal
 26969  window.saveProjectForm
 27007  window.deleteProjectConfirm
 27021  window.openProjectDetailModal
 27045  _gcodeItemHtml
 27075  window.openProjectGcodeInSlicer
 27088  window.downloadProjectGcode
 27114  _projectGcodeSectionHtml
 27127  window.uploadProjectGcodes
 27148  window.openFileGcodesModal
 27170  _renderFileGcodes
 27188  window.uploadFileGcodes
 27209  window.deleteFileGcode
 27219  window.saveProjectGcodeNotes
 27227  window.deleteProjectGcode
 27236  refreshProjectDetail
 27290  _scheduleProjectDetailRefresh
 27319  window.updateProjectFileQty
 27339  window.setProjectFileNeeded
 27354  window.removeProjectFile
 27368  window.openProjectFilePicker
 27375  window.openAddToProjectModal
 27454  window.openProjectFormForFile
 27461  window.confirmAddFileToProjects
 27481  window.confirmAddFilesToProject
 27502  window.openSelectionProjectModal
 27535  window.selectionOpenNewProject
 27542  window.selectionOpenExistingProjectList
 27571  window.confirmSendSelectionToProjects
 27593  _detectMobileBrowserContext
 27608  _renderPwaBrowserHint
 27640  window.openRemoteQRModal
 27646  window.openApkQRModal
 27668  window.copyApkDownloadUrl
 27679  window.setQrFormat
 27691  _loadQrCode
 27724  window.toggleRemoteAccessEnabled
 27751  window.loadRemoteAccess
 27830  window.saveFixedRemoteAccess
 27862  window.disableFixedRemoteAccess
 27883  window.saveCustomRemoteAccess
 27916  window.disableCustomRemoteAccess
 27937  window.copyRemoteUrl
 28080  suggestBedSize
 28090  applyBedSizeSuggestion
 28117  _reportRoundRect
 28121  _reportFit
 28127  _reportLoadImage
 28135  _renderPrintReportCanvas
 28227  window.openPrintReport
 28287  _workshopStatusInfo
 28294  _workshopTileHtml
 28321  _workshopRefresh
 28343  _workshopTick
 28347  _workshopKeepAwake
 28350  window.openWorkshopMode
 28407  window.onPrinterMeterKindChange
 28420  _collectMeterConfig
 28433  _fillMeterFields
 28446  window.testPrinterMeter
 28477  _refreshMeters
 28494  _startMeterPolling
 28499  window.openEnergyModal
 28519  _renderEnergy
 28552  window.deleteEnergySession
 28561  _fmtBytes
 28562  window.openTimelapseModal
 28582  _renderTimelapseList
 28617  window.saveTimelapseInterval
 28625  window.deleteTimelapse
 28633  loadTimelapsesPage
 28662  window.openStatusLinksModal
 28731  _acctCollapsedState
 28732  _acctSaveCollapsed
 28733  _acctResetOpen
 28735  refreshAcctModelsNav
 28762  _acctDate
 28768  _acctCard
 28796  loadAcctModels
 28842  _acctDestPopup
 28919  _acctDownloadUrls
 28981  runAcctDiagnostic
 29005  loadPrintablesAccount
 29017  savePrintablesAccount
 29030  disconnectPrintables
 29040  exportSpoolTag
 29053  _ofdLoadStatus
 29077  _ofdSearch
 29103  _ofdAdd
 29118  _ofdRefresh
 29130  _ofdImportFile
 29145  _optPick
 29164  _optImport
 29179  _ofdTab
 29190  openFilamentCatalogModal
 29378  _fetchPrintedFiles
 29384  _printedBaseName
 29385  _printedBadges
 29392  _printedWhen
 29397  removePrintedFile
 29413  loadPrintedPage
 29420  renderPrintedPage
 29464  _loadDashboardPrinted
 29555  runMerge3mf
 29631  _refreshLicenseBadge
 29645  _initLicenseBadge
 29742  _getUsageProfile
 29743  applyUsageProfile
 29927  window.StellioServerSlice
 30073  window.StellioExt
 30425  _collapseAllSections
 30465  _slicerFillTemplates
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
| `de.json` | 4422 |
| `en.json` | 4422 |
| `es.json` | 4422 |
| `fr.json` | 4422 |
| `it.json` | 4422 |
| `ja.json` | 4422 |
| `pt.json` | 4422 |
| `zh.json` | 4422 |

## 8. Autres dossiers

| Dossier | Contenu | Fichiers |
|---|---|---|
| `tests/` | tests Pytest (API, navigateur avec Playwright) et vérifications du relais en Node (`*.mjs`) | 155 |
| `tools/` | outils de maintenance (génération de cartes, signature de plugins, notes de version, démarrage à blanc) | 452 |
| `sdk/` | SDK Python et JavaScript de l'API publique | 15 |
| `browser-extension/` | extension « Envoyer vers Stellio » (Chrome, Edge, Firefox) | 9 |
| `relay/` | relais Cloudflare Worker des signalements (issues GitHub) et nettoyage des pièces jointes | 5 |
| `apk-src/` | application Android compagnon (Java) | 22 |
| `packaging/` | lanceur et fichiers de construction des installateurs | 3 |
| `docs/` | documentation (architecture, sécurité, API, plugins, confidentialité, traductions du README) | 265 |
| `.github/` | workflows de construction, de signature et de publication | 14 |

Tests : 144 fichiers `tests/test_*.py`. Instantané des routes : `docs/routes.json` (`python tests/route_contract.py --update` après un ajout de route).
