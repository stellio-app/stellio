# CODEMAP — Stellio v1.5.2

Carte de navigation du code, **générée** par `tools/gen_codemap.py` (numéros de ligne exacts pour cette version). Ne pas la modifier à la main : relancer le script. L'ancienne carte rédigée à la main (jusqu'à la 1.0.7, numéros de ligne périmés) est conservée dans `docs/CODEMAP-historique.md`.

## 1. Vue d'ensemble

| Élément | Fichier | Lignes |
|---|---|---|
| Serveur Flask (routes, base SQLite, services) | `main.py` | 32125 |
| Interface (une seule page) | `interface/index.html` | 6121 |
| Logique de l'interface | `interface/script.js` | 30524 |
| Styles | `interface/style.css` | 11639 |

- Version : `CURRENT_VERSION = "1.5.2"` (`main.py` l.2276).
- Pas de framework front : les pages sont des `<div class="page" id="page-*">` affichées/masquées, les fenêtres ont l'id `modal-*`.
- Toutes les chaînes de l'interface passent par l'i18n (`languages/*.json`, `data-i18n` / `I18N.t`).

## 2. `main.py` — routes

| Ligne | Méthodes | Chemin | Fonction |
|---|---|---|---|
| 6352 | POST | `/api/csp-report` | `api_csp_report` |
| 9836 | POST | `/api/files/analyze` | `api_analyze_file` |
| 9928 | GET | `/` | `index` |
| 9928 | GET | `/index.html` | `index` |
| 9933 | GET | `/script.js` | `ui_script` |
| 9938 | GET | `/paged.js` | `ui_paged_script` |
| 9943 | GET | `/v113.js` | `ui_v113_script` |
| 9949 | GET | `/planning.js` | `ui_planning_script` |
| 9956 | GET | `/suite.js` | `suite_js` |
| 9961 | GET | `/assistant.js` | `ui_assistant_script` |
| 9966 | GET | `/api_tokens.js` | `ui_api_tokens_script` |
| 9971 | GET | `/loginlog.js` | `ui_loginlog_script` |
| 9976 | GET | `/trace.js` | `ui_trace_script` |
| 9980 | GET | `/management.js` | `ui_management_script` |
| 9984 | GET | `/filament_tags.js` | `ui_filament_tags_script` |
| 9989 | GET | `/style.css` | `ui_style` |
| 9994 | GET | `/sw.js` | `ui_service_worker` |
| 10054 | GET | `/api/auth/first-launch` | `api_first_launch` |
| 10143 | POST | `/api/auth/register` | `api_register` |
| 10199 | POST | `/api/auth/login` | `api_login` |
| 10248 | POST | `/api/auth/logout` | `api_logout` |
| 10264 | GET | `/api/auth/me` | `api_me` |
| 10284 | POST | `/api/auth/first-login` | `api_first_login` |
| 10322 | GET | `/api/auth/accounts` | `api_accounts_list` |
| 10338 | POST | `/api/auth/accounts` | `api_accounts_create` |
| 10375 | GET | `/api/auth/guests` | `api_guests_list` |
| 10390 | POST | `/api/auth/guests` | `api_guests_create` |
| 10414 | PUT | `/api/auth/guests/<int:guest_id>` | `api_guests_update` |
| 10435 | DELETE | `/api/auth/guests/<int:guest_id>` | `api_guests_delete` |
| 10451 | GET | `/api/auth/security-question` | `api_get_security_question` |
| 10501 | POST | `/api/auth/recovery-code/regenerate` | `api_regenerate_recovery_code` |
| 10521 | POST | `/api/auth/reset-with-recovery` | `api_reset_with_recovery` |
| 10568 | GET | `/api/app-config` | `api_app_config` |
| 10578 | GET | `/api/sources` | `api_get_sources` |
| 10657 | GET | `/api/sources/status` | `api_sources_status` |
| 10711 | GET | `/api/sources/suggestions` | `api_source_suggestions` |
| 10763 | POST | `/api/sources` | `api_add_source` |
| 10811 | POST | `/api/sources/drop` | `api_add_sources_from_drop` |
| 10886 | POST | `/api/files/upload-drop` | `api_upload_dropped_files` |
| 10966 | PUT | `/api/sources/<int:source_id>` | `api_update_source` |
| 11019 | DELETE | `/api/sources/<int:source_id>` | `api_delete_source` |
| 11093 | GET | `/api/accounts` | `api_get_accounts` |
| 11111 | GET | `/api/accounts/<platform>` | `api_get_account` |
| 11134 | GET | `/api/accounts/<platform>/key` | `api_get_account_key` |
| 11158 | POST | `/api/accounts/thingiverse/validate` | `validate_thingiverse_account` |
| 11245 | POST | `/api/accounts` | `api_save_account` |
| 11423 | POST | `/api/accounts/nexprint/browser-login` | `api_nexprint_browser_login` |
| 11506 | GET | `/api/accounts/nexprint/browser-login/status` | `api_nexprint_browser_login_status` |
| 11678 | POST | `/api/accounts/<platform>/browser-login` | `api_platform_browser_login` |
| 11785 | GET | `/api/accounts/<platform>/browser-login/status` | `api_platform_browser_login_status` |
| 11794 | POST | `/api/accounts/printables` | `api_save_printables_account` |
| 11818 | DELETE | `/api/accounts/<platform>` | `api_delete_account` |
| 11892 | GET | `/api/file/mesh` | `api_file_mesh` |
| 12031 | GET | `/api/file/plate-count` | `api_file_plate_count` |
| 12268 | POST | `/api/files/split-plates` | `api_split_plates` |
| 12347 | GET | `/api/files/split-plates/<job_id>` | `api_split_plates_status` |
| 12358 | POST | `/api/files/split-plates/<job_id>/cancel` | `api_split_plates_cancel` |
| 12516 | POST | `/api/ui/activity` | `api_ui_activity` |
| 12525 | GET | `/api/thumb` | `api_get_thumb` |
| 12700 | GET | `/api/thumb/failures` | `api_thumb_failures` |
| 12712 | POST | `/api/thumb/check` | `api_check_thumb` |
| 12855 | GET | `/api/journal` | `api_journal_list` |
| 12885 | POST | `/api/journal/undo` | `api_journal_undo` |
| 12928 | POST | `/api/thumb/cancel` | `api_thumb_cancel` |
| 12954 | GET | `/api/thumb/progress` | `api_thumb_progress` |
| 12993 | POST | `/api/thumb/pause` | `api_thumb_pause` |
| 13004 | GET | `/api/thumb/summary` | `api_thumb_summary` |
| 13014 | POST | `/api/thumb/generate-now` | `api_generate_thumb_now` |
| 13053 | POST | `/api/thumb/regen-batch` | `api_regen_thumb_batch` |
| 13094 | POST | `/api/analysis/run` | `api_analysis_run` |
| 13102 | POST | `/api/files/analyze-now` | `api_analyze_now` |
| 13114 | GET | `/api/tags` | `api_get_tags` |
| 13126 | POST | `/api/tags` | `api_create_tag` |
| 13150 | PUT | `/api/tags/<int:tag_id>` | `api_update_tag` |
| 13175 | DELETE | `/api/tags/<int:tag_id>` | `api_delete_tag` |
| 13193 | POST | `/api/tags/restore` | `api_restore_tag` |
| 13218 | POST | `/api/files/tags` | `api_assign_tags` |
| 13246 | POST | `/api/files/tags/bulk-add` | `api_assign_tags_bulk_add` |
| 14001 | GET | `/api/files/print-columns` | `api_file_print_columns` |
| 14123 | GET | `/api/files/summary` | `api_files_summary` |
| 14152 | POST | `/api/files/lookup` | `api_files_lookup` |
| 14184 | GET | `/api/files` | `api_get_files` |
| 14388 | GET | `/api/files/changes` | `api_check_changes` |
| 14428 | POST | `/api/files/invalidate-cache` | `api_invalidate_cache_route` |
| 14434 | GET | `/api/scan/status` | `api_scan_status` |
| 14440 | GET | `/api/scan/delta` | `scan_delta` |
| 14462 | POST | `/api/files/share` | `api_create_share_link` |
| 14498 | GET | `/api/slicer-fetch/<token>/<path:fname>` | `slicer_fetch_file` |
| 14530 | GET | `/share/<token>` | `download_shared_file` |
| 14577 | GET | `/api/peer/handshake` | `api_peer_handshake` |
| 14617 | POST | `/api/peer/receive-file` | `api_peer_receive_file` |
| 14960 | POST | `/api/files/open-with` | `api_open_file_with` |
| 14999 | GET | `/api/files/exists` | `api_file_exists` |
| 15057 | POST | `/api/files/restore-batch` | `api_restore_trash_batch` |
| 15138 | POST | `/api/files/rename` | `api_rename_file` |
| 15207 | GET | `/api/files/duplicates` | `api_find_duplicates` |
| 15321 | GET | `/api/files/duplicates/similar` | `api_find_similar_duplicates` |
| 15418 | GET | `/api/stats` | `api_get_stats` |
| 15560 | GET | `/api/print-history` | `api_get_print_history` |
| 15665 | DELETE | `/api/print-history/<int:entry_id>` | `api_delete_print_history` |
| 15683 | DELETE | `/api/print-history/clear` | `api_clear_print_history` |
| 15723 | POST | `/api/print-history/manual` | `api_manual_print_history` |
| 15823 | GET | `/api/printed-files` | `api_printed_files` |
| 15847 | DELETE | `/api/print-history/by-file` | `api_print_history_delete_by_file` |
| 15912 | POST | `/api/print-history/sent` | `api_print_history_mark_sent` |
| 15941 | GET | `/api/print-history/by-file` | `api_print_history_by_file` |
| 15973 | POST | `/api/print-history/<int:entry_id>/rate` | `api_rate_print_history` |
| 16014 | POST | `/api/print-history/<int:entry_id>/cost` | `api_set_print_history_cost` |
| 16058 | GET | `/api/print-photos` | `api_get_print_photos` |
| 16088 | POST | `/api/print-photos` | `api_add_print_photo` |
| 16140 | GET | `/api/print-photos/<int:photo_id>/image` | `api_get_print_photo_image` |
| 16159 | PATCH | `/api/print-photos/<int:photo_id>` | `api_update_print_photo` |
| 16177 | DELETE | `/api/print-photos/<int:photo_id>` | `api_delete_print_photo` |
| 16198 | POST | `/api/browse-folder` | `api_browse_folder` |
| 16220 | POST | `/api/files/move` | `api_move_file` |
| 16314 | POST | `/api/files/decompress` | `api_decompress_archive` |
| 16379 | POST | `/api/archive/extract-entry` | `api_archive_extract_entry` |
| 16418 | POST | `/api/files/cleanup-archive` | `api_cleanup_archive` |
| 17414 | POST | `/api/slicer/pre-slice-estimate` | `api_request_slice_estimate` |
| 17459 | GET | `/api/slicer/pre-slice-estimate` | `api_get_slice_estimate` |
| 17858 | GET | `/api/slicer/process-profiles` | `api_slicer_process_profiles` |
| 17913 | POST | `/api/slicer/send` | `api_send_to_slicer` |
| 18141 | POST | `/api/slicer/send-batch` | `api_slicer_send_batch` |
| 18256 | POST | `/api/picker/folder` | `api_pick_folder` |
| 18276 | POST | `/api/picker/file` | `api_pick_file` |
| 18301 | POST | `/api/test-connection` | `api_test_connection` |
| 18399 | POST | `/api/download/create-folder` | `api_create_download_folder` |
| 18561 | GET | `/api/download/progress/<int:download_id>` | `api_download_progress` |
| 18576 | POST | `/api/download/cancel/<int:download_id>` | `api_download_cancel` |
| 19116 | POST | `/api/accounts/makerworld/login` | `makerworld_login_step1` |
| 19149 | POST | `/api/accounts/makerworld/verify` | `makerworld_login_step2` |
| 19178 | DELETE | `/api/accounts/makerworld/disconnect` | `makerworld_disconnect` |
| 19714 | POST | `/api/download/preview` | `api_download_preview` |
| 19759 | POST | `/api/download` | `api_download_file` |
| 20513 | GET | `/api/download-history` | `api_get_download_history` |
| 20532 | DELETE | `/api/download-history/clear` | `api_clear_download_history` |
| 20548 | GET | `/api/file/data` | `api_get_file_data` |
| 20604 | GET | `/api/model-notes` | `api_model_notes_get` |
| 20619 | PUT | `/api/model-notes` | `api_model_notes_put` |
| 20644 | GET | `/api/favorites` | `api_get_favorites` |
| 20664 | POST | `/api/favorites` | `api_toggle_favorite` |
| 20702 | GET | `/api/print-queue` | `api_get_print_queue` |
| 20720 | POST | `/api/print-queue` | `api_add_to_print_queue` |
| 20755 | DELETE | `/api/print-queue` | `api_remove_from_print_queue` |
| 20778 | POST | `/api/print-queue/reorder` | `api_reorder_print_queue` |
| 20802 | POST | `/api/presence/heartbeat` | `api_presence_heartbeat` |
| 20828 | GET | `/api/presence/active` | `api_presence_active` |
| 20856 | GET | `/api/notifications` | `api_get_notifications` |
| 21084 | POST | `/api/notifications` | `api_create_notification` |
| 21126 | POST | `/api/notifications/<int:notif_id>/read` | `api_mark_notification_read` |
| 21192 | GET | `/api/notifications/all` | `api_notifications_all` |
| 21225 | POST | `/api/notifications/clear-read` | `api_notifications_clear_read` |
| 21237 | POST | `/api/notifications/read-all` | `api_mark_all_notifications_read` |
| 21256 | DELETE | `/api/notifications/<int:notif_id>` | `api_delete_notification` |
| 21285 | GET | `/api/projects` | `api_get_projects` |
| 21327 | POST | `/api/projects` | `api_create_project` |
| 21360 | GET | `/api/projects/<int:project_id>` | `api_get_project` |
| 21406 | PUT | `/api/projects/<int:project_id>` | `api_update_project` |
| 21437 | DELETE | `/api/projects/<int:project_id>` | `api_delete_project` |
| 21473 | POST | `/api/projects/restore` | `api_restore_project` |
| 21506 | POST | `/api/projects/<int:project_id>/files` | `api_add_project_files` |
| 21540 | PUT | `/api/projects/<int:project_id>/files` | `api_update_project_file` |
| 22139 | GET | `/api/feedback/config` | `api_feedback_config` |
| 22150 | GET | `/api/system/modules` | `api_system_modules` |
| 22437 | GET | `/api/diagnostic/health` | `api_diagnostic_health` |
| 22460 | GET,PUT,DELETE | `/api/work/draft/<kind>` | `api_work_draft` |
| 22509 | GET | `/api/diagnostic/files` | `api_diagnostic_files` |
| 22535 | POST | `/api/diagnostic/files/repair` | `api_diagnostic_files_repair` |
| 22560 | GET | `/api/logs/export` | `api_export_logs` |
| 22572 | POST | `/api/logs/export-native` | `api_export_logs_native` |
| 22605 | GET | `/api/logs/tail` | `api_logs_tail` |
| 22645 | GET | `/api/debug/session` | `api_debug_session_status` |
| 22651 | POST | `/api/debug/enable` | `api_debug_session_enable` |
| 22664 | GET | `/api/settings` | `api_get_settings` |
| 22701 | POST | `/api/settings/undo` | `api_undo_settings` |
| 22715 | POST | `/api/settings` | `api_save_settings` |
| 22854 | GET | `/api/suggestions` | `api_get_suggestions` |
| 22915 | GET | `/api/onboarding/status` | `api_onboarding_status` |
| 22949 | POST | `/api/onboarding/dismiss` | `api_onboarding_dismiss` |
| 22962 | GET | `/api/changelog/latest` | `api_changelog_latest` |
| 22988 | GET | `/api/changelog/recent` | `api_changelog_recent` |
| 23009 | POST | `/api/changelog/seen` | `api_changelog_seen` |
| 23966 | GET | `/api/update/check` | `api_check_update` |
| 23990 | GET | `/api/update/version` | `api_get_version` |
| 23999 | POST | `/api/update/download` | `api_download_update` |
| 24052 | POST | `/api/update/install` | `api_install_update` |
| 24081 | GET | `/api/update/last-failure` | `api_update_last_failure` |
| 24090 | POST | `/api/update/last-failure/dismiss` | `api_update_last_failure_dismiss` |
| 24097 | GET | `/api/printers` | `api_get_printers` |
| 24137 | POST | `/api/printers` | `api_add_printer` |
| 24199 | GET | `/api/printers/discover` | `api_discover_printers` |
| 24262 | GET | `/api/printers/<int:pid>/job-thumb` | `api_printer_job_thumb` |
| 24290 | GET | `/api/printers/<int:pid>/status` | `api_printer_status` |
| 24345 | POST | `/api/printers/<int:pid>/upload` | `api_printer_upload` |
| 24376 | PUT | `/api/printers/<int:pid>/brand` | `api_printer_set_brand` |
| 24400 | PUT | `/api/printers/<int:pid>/power` | `api_printer_set_power` |
| 24429 | GET | `/api/printers/<int:pid>/camera/stream` | `api_printer_camera_stream` |
| 24474 | PUT | `/api/printers/<int:pid>` | `api_edit_printer` |
| 24561 | DELETE | `/api/printers/<int:pid>` | `api_delete_printer` |
| 24683 | POST | `/api/bambuddy/printers` | `api_bambuddy_printers` |
| 24716 | GET | `/api/printers/<int:pid>/camera/bambuddy` | `api_printer_camera_bambuddy` |
| 25119 | GET | `/api/printers/<int:pid>/camera` | `api_printer_camera` |
| 25187 | GET | `/api/printers/<int:pid>/maintenance` | `api_printer_maintenance_list` |
| 25244 | POST | `/api/printers/<int:pid>/maintenance` | `api_printer_maintenance_create` |
| 25283 | POST | `/api/printers/maintenance/<int:task_id>/reset` | `api_printer_maintenance_reset` |
| 25323 | PUT | `/api/printers/maintenance/<int:task_id>` | `api_printer_maintenance_update` |
| 25362 | DELETE | `/api/printers/maintenance/<int:task_id>` | `api_printer_maintenance_delete` |
| 25380 | POST | `/api/printers/<int:pid>/hours/add` | `api_printer_add_hours` |
| 25406 | GET | `/api/printers/maintenance/due` | `api_printer_maintenance_due` |
| 25663 | POST | `/api/app/quit` | `api_quit_app` |
| 25699 | POST | `/api/app/save-cache` | `api_save_cache` |
| 25935 | POST | `/api/sos-print/gcode/analyze` | `api_sos_print_gcode_analyze` |
| 25973 | POST | `/api/ollama/sos-print/questions` | `api_ollama_sos_print_questions` |
| 26089 | POST | `/api/ollama/sos-print/next-question` | `api_ollama_sos_print_next_question` |
| 26342 | POST | `/api/ollama/sos-print` | `api_ollama_sos_print` |
| 26609 | GET | `/api/sos-print/conversations` | `api_sos_print_conversations_list` |
| 26632 | GET | `/api/sos-print/conversations/<int:conv_id>` | `api_sos_print_conversation_get` |
| 26641 | DELETE | `/api/sos-print/conversations/<int:conv_id>` | `api_sos_print_conversation_delete` |
| 26669 | GET | `/api/sos-print/conversations/photo/<path:filename>` | `api_sos_print_conversation_photo` |
| 26691 | POST | `/api/sos-print/conversations/<int:conv_id>/photo` | `api_sos_print_conversation_add_photo` |
| 26716 | POST | `/api/sos-print/conversations/<int:conv_id>/resolve` | `api_sos_print_conversation_resolve` |
| 26748 | POST | `/api/sos-print/conversations/<int:conv_id>/reopen` | `api_sos_print_conversation_reopen` |
| 26758 | POST | `/api/ollama/semantic-search` | `api_ollama_semantic_search` |
| 27086 | POST | `/api/ollama/recommend-profile` | `api_ollama_recommend_profile` |
| 27337 | POST | `/api/nesting/arrange` | `api_nesting_arrange` |
| 27440 | POST | `/api/ollama/recommend-profile-batch` | `api_ollama_recommend_profile_batch` |
| 27615 | GET | `/api/ai/restock-check` | `api_ai_restock_check` |
| 27803 | GET | `/api/eco/estimate` | `api_eco_estimate` |
| 27969 | POST | `/api/accounts/tigertag/login` | `tigertag_password_login` |
| 28178 | POST | `/api/accounts/tigertag/auto-detect-studio` | `tigertag_auto_detect_studio` |
| 28260 | GET | `/api/filament/spools` | `api_filament_spools` |
| 28394 | GET | `/api/links` | `api_links` |
| 28537 | GET | `/api/filament/buy-links` | `api_filament_buy_links` |
| 28675 | GET | `/api/reports/monthly` | `api_report_monthly` |
| 28694 | GET | `/api/reports/period` | `api_report_period` |
| 28802 | POST | `/api/reports/export` | `api_report_export` |
| 28815 | POST | `/api/reports/export-native` | `api_report_export_native` |
| 28849 | GET | `/api/filament/spool-report` | `api_spool_report` |
| 29169 | POST | `/api/model-updates/check` | `api_model_updates_check` |
| 29183 | GET | `/api/model-updates` | `api_model_updates_list` |
| 29210 | POST | `/api/model-updates/<int:item_id>/dismiss` | `api_model_updates_dismiss` |
| 29836 | GET | `/api/filament/shop-availability` | `api_filament_shop_availability` |
| 29850 | GET | `/api/filament/low-stock` | `api_filament_low_stock` |
| 30014 | GET | `/api/filament/restock` | `api_filament_restock` |
| 30083 | POST | `/api/filament/restock/flag` | `api_filament_restock_flag` |
| 30110 | POST | `/api/filament/restock/snooze` | `api_filament_restock_snooze` |
| 30209 | POST | `/api/files/pre-print-check` | `api_pre_print_check` |
| 30302 | GET | `/api/filament/compatibility` | `api_filament_compatibility` |
| 30384 | GET | `/api/filament/printable-files` | `api_filament_printable_files` |
| 30434 | GET | `/api/filament/printable-now` | `api_filament_printable_now` |
| 30507 | GET | `/api/filament/tigertag` | `api_list_tigertag_spools` |
| 30714 | POST | `/api/filament/manual/import/preview` | `api_manual_spools_import_preview` |
| 30736 | POST | `/api/filament/manual/import` | `api_manual_spools_import` |
| 30853 | GET | `/api/slicers/installed` | `api_slicers_installed` |
| 30867 | GET | `/api/slicers/discover` | `api_slicers_discover` |
| 30901 | POST | `/api/slicers/discover/decline` | `api_slicers_discover_decline` |
| 30909 | GET | `/manifest.json` | `pwa_manifest` |
| 30944 | GET | `/api/network-info` | `api_network_info` |
| 30957 | GET | `/api/ping` | `api_ping` |
| 31180 | GET | `/api/qrcode` | `api_qrcode` |
| 31250 | GET | `/api/remote-access` | `api_remote_access` |
| 31260 | POST | `/api/remote-access/toggle` | `api_remote_access_toggle` |
| 31318 | POST | `/api/remote-access/custom` | `api_remote_access_custom` |
| 31340 | POST | `/api/remote-access/disable-custom` | `api_remote_access_disable_custom` |
| 31357 | POST | `/api/remote-access/configure` | `api_remote_access_configure` |
| 31385 | POST | `/api/remote-access/disable-fixed` | `api_remote_access_disable_fixed` |

## 3. `main.py` — fonctions et classes de premier niveau

```
    12  def _wait_for_previous_instance
    73  def _portable_data_dir
    87  def _early_extra_libs_dir
   108  def _early_splash_wanted
   120  def _early_splash_version
   130  def _early_splash_texts
   160  def _early_splash_theme
   176  def _early_splash_run
   252  class _EarlySplash
   274  def _early_splash_status
   342  def _find_owning_packages
   354  def _deep_check_module
   372  def _auto_install_missing_modules
   473  def _frozen_install_wheel
   519  def _frozen_http_json
   527  def _frozen_http_bytes
   546  def _frozen_supported_tags
   562  def _frozen_pick_wheel
   587  def _frozen_dist_importable
   599  def _frozen_extract_wheel
   626  def _frozen_install_pure_sdist
   670  def _frozen_resolve_dist
   743  def _frozen_repair_one
   770  def _ensure_optional_module
   790  def _early_app_version
   801  def _frozen_repair_modules
   876  def _module_check_key
   915  def _module_check_stamp_valid
   935  def _module_check_stamp_write
   950  def _run_startup_module_check
   997  class _LazyImport
  1092  def _user_is_active
  1104  def _queue_thumb_task
  1120  def _release_thumb_inflight
  1125  def _is_ignored_recently
  1134  def _load_repair_ignored
  1143  def _save_repair_ignored
  1152  def mark_repair_attempted
  1161  def _release_persistent_renderer
  1171  def _effective_cpu_count
  1197  def _smb_host_of
  1206  def _smb_register_for_path
  1231  def _smb_register_all_sources
  1244  def _smb_host_is_paused
  1248  def _smb_host_mark_down
  1261  def _machine_is_modest
  1272  def _rss_cap_bytes
  1282  def _process_rss
  1293  def _trim_memory
  1317  def _trim_memory_if_needed
  1326  def _low_memory
  1352  def _thumb_resources_line
  1369  def _machine_saturated
  1377  def _thumb_floor_workers
  1381  def _thumb_allowed_workers
  1426  def _thumb_session_note_start
  1439  def _thumb_session_note_result
  1447  def _thumb_session_maybe_finish
  1463  def get_thumb_timeout
  1476  def _wv_dialog
  1482  def _wv_save_dialog
  1499  def _webview2_runtime_version
  1570  def _find_chromium_app_browser
  1585  def _open_app_window_fallback
  1606  def _tell_window_fallback
  1629  def _start_tray_icon
  1779  def _lower_thread_priority
  1801  def _prevent_system_sleep
  1841  def _lan_access_enabled
  1857  def _server_bind_host
  1866  def get_base_path
  1869  def get_data_path
  1884  def _detect_server_edition
  1901  def _port_is_free
  1913  def _port_held_by_stellio
  1923  def _resolve_server_port
  1948  def _local_port
  2004  def _trash_retention_seconds
  2013  def _trash_save_manifest
  2026  def _trash_load_registry
  2044  def _purge_expired_trash
  2066  def journal_log
  2089  def _journal_convert_results
  2096  def _move_file_to_trash
  2140  class _SafeConsoleHandler
  2158  def setup_logging
  2260  def _update_guard_restart
  2286  def _install_sync_fetch_zip
  2302  def _install_sync_repair_async
  2351  def _check_required_modules
  2417  def _modules_report_get
  2427  def _modules_report_background
  2442  def formatSize
  2453  def _setup_rar_tool
  2483  def _setup_ffmpeg_tool
  2532  def load_settings
  2542  def save_settings
  2553  def _get_startup_launch_command
  2564  def _get_startup_launch_args
  2575  def _macos_launch_agent_path
  2578  def _linux_autostart_desktop_path
  2581  def _read_startup_registry_command
  2595  def is_startup_enabled
  2603  def is_startup_minimized
  2617  def set_startup_enabled
  2701  def save_cache_on_exit
  2733  def _cleanup_expired_shares
  2745  def _cleanup_slicer_fetch_links
  2752  def _smb_kwargs_for_path
  2776  def encrypt_password
  2787  def _decrypt_v2
  2795  def decrypt_password
  2843  def _is_encrypted_format
  2846  def _is_legacy_encrypted
  2849  def decrypt_account_secret
  2857  def _safe_int
  2865  def migrate_account_passwords_to_random_iv
  2906  def upgrade_legacy_secrets_to_gcm
  2950  def migrate_printer_api_keys
  2972  def get_db
  2981  def _tags_for_paths
  2997  def init_db
  3386  def migrate_print_history
  3430  def migrate_printer_maintenance
  3463  def migrate_stellio_extras
  3580  def migrate_print_photos
  3594  def migrate_manual_filament_spools
  3626  def migrate_users_recovery_code
  3651  def stamp_schema_version
  3717  def _bambu_ams_trays
  3775  def _build_bambu_result_from_state
  3820  class BambuPersistentConnection
  3908  def _ensure_bambu_connection
  3928  def _stop_bambu_connection
  3935  def _generate_bambu_mjpeg_stream
  4000  def _generate_bambu_auto_stream
  4011  def _generate_bambu_rtsp_mjpeg_stream
  4065  def _elegoo_sdcp_discover
  4086  def _elegoo_cc2_serial_from_http
  4101  def _elegoo_cc2_deep_merge
  4109  def _elegoo_cc2_register_ok
  4116  def _elegoo_cc2_discover
  4135  def _hosted
  4145  def _safe_quote_pdf_filename
  4154  def _ensure_quote_columns
  4161  def _migrate_legacy_quote_logo
  4167  def _discover_usb_if_loaded
  4172  def _discover_bambu_ssdp
  4219  def _sdcp_is_resin
  4229  def _discover_photon
  4272  def _discover_elegoo_broadcast
  4345  def _discover_flashforge
  4384  def _get_all_lan_prefixes
  4403  def _scan_lan_for_printers
  4490  def _build_elegoo_sdcp_result
  4514  class ElegooSDCPConnection
  4651  def _ensure_elegoo_sdcp_connection
  4671  def _stop_elegoo_sdcp_connection
  4678  def _build_creality_result
  4713  class CrealityConnection
  4798  def _ensure_creality_connection
  4813  def _stop_creality_connection
  4820  def _build_flashforge_result
  4843  class FlashForgePersistentConnection
  4918  def _ensure_flashforge_connection
  4938  def _stop_flashforge_connection
  4955  def _klipper_gcode_meta
  4981  def _klipper_gcode_bounds
  4988  def _build_elegoo_cc2_result
  5016  class ElegooCC2Connection
  5159  def _ensure_elegoo_cc2_connection
  5184  def _fetch_klipper_spoolman_active_spool
  5220  def _stop_elegoo_cc2_connection
  5234  def _clean_external_url
  5250  def _printers_ext_reload
  5277  def _local_printer_reachable
  5292  def _pbase
  5303  def _pbase_is_external
  5307  def _extra_printer_port
  5315  class PrinterManager
  5801  def parse_printer_config
  5820  def is_first_launch
  5828  def hash_pw
  5833  def _scrypt_hex
  5836  def hash_pw_strong
  5840  def verify_pw_strong
  5861  def _is_legacy_hash
  5870  def generate_recovery_code
  5877  def normalize_answer
  5880  def hash_answer
  5883  def verify_answer
  5886  def login_required
  5904  def _block_source_files
  5922  def _session_days_from_env
  5938  def _zip_read_capped
  5947  def _request_is_https
  5961  class _AutoSecureSessionInterface
  5974  def _desktop_url
  5981  def _own_ip_addresses
  6006  def _browser_blocked_response
  6025  def _is_extension_origin
  6030  def _extension_cors_preflight
  6043  def _extension_cors_headers
  6057  def _json_field_type_error
  6073  def _reject_invalid_json_body
  6096  def _desktop_only_guard
  6120  def _desktop_only_cookie
  6127  def _csrf_protect
  6172  def _is_viewer
  6175  def _viewer_sanitize
  6184  def _viewer_guard
  6224  def _gzip_big_json
  6252  def _gzip_static_files
  6291  def _csp_strict
  6296  def _set_security_headers
  6352  def api_csp_report
  6365  def _handle_payload_too_large
  6369  def _handle_internal_error
  6379  def _step_to_trimesh
  6408  def _amf_to_trimesh
  6483  def _stl_huge_limit
  6498  class ModelTooLargeError
  6502  def _stl_is_huge
  6512  def _stl_binary_count
  6529  def _stl_looks_ascii
  6534  def _stl_is_ascii
  6547  def _stl_ascii_chunks
  6591  def _stl_iter_chunks
  6610  def stl_stream_stats
  6631  def stl_cluster_decimate
  6669  def _check_mesh_fits_in_memory
  6684  def load_model_mesh
  6723  class UnsafeArchiveError
  6726  def _assert_safe_member_path
  6743  def _assert_archive_limits
  6749  def _assert_member_sizes
  6756  def safe_extract_zip
  6764  def safe_extract_tar
  6782  def safe_extract_rar
  6792  def safe_extract_7z
  6806  def is_virtual_archive_path
  6809  def split_virtual_archive_path
  6813  def read_archive_entry_bytes
  6834  def get_cache_key
  6838  def load_file_cache
  6865  def _read_cache_json_safe
  6886  def _atomic_replace
  6904  def save_file_cache
  6932  def note_deleted_paths
  6944  def drop_recently_deleted
  6964  def invalidate_cache
  6972  def _migrate_file_cache_schema
  7044  def _backfill_multiplate_tags
  7106  def _norm_source_path
  7110  def _cache_add_downloaded_file
  7174  def _invalidate_cache_after_download
  7186  def mark_download_complete_and_refresh_thumbnail
  7204  def process_generation_queue
  7409  def _get_transformed_scene_geometries
  7429  def _concatenate_filtering_outliers
  7467  def _parse_3mf_plate_object_ids
  7499  def get_3mf_plate_count
  7508  def _plate_count_memoized
  7521  def _hex_to_rgb
  7532  def _decode_paint_state
  7566  def _read_3mf_color_context
  7613  def _read_3mf_material_groups
  7631  def _export_colored_stl
  7655  def _fast_parse_mesh_block
  7718  def _resolve_3mf_plate_mesh
  8055  def load_3mf_mesh
  8197  def _build_multiplate_overview_mesh
  8262  def create_fallback_thumbnail
  8300  def _draw_fallback_cube
  8315  def _thumb_base_rgb
  8326  def _clean_preview_background
  8360  def _prusa_mono_filament_rgb
  8380  def _extract_3mf_embedded_preview
  8430  def _extract_3mf_plate_montage
  8497  def _consume_thumb_timeout
  8506  def _live_thumb_ghosts
  8513  def _render_cancelled
  8518  def _wait_for_thumb_ghosts
  8542  def _thumb_sig
  8550  def _thumb_json_load
  8559  def _thumb_json_save
  8569  def _thumb_crash_init
  8589  def _thumb_crashed_before
  8598  def _thumb_inflight_mark
  8613  def _thumb_isolate_all_default
  8628  def _thumb_ui_gate_open
  8632  def _thumb_ui_gate_open_later
  8644  def _thumb_ui_gate_wait
  8649  def _thumb_worker_cmd
  8655  def _thumb_crash_record
  8663  def _render_thumb_isolated
  8712  def generate_thumbnail_pyrender
  8792  def _thumb_tmp_path
  8802  def _thumb_tmp_dir
  8813  def _sweep_thumb_tmp
  8836  def _thumb_tmp_space_ok
  8845  def _generate_thumbnail_pyrender_impl
  9130  def _raster_zbuffer
  9201  def _generate_thumbnail_raster
  9308  def _mesh_open_edge_count
  9335  def mesh_really_needs_repair
  9354  def _analysis_hash
  9358  def _analysis_stat
  9366  def analysis_db_get
  9387  def analysis_db_put
  9407  def analyze_3d_file_stored
  9422  def analysis_background_worker
  9485  def thumb_render_migration_worker
  9596  def _record_integrity_hint
  9612  def _take_integrity_hint
  9621  def _analyze_huge_stl
  9642  def _unc_host_unavailable
  9656  def _smb_kwargs_for_any_path
  9674  def analyze_3d_file
  9743  def _flush_analysis_pending
  9767  def _queue_analysis_for_cache
  9788  def get_cached_3d_analysis
  9836  def api_analyze_file
  9920  def _ui_file
  9928  def index
  9933  def ui_script
  9938  def ui_paged_script
  9943  def ui_v113_script
  9949  def ui_planning_script
  9956  def suite_js
  9961  def ui_assistant_script
  9966  def ui_api_tokens_script
  9971  def ui_loginlog_script
  9976  def ui_trace_script
  9980  def ui_management_script
  9984  def ui_filament_tags_script
  9989  def ui_style
  9994  def ui_service_worker
 10005  def _macos_ui_lang
 10017  def _system_ui_lang
 10054  def api_first_launch
 10068  def _trusted_proxy_nets
 10081  def _client_ip
 10097  def _rate_keys
 10102  def _check_rate_limit
 10115  def _record_failed_attempt
 10120  def _check_ip_rate_limit
 10133  def _record_ip_failure
 10137  def _clear_attempts
 10143  def api_register
 10199  def api_login
 10248  def api_logout
 10254  def _accounts_count
 10264  def api_me
 10274  def _first_login_guard
 10284  def api_first_login
 10308  def _first_account_id
 10313  def _is_account_owner
 10322  def api_accounts_list
 10338  def api_accounts_create
 10375  def api_guests_list
 10390  def api_guests_create
 10414  def api_guests_update
 10435  def api_guests_delete
 10451  def api_get_security_question
 10486  def _decoy_custom_question
 10492  def _decoy_security_question_key
 10501  def api_regenerate_recovery_code
 10521  def api_reset_with_recovery
 10568  def api_app_config
 10578  def api_get_sources
 10594  def _network_up
 10618  def _smb_host_reachable
 10630  def _check_one_source_available
 10657  def api_sources_status
 10692  def _count_3d_files
 10711  def api_source_suggestions
 10763  def api_add_source
 10811  def api_add_sources_from_drop
 10886  def api_upload_dropped_files
 10966  def api_update_source
 11019  def api_delete_source
 11093  def api_get_accounts
 11111  def api_get_account
 11134  def api_get_account_key
 11158  def validate_thingiverse_account
 11245  def api_save_account
 11316  def _nexprint_save_token
 11331  def _nexprint_save_credentials
 11347  def _nexprint_load_credentials
 11365  def _nexprint_autofill_js
 11405  def _nexprint_cookie_from_window
 11423  def api_nexprint_browser_login
 11506  def api_nexprint_browser_login_status
 11534  def _host_matches
 11539  def _clean_cookie_header
 11546  def _bl_save_token
 11561  def _bl_save_credentials
 11576  def _bl_load_credentials
 11593  def _bl_autofill_js
 11646  def _bl_scan_jwt
 11656  def _bl_cookies_from_window
 11678  def api_platform_browser_login
 11785  def api_platform_browser_login_status
 11794  def api_save_printables_account
 11818  def api_delete_account
 11833  def _viewer_cache_file
 11846  def _viewer_cache_store
 11878  def _viewer_build_3mf
 11892  def api_file_mesh
 12031  def api_file_plate_count
 12066  def _unique_file_path
 12076  def _rewrite_3mf_model_settings
 12117  def _rewrite_3mf_build_items
 12137  def _rewrite_3mf_xml_parts
 12164  def _split_3mf_plate_to_3mf
 12205  def _split_3mf_plate_to_stl
 12217  class _JobCancelled
 12224  def _purge_split_jobs
 12232  def _run_split_plates
 12268  def api_split_plates
 12347  def api_split_plates_status
 12358  def api_split_plates_cancel
 12372  def _is_hidden_plate_path
 12376  def _thumb_base_path
 12381  def _has_thumb_on_disk
 12386  def _write_thumb_from_3mf_preview
 12406  def _hide_dir_on_windows
 12415  def _rescan_sources_in_background
 12436  def _expand_multiplate_3mf_for_project
 12495  def _expand_project_file_items
 12516  def api_ui_activity
 12525  def api_get_thumb
 12554  def update_cache_thumb_status
 12574  def _schedule_trailing_thumb_flush
 12586  def _run_trailing_thumb_flush
 12596  def flush_pending_thumb_updates
 12633  def pregenerate_thumbnails_on_startup
 12700  def api_thumb_failures
 12712  def api_check_thumb
 12755  def reconcile_thumbnails_with_disk
 12840  def _journal_entry_can_undo
 12855  def api_journal_list
 12885  def api_journal_undo
 12928  def api_thumb_cancel
 12954  def api_thumb_progress
 12993  def api_thumb_pause
 13004  def api_thumb_summary
 13014  def api_generate_thumb_now
 13053  def api_regen_thumb_batch
 13094  def api_analysis_run
 13102  def api_analyze_now
 13114  def api_get_tags
 13126  def api_create_tag
 13150  def api_update_tag
 13175  def api_delete_tag
 13193  def api_restore_tag
 13218  def api_assign_tags
 13246  def api_assign_tags_bulk_add
 13276  def extract_archive_to_disk
 13348  def scan_local_folder
 13411  def scan_smb_folder_recursive
 13499  def _get_or_create_tag
 13513  def _auto_tag_new_files
 13565  def _source_allowed_exts
 13582  def _filter_files_for_source
 13589  def _drop_disabled_type_files
 13611  def _do_background_scan
 13836  def _auto_scan_scheduler
 13870  def _md5_path
 13880  def _cache_listing_shared
 13906  def _read_cache_for_listing
 13920  def _fold
 13925  def _dir_of
 13937  def _listing_sort_spec
 13943  def _listing_sorted
 13957  def _file_print_columns
 14001  def api_file_print_columns
 14015  def _enrich_listing_page
 14064  def _listing_visible
 14069  def _is_bigprint_entry
 14076  def _listing_bp_paths
 14087  def _files_page_fast
 14123  def api_files_summary
 14152  def api_files_lookup
 14184  def api_get_files
 14388  def api_check_changes
 14428  def api_invalidate_cache_route
 14434  def api_scan_status
 14440  def scan_delta
 14462  def api_create_share_link
 14498  def slicer_fetch_file
 14530  def download_shared_file
 14547  def _get_or_create_local_peer_key
 14554  def _get_primary_user_id
 14562  def require_peer_key
 14577  def api_peer_handshake
 14589  def _peer_share_url_error
 14617  def api_peer_receive_file
 14713  class _bulk_source_scope
 14726  def _get_all_source_paths
 14755  def _norm_local
 14762  def _is_under
 14770  def _is_sensitive_local_path
 14791  def _source_root_forbidden
 14815  def _is_server_owner
 14827  def _is_path_within_sources
 14886  def _get_source_root_paths
 14899  def _cleanup_empty_parent_dirs
 14921  def _show_open_with_dialog_windows
 14960  def api_open_file_with
 14999  def api_file_exists
 15057  def api_restore_trash_batch
 15065  def api_restore_trash_batch_core
 15138  def api_rename_file
 15207  def api_find_duplicates
 15254  def _analysis_db_get_many
 15279  def _similar_signature
 15283  def _group_similar
 15302  def _geometric_signatures_match
 15321  def api_find_similar_duplicates
 15418  def api_get_stats
 15560  def api_get_print_history
 15665  def api_delete_print_history
 15683  def api_clear_print_history
 15698  def _sync_print_success_links
 15723  def api_manual_print_history
 15823  def api_printed_files
 15847  def api_print_history_delete_by_file
 15889  def _multiplate_sent_from_parts
 15912  def api_print_history_mark_sent
 15941  def api_print_history_by_file
 15973  def api_rate_print_history
 16014  def api_set_print_history_cost
 16058  def api_get_print_photos
 16088  def api_add_print_photo
 16140  def api_get_print_photo_image
 16159  def api_update_print_photo
 16177  def api_delete_print_photo
 16198  def api_browse_folder
 16220  def api_move_file
 16314  def api_decompress_archive
 16379  def api_archive_extract_entry
 16418  def api_cleanup_archive
 16433  def get_slice_temp_dir
 16447  def _export_reoriented_mesh
 16479  def _slicer_reads_cad_natively
 16487  def _prepare_model_for_slicer
 16519  def _popen_kwargs_silent
 16525  def _slicer_search_roots
 16538  def _find_exe_by_glob
 16549  def _find_exe_in_registry
 16568  def _locate_slicer
 16574  def _macos_search_roots
 16579  def _macos_bundle_executable
 16608  def _find_app_bundle
 16621  def _locate_slicer_macos
 16816  def locate_slicer_by_id
 16842  def _detect_cura
 16880  def detect_installed_slicers
 16916  def get_cached_installed_slicers
 16923  def _parse_duration_to_seconds
 16938  def _seconds_to_result
 16955  def _extract_gcode_from_gcode3mf
 16985  def _filament_length_m_to_weight_g
 16990  def _extract_weight_time_from_gcode_text
 17027  def parse_bambu_orca_gcode3mf
 17034  def parse_slic3r_derived_gcode
 17050  def parse_cura_gcode
 17061  def parse_generic_output
 17071  def _json_profile_type
 17079  def run_silent_slice
 17211  def _slice_cache_set
 17217  def process_slice_estimate_queue
 17322  def detect_platform_from_path
 17334  def _cura_launch_path
 17368  def find_slicer_by_name
 17379  def _clean_scale_pct
 17387  def _slice_estimate_key
 17395  def _attached_gcode_estimate
 17414  def api_request_slice_estimate
 17450  def _get_cached_slice_estimate_seconds
 17459  def api_get_slice_estimate
 17503  def _resolve_slicer_family
 17523  def _profile_fits_family
 17532  def _normalize_hex_colour
 17539  def _assigned_spool_for_files
 17556  def _filament_profiles_with_colour
 17604  def _load_template_3mf_cfg
 17623  def _embed_profiles_for_slicer
 17670  def _build_3mf_with_settings
 17744  def _resolve_slicer_profile_paths
 17813  def _is_resin_printer_row
 17818  def _installed_resin_slicer_value
 17831  def _slicer_for_printer
 17858  def api_slicer_process_profiles
 17889  def _launch_slicer
 17913  def api_send_to_slicer
 18141  def api_slicer_send_batch
 18256  def api_pick_folder
 18276  def api_pick_file
 18301  def api_test_connection
 18368  def _find_covering_source
 18399  def api_create_download_folder
 18561  def api_download_progress
 18576  def api_download_cancel
 18594  def printables_get_model_files
 18632  def printables_get_download_link
 18682  class NexprintError
 18688  def _nexprint_clean_token
 18698  def _nexprint_json
 18722  def _nexprint_auth_strategies
 18732  def nexprint_get_model_files
 18886  def makerworld_get_model_files
 19097  def _makerworld_save_token
 19116  def makerworld_login_step1
 19149  def makerworld_login_step2
 19178  def makerworld_disconnect
 19196  class ModelPageError
 19202  def _is_public_http_url
 19220  def model_page_get_files
 19283  def _cookie_header_to_dict
 19292  def crealitycloud_get_model_files
 19364  def snapmaker_get_model_files
 19435  def _download_model_page_platform
 19541  def _makerworld_token_for_user
 19553  def _makerworld_url_parts
 19568  def _dl_tag
 19576  def _dl_select
 19581  def _dl_target_dir
 19603  def _dl_existing_names
 19611  def _dl_file_name
 19615  def _dl_choices
 19639  def _thingiverse_list_files
 19659  def _dl_account_secret
 19671  def _dl_listing
 19704  def _normalize_download_url
 19714  def api_download_preview
 19759  def api_download_file
 20460  def _ensure_download_folder_registered
 20497  def save_download_history
 20513  def api_get_download_history
 20532  def api_clear_download_history
 20548  def api_get_file_data
 20581  def _follow_model_notes
 20604  def api_model_notes_get
 20619  def api_model_notes_put
 20644  def api_get_favorites
 20664  def api_toggle_favorite
 20702  def api_get_print_queue
 20720  def api_add_to_print_queue
 20755  def api_remove_from_print_queue
 20778  def api_reorder_print_queue
 20802  def api_presence_heartbeat
 20828  def api_presence_active
 20848  def _notif_kind
 20856  def api_get_notifications
 20884  def _register_toast_identity
 20902  def _send_windows_toast
 20927  def _toast_worker
 20937  def _send_native_notification
 20953  def _send_native_notification_now
 20982  def _server_t
 20997  def _webhook_emit
 21018  def _webhook_active
 21029  def _push_notify_async
 21036  def _push_wanted
 21050  def _normalize_dedup_key
 21055  def _dedupe_notifications_once
 21084  def api_create_notification
 21126  def api_mark_notification_read
 21146  def _notif_category
 21168  def _notif_source
 21192  def api_notifications_all
 21225  def api_notifications_clear_read
 21237  def api_mark_all_notifications_read
 21256  def api_delete_notification
 21273  def _project_effective_status
 21285  def api_get_projects
 21327  def api_create_project
 21360  def api_get_project
 21406  def api_update_project
 21437  def api_delete_project
 21473  def api_restore_project
 21506  def api_add_project_files
 21540  def api_update_project_file
 21613  def _acct_redact
 21622  def _acct_log
 21628  def _acct_json_shape
 21636  def _is_latin1
 21644  def _acct_probe
 21681  def _acct_extract_list
 21699  def _acct_deep_items
 21721  def _acct_ts
 21726  def _acct_first
 21734  def _acct_norm_thingiverse
 21752  def _acct_norm_makerworld
 21779  def _acct_norm_generic
 21830  def _acct_token_for
 21851  def _acct_run_candidates
 21889  def _acct_cands
 21937  def _load_mesh_for_conversion
 22035  def _feedback_repo
 22039  def _feedback_relay
 22045  def _feedback_load
 22057  def _feedback_save
 22064  def _feedback_status
 22077  def _feedback_public
 22091  def _gh_headers
 22099  def _feedback_refresh
 22133  def _feedback_find
 22139  def api_feedback_config
 22150  def api_system_modules
 22179  def _redact_secrets
 22193  def _get_ram_info
 22219  def _printers_tech_summary
 22242  def _collect_diagnostic_info
 22326  def build_diagnostic_zip_bytes
 22342  def _log_tail_counts
 22365  def _collect_health_info
 22437  def api_diagnostic_health
 22451  def _work_draft_path
 22460  def api_work_draft
 22502  def _files_manifest
 22509  def api_diagnostic_files
 22535  def api_diagnostic_files_repair
 22560  def api_export_logs
 22572  def api_export_logs_native
 22605  def api_logs_tail
 22645  def api_debug_session_status
 22651  def api_debug_session_enable
 22664  def api_get_settings
 22701  def api_undo_settings
 22715  def api_save_settings
 22834  def load_changelog
 22854  def api_get_suggestions
 22915  def api_onboarding_status
 22949  def api_onboarding_dismiss
 22962  def api_changelog_latest
 22988  def api_changelog_recent
 23009  def api_changelog_seen
 23023  def _update_signature_required
 23032  def _fetch_update_signature
 23050  def _check_update_signature
 23062  def _fetch_expected_sha256
 23093  def _extract_release_notes_for_lang
 23113  def get_current_app_language
 23121  def get_current_version
 23127  def _release_age_minutes
 23136  def check_for_updates
 23242  def _find_real_content_dir
 23254  def _ps_quote
 23258  def _build_windows_relay_batch
 23320  def _unix_guard_prepare
 23332  def _sh_quote
 23336  def _unix_guard_check_block
 23366  def _version_from_name
 23377  def _git_binary
 23388  def _is_git_install
 23395  def _git_env
 23404  def _git_run
 23409  def _git_permission_hint
 23426  def _write_git_update_marker
 23434  def _git_self_update
 23520  def install_update
 23829  def _update_private_dir
 23839  def _update_url_allowed
 23847  def _update_forbidden
 23861  def _update_file_sha256
 23869  def download_update
 23928  def _check_for_updates_cached
 23941  def _repair_smb_sources
 23957  def _prewarm_update_check
 23966  def api_check_update
 23990  def api_get_version
 23999  def api_download_update
 24052  def api_install_update
 24081  def api_update_last_failure
 24090  def api_update_last_failure_dismiss
 24097  def api_get_printers
 24118  def _extract_bed_config
 24137  def api_add_printer
 24199  def api_discover_printers
 24242  def _klipper_fetch_job_thumbnail
 24262  def api_printer_job_thumb
 24290  def api_printer_status
 24345  def api_printer_upload
 24376  def api_printer_set_brand
 24400  def api_printer_set_power
 24429  def api_printer_camera_stream
 24474  def api_edit_printer
 24561  def api_delete_printer
 24584  def _bambuddy_base
 24598  def _bambuddy_get
 24605  def _bambuddy_clean_config
 24622  def _bambuddy_printer_id
 24629  def _bambuddy_status
 24683  def api_bambuddy_printers
 24716  def api_printer_camera_bambuddy
 24748  def _resolve_printer_camera
 24902  def _ensure_v086_tables
 24945  def _printer_status_cached
 24963  def _extract_jpeg
 24972  def _grab_mjpeg_frame
 24995  def _timelapse_grab_frame
 25065  def _compute_quality_drift
 25119  def api_printer_camera
 25136  def _fetch_moonraker_total_print_hours
 25150  def _serialize_maintenance_task
 25187  def api_printer_maintenance_list
 25244  def api_printer_maintenance_create
 25283  def api_printer_maintenance_reset
 25323  def api_printer_maintenance_update
 25362  def api_printer_maintenance_delete
 25380  def api_printer_add_hours
 25406  def api_printer_maintenance_due
 25455  def _ensure_workshop_tables
 25498  def _least_loaded_printer
 25512  def _num
 25537  def _cleanup_before_exit
 25565  def _desktop_relaunch_command
 25582  def _windows_relaunch_batch
 25598  def _spawn_windows_relay
 25621  def _spawn_direct_relaunch
 25640  def _spawn_delayed_relaunch
 25663  def api_quit_app
 25699  def api_save_cache
 25745  def _visual_ollama_opts
 25750  def _visual_local_check
 25755  def _material_ref_block
 25760  def _autofill_actual_print_time
 25798  def _sosprint_status_with_timeout
 25812  def _sosprint_printer_env_block
 25935  def api_sos_print_gcode_analyze
 25973  def api_ollama_sos_print_questions
 26089  def api_ollama_sos_print_next_question
 26312  def _prepare_sosprint_photo_b64
 26324  def _save_sosprint_conversation_photo
 26342  def api_ollama_sos_print
 26570  def _sosprint_serialize_conversation
 26609  def api_sos_print_conversations_list
 26632  def api_sos_print_conversation_get
 26641  def api_sos_print_conversation_delete
 26669  def api_sos_print_conversation_photo
 26691  def api_sos_print_conversation_add_photo
 26716  def api_sos_print_conversation_resolve
 26748  def api_sos_print_conversation_reopen
 26758  def api_ollama_semantic_search
 26878  def _analyze_mesh_for_recommendation
 26912  def _get_profile_success_stats
 26954  def _build_slim_profiles_with_history
 26966  def _resolve_recommended_profile_id
 26976  def _profile_matches_printer
 26982  def _filter_profiles_by_selection
 26994  def _find_selected_filament_profile
 27005  def _build_filament_context_note
 27023  def _format_duration_fr
 27029  def _estimate_print_seconds
 27067  def _build_process_filament_note
 27086  def api_ollama_recommend_profile
 27207  def _pack_footprints_shelf
 27242  def _pack_footprints
 27270  def _get_polygon_footprint
 27279  def _pack_polygons
 27337  def api_nesting_arrange
 27440  def api_ollama_recommend_profile_batch
 27530  def _get_spoolman_slots
 27535  def _slot_usable_g
 27544  def _slot_needs_spool_change
 27550  def _get_spool_remaining_g
 27574  def _check_restock_for_files
 27615  def api_ai_restock_check
 27627  def _get_required_weight_for_file
 27663  def _compute_estimated_cost
 27740  def _get_material_for_file
 27761  def _compute_eco_estimate
 27803  def api_eco_estimate
 27814  def _get_bambu_ams_slots
 27853  def _get_manual_filament_slots
 27913  def _tigertag_lookup_email
 27955  def _tigertag_login_throttled
 27969  def tigertag_password_login
 28035  def _tigertag_server_extra_roots
 28059  def _tigertag_studio_platform_bases
 28069  def _tigertag_studio_candidate_roots
 28097  def _tigertag_studio_scan_tokens
 28178  def tigertag_auto_detect_studio
 28260  def api_filament_spools
 28319  def _shop_site_key
 28331  def _load_ofd_shops
 28345  def _merge_ofd_shops
 28369  def load_useful_links
 28373  def _load_useful_links_base
 28394  def api_links
 28413  def _low_stock_thresholds
 28427  def _is_low_stock
 28436  def _spool_search_query
 28447  def _brand_key
 28452  def _shop_brand_aliases
 28469  def _shop_matches_brand
 28487  def _brand_shop_query
 28502  def _spool_buy_info
 28537  def api_filament_buy_links
 28578  def _prev_month
 28586  def _report_period_bounds
 28604  def _monthly_report_data
 28612  def _report_data_range
 28675  def api_report_monthly
 28694  def api_report_period
 28720  def build_report_pdf_bytes
 28802  def api_report_export
 28815  def api_report_export_native
 28849  def api_spool_report
 28906  def _model_ref_from_url
 28921  def _parse_remote_dt
 28938  def _fingerprint
 28943  def _printables_fetch_state
 28977  def _makerworld_fetch_state
 29002  def _thingiverse_fetch_state
 29022  def _insert_notification_once
 29038  def _model_updates_collect
 29058  def _thingiverse_token_for
 29072  def _check_one_model_update
 29138  def _model_updates_run
 29169  def api_model_updates_check
 29183  def api_model_updates_list
 29210  def api_model_updates_dismiss
 29231  def _append_stock_aware_warnings
 29312  def _filament_info_for_file
 29377  def _shop_norm
 29382  def _shop_tokens
 29386  def _hex_to_color_group
 29418  def _build_spool_spec
 29447  def _eval_product
 29468  def _shop_http_get
 29479  def _shop_platform
 29493  def _shop_origin
 29499  def _shop_base
 29509  def _price_str
 29517  def _shop_search_shopify
 29550  def _html_text
 29555  def _prestashop_parse_html
 29577  def _page_availability
 29589  def _shop_search_prestashop
 29637  def _shop_search_woocommerce
 29662  def _check_shop
 29694  def load_filament_shops
 29707  def _search_spool_in_shops
 29836  def api_filament_shop_availability
 29850  def api_filament_low_stock
 29910  def _restock_threshold_g
 29918  def _restock_key
 29922  def _restock_collect_spools
 29967  def _restock_forecast_days
 29975  def _forecast_daily_use
 30014  def api_filament_restock
 30083  def api_filament_restock_flag
 30110  def api_filament_restock_snooze
 30137  def _bed_fit
 30155  def _append_bed_fit_warnings
 30209  def api_pre_print_check
 30302  def api_filament_compatibility
 30372  def _slot_matches_material
 30384  def api_filament_printable_files
 30434  def api_filament_printable_now
 30507  def api_list_tigertag_spools
 30555  def _spool_import_norm
 30561  def _spool_import_color_hex
 30586  def _spool_import_read_table
 30624  def _spool_import_to_float
 30637  def _spool_import_cell_text
 30647  def _spool_import_parse
 30714  def api_manual_spools_import_preview
 30736  def api_manual_spools_import
 30779  def _consume_filament_slot
 30802  def get_local_ip
 30853  def api_slicers_installed
 30867  def api_slicers_discover
 30901  def api_slicers_discover_decline
 30909  def pwa_manifest
 30944  def api_network_info
 30957  def api_ping
 30985  def get_remote_state
 30990  def _set_remote_state
 30995  def _get_cloudflared_path
 31028  def start_remote_access
 31131  def restart_remote_access
 31137  def _kill_orphan_cloudflared
 31160  def stop_remote_access
 31180  def api_qrcode
 31250  def api_remote_access
 31260  def api_remote_access_toggle
 31282  def _remote_start_kwargs
 31290  def _normalize_custom_remote_url
 31318  def api_remote_access_custom
 31340  def api_remote_access_disable_custom
 31357  def api_remote_access_configure
 31385  def api_remote_access_disable_fixed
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
| `modules/plugin_security.py` | 510 | Stellio — durcissement des plugins externes (1.1.8) : signature, audit automatique, restrictions. | `/api/plugins/security` |
| `modules/plugins.py` | 1256 | Stellio — plugins et SDK (1.1.7). | `/api/plugins`, `/api/plugins/features`, `/api/plugins/install`, `/api/plugins/log` … (+8) |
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
| `modules/slicer_project.py` | 751 | Stellio — projet 3MF temporaire pour l'envoi au slicer. | — |
| `modules/slicer_schema.py` | 311 | Clés dont la valeur est un tableau dans un projet 3MF de la famille Orca (relevé sur des projets réels). | — |
| `modules/sosprint_helpers.py` | 705 | Stellio — S.O.S Print : conversations, cas de référence, réglages | — |
| `modules/svg_library.py` | 348 | Stellio — Bibliothèque SVG | `/api/svg-library/status`, `/api/svg-library`, `/api/svg-library/refresh`, `/api/svg-library/raw` … (+1) |
| `modules/thumb_recent.py` | 54 | Dernières miniatures générées (fonction pure, v1.1.4 / publiée en 1.2.6). | — |
| `modules/tigertag.py` | 337 | Stellio — inventaire TigerTag (session Firebase, références, étiquettes) | — |
| `modules/trash_core.py` | 250 | Stellio — Corbeille : enregistrement, purge et restauration (cœur utilisé par les suppressions) | — |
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
| `interface/script.js` | 30524 |
| `interface/style.css` | 11639 |
| `interface/suite.js` | 1789 |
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
 19318  _slicerSendBusy
 19333  _confirmSendToSlicer
 19510  window.selectFolderFiles
 19527  updateFolderSelectionBar
 19548  window.sendFolderSelectionToSlicer
 19558  window.clearFolderSelection
 19569  window.testFolderFiles
 19570  window.testBatchSend
 19571  window.testBatchPreview
 19589  loadRepairFiles
 19610  _repairCountLabel
 19614  updateRepairHero
 19631  renderRepairFiles
 19649  scanUnanalyzedFiles
 19699  updateRepairBadge
 19707  showRepairDiff
 19752  window.repairFile
 19797  window.repairAndRegenThumb
 19846  loadConverterFiles
 19861  getConverterFilteredList
 19876  renderConverterFiles
 19908  window.toggleConverterFileSelection
 19916  updateConverterActionState
 19933  _converterFillTemplates
 19949  _converterEmbedInit
 20001  _converterEmbedPayload
 20022  _converterEmbedNote
 20034  window.convertSingleFile
 20424  checkPrinterCompatibility
 20460  displayCompatibilityIndicator
 20510  window.addPrinter
 20605  window.loadBambuddyPrinters
 20626  window.editPrinter
 20694  window.loadStats
 20813  _getRatingReasonLabels
 20825  _renderHistoryCostBadge
 20839  toggleCostEditor
 20862  saveHistoryCost
 20898  _renderHistoryRatingBlock
 20921  _resetHistoryRating
 20936  toggleFailureReasonPicker
 20950  _onFailureReasonChange
 20963  confirmFailureRating
 20973  rateHistoryEntry
 20995  _populateHistoryPlatformFilter
 21008  window.applyHistoryFilters
 21012  window.resetHistoryFilters
 21024  _historyFilterParams
 21037  _historyWeekLabel
 21048  _renderHistoryPager
 21061  window.historyGoToWeek
 21067  window.loadHistory
 21182  _refreshHistoryDay
 21191  _historyTraceChip
 21199  _historyTraceButton
 21207  window.toggleHistoryDay
 21215  _checkHistoryFileExists
 21225  window.viewHistoryFile
 21233  window.reprintHistoryFile
 21242  loadDownloadHistory
 21288  _blinkFileCard
 21308  _resolveLibraryPath
 21318  window.goToFileInLibrary
 21387  window.clearDownloadHistory
 21399  window.deleteHistoryEntry
 21413  window.clearAllHistory
 21430  loadPrinters
 21441  formatDuration
 21451  renderPrinters
 21505  _setupPrinterCardCameras
 21523  _startPrinterCardCamera
 21540  _stopPrinterCardCamera
 21553  _isResin
 21554  _printerOfflineLogoHtml
 21560  _setPrinterCardOffline
 21581  stopAllPrinterCardCameras
 21587  _costElecLabel
 21589  getPrinterIcon
 21597  _renderSpoolChips
 21624  _miniWidgetSuppressed
 21628  _applyMiniWidgetVisibility
 21640  _updateMiniPrinterWidget
 21667  window.dismissMiniPrinterWidget
 21673  window._openMiniWidgetTarget
 21683  _normalizePrintJobName
 21693  _findLibraryFileForPrintJob
 21708  _printJobThumbError
 21714  _updatePrinterCardJob
 21745  initAccountCardsCollapsible
 21774  refreshAllPrinters
 21861  _checkMaintenanceBadge
 21884  openMaintenanceModal
 22033  renderMaintenanceBrandRecommendations
 22056  onMaintenanceBrandChange
 22072  quickAddRecommendedTask
 22089  loadMaintenanceTasks
 22117  renderMaintenanceTasks
 22160  toggleEditMaintenanceTask
 22184  saveMaintenanceTaskEdit
 22208  addMaintenanceTask
 22232  resetMaintenanceTask
 22246  deleteMaintenanceTask
 22260  addManualHours
 22282  startMaintenanceDueChecker
 22288  checkMaintenanceDueGlobal
 22305  showMaintenanceAlertPopup
 22329  checkLowStockOnStartup
 22341  showLowStockToast
 22377  showLowStockListPopup
 22411  _openShopUrl
 22415  showLowStockShopPopup
 22553  openPrinterMonitor
 22577  initMonitorUI
 22639  fetchAndUpdateMonitor
 22646  updateMonitorUI
 22721  _formatPrinterFinishedAt
 22734  loadPrinterCamera
 22768  closePrinterMonitor
 22782  renderTempRow
 22791  refreshPrinterStatus
 22796  deletePrinter
 22814  window.openAddPrinterModal
 22831  _printerTypeLabel
 22836  window.discoverPrinters
 22876  window.applyDiscoveredPrinter
 22902  window.togglePrinterFields
 22951  window.manualCheckUpdate
 23291  window.showQuitConfirmation
 23338  loadAppVersion
 23364  onDiagnosticAccordToggle
 23379  refreshDebugSessionStatus
 23393  enableDebugSessionAndRestart
 23421  startDiagnosticConsolePoll
 23431  stopDiagnosticConsolePoll
 23437  pollDiagnosticConsole
 23472  _journalFolder
 23478  openJournalModal
 23484  loadJournal
 23515  undoJournalEntry
 23527  _loadDashboardHealth
 23548  openHealthAlertsPopup
 23582  _trashKindLabel
 23586  _trashLeft
 23592  _trashSub
 23601  _fetchTrashItems
 23610  _updateTrashBadge
 23616  refreshTrashBadge
 23622  showTrashedToast
 23637  _loadDashboardTrash
 23657  _trashRefreshViews
 23666  restoreTrashItem
 23682  window.restoreTrashBatch
 23684  purgeTrashItem
 23697  emptyTrash
 23710  saveTrashRetention
 23718  openTrashModal
 23724  loadTrashModal
 23753  _loadDashboardChangelog
 23773  _healthDuration
 23778  _healthRows
 23800  refreshDiagnosticHealth
 23823  _diagFileStatusLabel
 23827  renderDiagnosticFiles
 23857  scanDiagnosticFiles
 23870  repairDiagnosticFiles
 23887  copyDiagnosticHealth
 23905  cancelIntegrityCheck
 23911  cancelThumbQueue
 23923  clearDiagnosticConsole
 23929  exportDiagnosticLogs
 25900  _applyCostSpoolSelection
 25912  _applyCostPrinterSelection
 26805  _isHiddenPlatePath
 26809  projectFileThumb
 26820  window.openProjectFile3D
 26835  window.openProjectFileInSlicer
 26841  refreshProjectsViews
 26850  _pickerShowError
 26856  _pickerClearError
 26868  renderProjectsGrid
 26904  window.setProjectsFilter
 26911  loadProjects
 26931  renderProjectCard
 26965  window.openProjectFormModal
 27009  window.saveProjectForm
 27047  window.deleteProjectConfirm
 27061  window.openProjectDetailModal
 27085  _gcodeItemHtml
 27115  window.openProjectGcodeInSlicer
 27128  window.downloadProjectGcode
 27154  _projectGcodeSectionHtml
 27167  window.uploadProjectGcodes
 27188  window.openFileGcodesModal
 27210  _renderFileGcodes
 27228  window.uploadFileGcodes
 27249  window.deleteFileGcode
 27259  window.saveProjectGcodeNotes
 27267  window.deleteProjectGcode
 27276  refreshProjectDetail
 27330  _scheduleProjectDetailRefresh
 27359  window.updateProjectFileQty
 27379  window.setProjectFileNeeded
 27394  window.removeProjectFile
 27408  window.openProjectFilePicker
 27415  window.openAddToProjectModal
 27494  window.openProjectFormForFile
 27501  window.confirmAddFileToProjects
 27521  window.confirmAddFilesToProject
 27542  window.openSelectionProjectModal
 27575  window.selectionOpenNewProject
 27582  window.selectionOpenExistingProjectList
 27611  window.confirmSendSelectionToProjects
 27633  _detectMobileBrowserContext
 27648  _renderPwaBrowserHint
 27680  window.openRemoteQRModal
 27686  window.openApkQRModal
 27708  window.copyApkDownloadUrl
 27719  window.setQrFormat
 27731  _loadQrCode
 27764  window.toggleRemoteAccessEnabled
 27791  window.loadRemoteAccess
 27870  window.saveFixedRemoteAccess
 27902  window.disableFixedRemoteAccess
 27923  window.saveCustomRemoteAccess
 27956  window.disableCustomRemoteAccess
 27977  window.copyRemoteUrl
 28120  suggestBedSize
 28130  applyBedSizeSuggestion
 28157  _reportRoundRect
 28161  _reportFit
 28167  _reportLoadImage
 28175  _renderPrintReportCanvas
 28267  window.openPrintReport
 28327  _workshopStatusInfo
 28334  _workshopTileHtml
 28361  _workshopRefresh
 28383  _workshopTick
 28387  _workshopKeepAwake
 28390  window.openWorkshopMode
 28447  window.onPrinterMeterKindChange
 28460  _collectMeterConfig
 28473  _fillMeterFields
 28486  window.testPrinterMeter
 28517  _refreshMeters
 28534  _startMeterPolling
 28539  window.openEnergyModal
 28559  _renderEnergy
 28592  window.deleteEnergySession
 28601  _fmtBytes
 28602  window.openTimelapseModal
 28622  _renderTimelapseList
 28657  window.saveTimelapseInterval
 28665  window.deleteTimelapse
 28673  loadTimelapsesPage
 28702  window.openStatusLinksModal
 28771  _acctCollapsedState
 28772  _acctSaveCollapsed
 28773  _acctResetOpen
 28775  refreshAcctModelsNav
 28802  _acctDate
 28808  _acctCard
 28836  loadAcctModels
 28882  _acctDestPopup
 28959  _acctDownloadUrls
 29021  runAcctDiagnostic
 29045  loadPrintablesAccount
 29057  savePrintablesAccount
 29070  disconnectPrintables
 29080  exportSpoolTag
 29093  _ofdLoadStatus
 29117  _ofdSearch
 29143  _ofdAdd
 29158  _ofdRefresh
 29170  _ofdImportFile
 29185  _optPick
 29204  _optImport
 29219  _ofdTab
 29230  openFilamentCatalogModal
 29418  _fetchPrintedFiles
 29424  _printedBaseName
 29425  _printedBadges
 29432  _printedWhen
 29437  removePrintedFile
 29453  loadPrintedPage
 29460  renderPrintedPage
 29504  _loadDashboardPrinted
 29595  runMerge3mf
 29671  _refreshLicenseBadge
 29685  _initLicenseBadge
 29782  _getUsageProfile
 29783  applyUsageProfile
 29967  window.StellioServerSlice
 30113  window.StellioExt
 30465  _collapseAllSections
 30505  _slicerFillTemplates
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

### `interface/suite.js` (44 fonctions de premier niveau)

```
     7  api
    44  table
    81  loadSrcs
    86  pagerHtml
    95  ensurePicker
   107  closePicker
   108  pickModel
   162  wire
   176  pct
   182  waitJob
   260  cloudView
   426  bigprintGroups
   465  refreshBigPrintNav
   603  openSkipped
   649  installFlow
   988  plateEditor
  1260  refreshSvgLibNav
  1269  svglFiltered
  1274  svglCard
  1284  svglPaint
  1294  svglOpenInPlugin
  1301  svglEditName
  1321  svglEditTags
  1477  serverEdition
  1479  build
  1482  addReset
  1497  show
  1512  onShow
  1521  onShowPlugins
  1530  open
  1547  pvTheme
  1552  pvPost
  1553  pvApi
  1575  pvOpenPlugin
  1594  stOpenFileInPlugin
  1602  renderFilePluginActions
  1669  busyRunning
  1703  showPluginNews
  1715  openPluginView
  1732  paintPluginNav
  1738  refreshPluginNav
  1748  wirePluginNav
  1760  applyHostFeatures
  1786  registerTab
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
| `de.json` | 4433 |
| `en.json` | 4433 |
| `es.json` | 4433 |
| `fr.json` | 4433 |
| `it.json` | 4433 |
| `ja.json` | 4433 |
| `pt.json` | 4433 |
| `zh.json` | 4433 |

## 8. Autres dossiers

| Dossier | Contenu | Fichiers |
|---|---|---|
| `tests/` | tests Pytest (API, navigateur avec Playwright) et vérifications du relais en Node (`*.mjs`) | 161 |
| `tools/` | outils de maintenance (génération de cartes, signature de plugins, notes de version, démarrage à blanc) | 453 |
| `sdk/` | SDK Python et JavaScript de l'API publique | 15 |
| `browser-extension/` | extension « Envoyer vers Stellio » (Chrome, Edge, Firefox) | 9 |
| `relay/` | relais Cloudflare Worker des signalements (issues GitHub) et nettoyage des pièces jointes | 5 |
| `apk-src/` | application Android compagnon (Java) | 22 |
| `packaging/` | lanceur et fichiers de construction des installateurs | 3 |
| `docs/` | documentation (architecture, sécurité, API, plugins, confidentialité, traductions du README) | 265 |
| `.github/` | workflows de construction, de signature et de publication | 14 |

Tests : 150 fichiers `tests/test_*.py`. Instantané des routes : `docs/routes.json` (`python tests/route_contract.py --update` après un ajout de route).
