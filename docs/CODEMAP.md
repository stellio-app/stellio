# CODEMAP — Stellio v1.5.1

Carte de navigation du code, **générée** par `tools/gen_codemap.py` (numéros de ligne exacts pour cette version). Ne pas la modifier à la main : relancer le script. L'ancienne carte rédigée à la main (jusqu'à la 1.0.7, numéros de ligne périmés) est conservée dans `docs/CODEMAP-historique.md`.

## 1. Vue d'ensemble

| Élément | Fichier | Lignes |
|---|---|---|
| Serveur Flask (routes, base SQLite, services) | `main.py` | 32016 |
| Interface (une seule page) | `interface/index.html` | 6121 |
| Logique de l'interface | `interface/script.js` | 30524 |
| Styles | `interface/style.css` | 11639 |

- Version : `CURRENT_VERSION = "1.5.1"` (`main.py` l.2276).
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
| 10110 | POST | `/api/auth/register` | `api_register` |
| 10166 | POST | `/api/auth/login` | `api_login` |
| 10215 | POST | `/api/auth/logout` | `api_logout` |
| 10231 | GET | `/api/auth/me` | `api_me` |
| 10251 | POST | `/api/auth/first-login` | `api_first_login` |
| 10289 | GET | `/api/auth/accounts` | `api_accounts_list` |
| 10305 | POST | `/api/auth/accounts` | `api_accounts_create` |
| 10342 | GET | `/api/auth/guests` | `api_guests_list` |
| 10357 | POST | `/api/auth/guests` | `api_guests_create` |
| 10381 | PUT | `/api/auth/guests/<int:guest_id>` | `api_guests_update` |
| 10402 | DELETE | `/api/auth/guests/<int:guest_id>` | `api_guests_delete` |
| 10418 | GET | `/api/auth/security-question` | `api_get_security_question` |
| 10450 | POST | `/api/auth/recovery-code/regenerate` | `api_regenerate_recovery_code` |
| 10470 | POST | `/api/auth/reset-with-recovery` | `api_reset_with_recovery` |
| 10517 | GET | `/api/app-config` | `api_app_config` |
| 10527 | GET | `/api/sources` | `api_get_sources` |
| 10606 | GET | `/api/sources/status` | `api_sources_status` |
| 10660 | GET | `/api/sources/suggestions` | `api_source_suggestions` |
| 10712 | POST | `/api/sources` | `api_add_source` |
| 10760 | POST | `/api/sources/drop` | `api_add_sources_from_drop` |
| 10835 | POST | `/api/files/upload-drop` | `api_upload_dropped_files` |
| 10915 | PUT | `/api/sources/<int:source_id>` | `api_update_source` |
| 10968 | DELETE | `/api/sources/<int:source_id>` | `api_delete_source` |
| 11042 | GET | `/api/accounts` | `api_get_accounts` |
| 11060 | GET | `/api/accounts/<platform>` | `api_get_account` |
| 11083 | GET | `/api/accounts/<platform>/key` | `api_get_account_key` |
| 11107 | POST | `/api/accounts/thingiverse/validate` | `validate_thingiverse_account` |
| 11194 | POST | `/api/accounts` | `api_save_account` |
| 11372 | POST | `/api/accounts/nexprint/browser-login` | `api_nexprint_browser_login` |
| 11455 | GET | `/api/accounts/nexprint/browser-login/status` | `api_nexprint_browser_login_status` |
| 11627 | POST | `/api/accounts/<platform>/browser-login` | `api_platform_browser_login` |
| 11734 | GET | `/api/accounts/<platform>/browser-login/status` | `api_platform_browser_login_status` |
| 11743 | POST | `/api/accounts/printables` | `api_save_printables_account` |
| 11767 | DELETE | `/api/accounts/<platform>` | `api_delete_account` |
| 11841 | GET | `/api/file/mesh` | `api_file_mesh` |
| 11980 | GET | `/api/file/plate-count` | `api_file_plate_count` |
| 12217 | POST | `/api/files/split-plates` | `api_split_plates` |
| 12296 | GET | `/api/files/split-plates/<job_id>` | `api_split_plates_status` |
| 12307 | POST | `/api/files/split-plates/<job_id>/cancel` | `api_split_plates_cancel` |
| 12465 | POST | `/api/ui/activity` | `api_ui_activity` |
| 12474 | GET | `/api/thumb` | `api_get_thumb` |
| 12649 | GET | `/api/thumb/failures` | `api_thumb_failures` |
| 12661 | POST | `/api/thumb/check` | `api_check_thumb` |
| 12804 | GET | `/api/journal` | `api_journal_list` |
| 12834 | POST | `/api/journal/undo` | `api_journal_undo` |
| 12877 | POST | `/api/thumb/cancel` | `api_thumb_cancel` |
| 12903 | GET | `/api/thumb/progress` | `api_thumb_progress` |
| 12942 | POST | `/api/thumb/pause` | `api_thumb_pause` |
| 12953 | GET | `/api/thumb/summary` | `api_thumb_summary` |
| 12963 | POST | `/api/thumb/generate-now` | `api_generate_thumb_now` |
| 13002 | POST | `/api/thumb/regen-batch` | `api_regen_thumb_batch` |
| 13043 | POST | `/api/analysis/run` | `api_analysis_run` |
| 13051 | POST | `/api/files/analyze-now` | `api_analyze_now` |
| 13063 | GET | `/api/tags` | `api_get_tags` |
| 13075 | POST | `/api/tags` | `api_create_tag` |
| 13099 | PUT | `/api/tags/<int:tag_id>` | `api_update_tag` |
| 13124 | DELETE | `/api/tags/<int:tag_id>` | `api_delete_tag` |
| 13142 | POST | `/api/tags/restore` | `api_restore_tag` |
| 13167 | POST | `/api/files/tags` | `api_assign_tags` |
| 13195 | POST | `/api/files/tags/bulk-add` | `api_assign_tags_bulk_add` |
| 13950 | GET | `/api/files/print-columns` | `api_file_print_columns` |
| 14072 | GET | `/api/files/summary` | `api_files_summary` |
| 14101 | POST | `/api/files/lookup` | `api_files_lookup` |
| 14133 | GET | `/api/files` | `api_get_files` |
| 14337 | GET | `/api/files/changes` | `api_check_changes` |
| 14377 | POST | `/api/files/invalidate-cache` | `api_invalidate_cache_route` |
| 14383 | GET | `/api/scan/status` | `api_scan_status` |
| 14389 | GET | `/api/scan/delta` | `scan_delta` |
| 14411 | POST | `/api/files/share` | `api_create_share_link` |
| 14447 | GET | `/api/slicer-fetch/<token>/<path:fname>` | `slicer_fetch_file` |
| 14479 | GET | `/share/<token>` | `download_shared_file` |
| 14526 | GET | `/api/peer/handshake` | `api_peer_handshake` |
| 14536 | POST | `/api/peer/receive-file` | `api_peer_receive_file` |
| 14858 | POST | `/api/files/open-with` | `api_open_file_with` |
| 14897 | GET | `/api/files/exists` | `api_file_exists` |
| 14955 | POST | `/api/files/restore-batch` | `api_restore_trash_batch` |
| 15036 | POST | `/api/files/rename` | `api_rename_file` |
| 15105 | GET | `/api/files/duplicates` | `api_find_duplicates` |
| 15219 | GET | `/api/files/duplicates/similar` | `api_find_similar_duplicates` |
| 15316 | GET | `/api/stats` | `api_get_stats` |
| 15458 | GET | `/api/print-history` | `api_get_print_history` |
| 15563 | DELETE | `/api/print-history/<int:entry_id>` | `api_delete_print_history` |
| 15581 | DELETE | `/api/print-history/clear` | `api_clear_print_history` |
| 15621 | POST | `/api/print-history/manual` | `api_manual_print_history` |
| 15721 | GET | `/api/printed-files` | `api_printed_files` |
| 15745 | DELETE | `/api/print-history/by-file` | `api_print_history_delete_by_file` |
| 15810 | POST | `/api/print-history/sent` | `api_print_history_mark_sent` |
| 15839 | GET | `/api/print-history/by-file` | `api_print_history_by_file` |
| 15871 | POST | `/api/print-history/<int:entry_id>/rate` | `api_rate_print_history` |
| 15912 | POST | `/api/print-history/<int:entry_id>/cost` | `api_set_print_history_cost` |
| 15956 | GET | `/api/print-photos` | `api_get_print_photos` |
| 15986 | POST | `/api/print-photos` | `api_add_print_photo` |
| 16038 | GET | `/api/print-photos/<int:photo_id>/image` | `api_get_print_photo_image` |
| 16057 | PATCH | `/api/print-photos/<int:photo_id>` | `api_update_print_photo` |
| 16075 | DELETE | `/api/print-photos/<int:photo_id>` | `api_delete_print_photo` |
| 16096 | POST | `/api/browse-folder` | `api_browse_folder` |
| 16118 | POST | `/api/files/move` | `api_move_file` |
| 16212 | POST | `/api/files/decompress` | `api_decompress_archive` |
| 16277 | POST | `/api/archive/extract-entry` | `api_archive_extract_entry` |
| 16316 | POST | `/api/files/cleanup-archive` | `api_cleanup_archive` |
| 17312 | POST | `/api/slicer/pre-slice-estimate` | `api_request_slice_estimate` |
| 17357 | GET | `/api/slicer/pre-slice-estimate` | `api_get_slice_estimate` |
| 17756 | GET | `/api/slicer/process-profiles` | `api_slicer_process_profiles` |
| 17811 | POST | `/api/slicer/send` | `api_send_to_slicer` |
| 18039 | POST | `/api/slicer/send-batch` | `api_slicer_send_batch` |
| 18154 | POST | `/api/picker/folder` | `api_pick_folder` |
| 18174 | POST | `/api/picker/file` | `api_pick_file` |
| 18199 | POST | `/api/test-connection` | `api_test_connection` |
| 18297 | POST | `/api/download/create-folder` | `api_create_download_folder` |
| 18459 | GET | `/api/download/progress/<int:download_id>` | `api_download_progress` |
| 18474 | POST | `/api/download/cancel/<int:download_id>` | `api_download_cancel` |
| 19014 | POST | `/api/accounts/makerworld/login` | `makerworld_login_step1` |
| 19047 | POST | `/api/accounts/makerworld/verify` | `makerworld_login_step2` |
| 19076 | DELETE | `/api/accounts/makerworld/disconnect` | `makerworld_disconnect` |
| 19612 | POST | `/api/download/preview` | `api_download_preview` |
| 19657 | POST | `/api/download` | `api_download_file` |
| 20411 | GET | `/api/download-history` | `api_get_download_history` |
| 20430 | DELETE | `/api/download-history/clear` | `api_clear_download_history` |
| 20446 | GET | `/api/file/data` | `api_get_file_data` |
| 20502 | GET | `/api/model-notes` | `api_model_notes_get` |
| 20517 | PUT | `/api/model-notes` | `api_model_notes_put` |
| 20542 | GET | `/api/favorites` | `api_get_favorites` |
| 20562 | POST | `/api/favorites` | `api_toggle_favorite` |
| 20600 | GET | `/api/print-queue` | `api_get_print_queue` |
| 20618 | POST | `/api/print-queue` | `api_add_to_print_queue` |
| 20653 | DELETE | `/api/print-queue` | `api_remove_from_print_queue` |
| 20676 | POST | `/api/print-queue/reorder` | `api_reorder_print_queue` |
| 20700 | POST | `/api/presence/heartbeat` | `api_presence_heartbeat` |
| 20726 | GET | `/api/presence/active` | `api_presence_active` |
| 20754 | GET | `/api/notifications` | `api_get_notifications` |
| 20982 | POST | `/api/notifications` | `api_create_notification` |
| 21024 | POST | `/api/notifications/<int:notif_id>/read` | `api_mark_notification_read` |
| 21090 | GET | `/api/notifications/all` | `api_notifications_all` |
| 21123 | POST | `/api/notifications/clear-read` | `api_notifications_clear_read` |
| 21135 | POST | `/api/notifications/read-all` | `api_mark_all_notifications_read` |
| 21154 | DELETE | `/api/notifications/<int:notif_id>` | `api_delete_notification` |
| 21183 | GET | `/api/projects` | `api_get_projects` |
| 21225 | POST | `/api/projects` | `api_create_project` |
| 21258 | GET | `/api/projects/<int:project_id>` | `api_get_project` |
| 21304 | PUT | `/api/projects/<int:project_id>` | `api_update_project` |
| 21335 | DELETE | `/api/projects/<int:project_id>` | `api_delete_project` |
| 21371 | POST | `/api/projects/restore` | `api_restore_project` |
| 21404 | POST | `/api/projects/<int:project_id>/files` | `api_add_project_files` |
| 21438 | PUT | `/api/projects/<int:project_id>/files` | `api_update_project_file` |
| 22037 | GET | `/api/feedback/config` | `api_feedback_config` |
| 22048 | GET | `/api/system/modules` | `api_system_modules` |
| 22335 | GET | `/api/diagnostic/health` | `api_diagnostic_health` |
| 22358 | GET,PUT,DELETE | `/api/work/draft/<kind>` | `api_work_draft` |
| 22407 | GET | `/api/diagnostic/files` | `api_diagnostic_files` |
| 22433 | POST | `/api/diagnostic/files/repair` | `api_diagnostic_files_repair` |
| 22458 | GET | `/api/logs/export` | `api_export_logs` |
| 22470 | POST | `/api/logs/export-native` | `api_export_logs_native` |
| 22503 | GET | `/api/logs/tail` | `api_logs_tail` |
| 22543 | GET | `/api/debug/session` | `api_debug_session_status` |
| 22549 | POST | `/api/debug/enable` | `api_debug_session_enable` |
| 22562 | GET | `/api/settings` | `api_get_settings` |
| 22599 | POST | `/api/settings/undo` | `api_undo_settings` |
| 22613 | POST | `/api/settings` | `api_save_settings` |
| 22752 | GET | `/api/suggestions` | `api_get_suggestions` |
| 22813 | GET | `/api/onboarding/status` | `api_onboarding_status` |
| 22847 | POST | `/api/onboarding/dismiss` | `api_onboarding_dismiss` |
| 22860 | GET | `/api/changelog/latest` | `api_changelog_latest` |
| 22886 | GET | `/api/changelog/recent` | `api_changelog_recent` |
| 22907 | POST | `/api/changelog/seen` | `api_changelog_seen` |
| 23864 | GET | `/api/update/check` | `api_check_update` |
| 23888 | GET | `/api/update/version` | `api_get_version` |
| 23897 | POST | `/api/update/download` | `api_download_update` |
| 23943 | POST | `/api/update/install` | `api_install_update` |
| 23972 | GET | `/api/update/last-failure` | `api_update_last_failure` |
| 23981 | POST | `/api/update/last-failure/dismiss` | `api_update_last_failure_dismiss` |
| 23988 | GET | `/api/printers` | `api_get_printers` |
| 24028 | POST | `/api/printers` | `api_add_printer` |
| 24090 | GET | `/api/printers/discover` | `api_discover_printers` |
| 24153 | GET | `/api/printers/<int:pid>/job-thumb` | `api_printer_job_thumb` |
| 24181 | GET | `/api/printers/<int:pid>/status` | `api_printer_status` |
| 24236 | POST | `/api/printers/<int:pid>/upload` | `api_printer_upload` |
| 24267 | PUT | `/api/printers/<int:pid>/brand` | `api_printer_set_brand` |
| 24291 | PUT | `/api/printers/<int:pid>/power` | `api_printer_set_power` |
| 24320 | GET | `/api/printers/<int:pid>/camera/stream` | `api_printer_camera_stream` |
| 24365 | PUT | `/api/printers/<int:pid>` | `api_edit_printer` |
| 24452 | DELETE | `/api/printers/<int:pid>` | `api_delete_printer` |
| 24574 | POST | `/api/bambuddy/printers` | `api_bambuddy_printers` |
| 24607 | GET | `/api/printers/<int:pid>/camera/bambuddy` | `api_printer_camera_bambuddy` |
| 25010 | GET | `/api/printers/<int:pid>/camera` | `api_printer_camera` |
| 25078 | GET | `/api/printers/<int:pid>/maintenance` | `api_printer_maintenance_list` |
| 25135 | POST | `/api/printers/<int:pid>/maintenance` | `api_printer_maintenance_create` |
| 25174 | POST | `/api/printers/maintenance/<int:task_id>/reset` | `api_printer_maintenance_reset` |
| 25214 | PUT | `/api/printers/maintenance/<int:task_id>` | `api_printer_maintenance_update` |
| 25253 | DELETE | `/api/printers/maintenance/<int:task_id>` | `api_printer_maintenance_delete` |
| 25271 | POST | `/api/printers/<int:pid>/hours/add` | `api_printer_add_hours` |
| 25297 | GET | `/api/printers/maintenance/due` | `api_printer_maintenance_due` |
| 25554 | POST | `/api/app/quit` | `api_quit_app` |
| 25590 | POST | `/api/app/save-cache` | `api_save_cache` |
| 25826 | POST | `/api/sos-print/gcode/analyze` | `api_sos_print_gcode_analyze` |
| 25864 | POST | `/api/ollama/sos-print/questions` | `api_ollama_sos_print_questions` |
| 25980 | POST | `/api/ollama/sos-print/next-question` | `api_ollama_sos_print_next_question` |
| 26233 | POST | `/api/ollama/sos-print` | `api_ollama_sos_print` |
| 26500 | GET | `/api/sos-print/conversations` | `api_sos_print_conversations_list` |
| 26523 | GET | `/api/sos-print/conversations/<int:conv_id>` | `api_sos_print_conversation_get` |
| 26532 | DELETE | `/api/sos-print/conversations/<int:conv_id>` | `api_sos_print_conversation_delete` |
| 26560 | GET | `/api/sos-print/conversations/photo/<path:filename>` | `api_sos_print_conversation_photo` |
| 26582 | POST | `/api/sos-print/conversations/<int:conv_id>/photo` | `api_sos_print_conversation_add_photo` |
| 26607 | POST | `/api/sos-print/conversations/<int:conv_id>/resolve` | `api_sos_print_conversation_resolve` |
| 26639 | POST | `/api/sos-print/conversations/<int:conv_id>/reopen` | `api_sos_print_conversation_reopen` |
| 26649 | POST | `/api/ollama/semantic-search` | `api_ollama_semantic_search` |
| 26977 | POST | `/api/ollama/recommend-profile` | `api_ollama_recommend_profile` |
| 27228 | POST | `/api/nesting/arrange` | `api_nesting_arrange` |
| 27331 | POST | `/api/ollama/recommend-profile-batch` | `api_ollama_recommend_profile_batch` |
| 27506 | GET | `/api/ai/restock-check` | `api_ai_restock_check` |
| 27694 | GET | `/api/eco/estimate` | `api_eco_estimate` |
| 27860 | POST | `/api/accounts/tigertag/login` | `tigertag_password_login` |
| 28069 | POST | `/api/accounts/tigertag/auto-detect-studio` | `tigertag_auto_detect_studio` |
| 28151 | GET | `/api/filament/spools` | `api_filament_spools` |
| 28285 | GET | `/api/links` | `api_links` |
| 28428 | GET | `/api/filament/buy-links` | `api_filament_buy_links` |
| 28566 | GET | `/api/reports/monthly` | `api_report_monthly` |
| 28585 | GET | `/api/reports/period` | `api_report_period` |
| 28693 | POST | `/api/reports/export` | `api_report_export` |
| 28706 | POST | `/api/reports/export-native` | `api_report_export_native` |
| 28740 | GET | `/api/filament/spool-report` | `api_spool_report` |
| 29060 | POST | `/api/model-updates/check` | `api_model_updates_check` |
| 29074 | GET | `/api/model-updates` | `api_model_updates_list` |
| 29101 | POST | `/api/model-updates/<int:item_id>/dismiss` | `api_model_updates_dismiss` |
| 29727 | GET | `/api/filament/shop-availability` | `api_filament_shop_availability` |
| 29741 | GET | `/api/filament/low-stock` | `api_filament_low_stock` |
| 29905 | GET | `/api/filament/restock` | `api_filament_restock` |
| 29974 | POST | `/api/filament/restock/flag` | `api_filament_restock_flag` |
| 30001 | POST | `/api/filament/restock/snooze` | `api_filament_restock_snooze` |
| 30100 | POST | `/api/files/pre-print-check` | `api_pre_print_check` |
| 30193 | GET | `/api/filament/compatibility` | `api_filament_compatibility` |
| 30275 | GET | `/api/filament/printable-files` | `api_filament_printable_files` |
| 30325 | GET | `/api/filament/printable-now` | `api_filament_printable_now` |
| 30398 | GET | `/api/filament/tigertag` | `api_list_tigertag_spools` |
| 30605 | POST | `/api/filament/manual/import/preview` | `api_manual_spools_import_preview` |
| 30627 | POST | `/api/filament/manual/import` | `api_manual_spools_import` |
| 30744 | GET | `/api/slicers/installed` | `api_slicers_installed` |
| 30758 | GET | `/api/slicers/discover` | `api_slicers_discover` |
| 30792 | POST | `/api/slicers/discover/decline` | `api_slicers_discover_decline` |
| 30800 | GET | `/manifest.json` | `pwa_manifest` |
| 30835 | GET | `/api/network-info` | `api_network_info` |
| 30848 | GET | `/api/ping` | `api_ping` |
| 31071 | GET | `/api/qrcode` | `api_qrcode` |
| 31141 | GET | `/api/remote-access` | `api_remote_access` |
| 31151 | POST | `/api/remote-access/toggle` | `api_remote_access_toggle` |
| 31209 | POST | `/api/remote-access/custom` | `api_remote_access_custom` |
| 31231 | POST | `/api/remote-access/disable-custom` | `api_remote_access_disable_custom` |
| 31248 | POST | `/api/remote-access/configure` | `api_remote_access_configure` |
| 31276 | POST | `/api/remote-access/disable-fixed` | `api_remote_access_disable_fixed` |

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
 10065  def _check_rate_limit
 10079  def _record_failed_attempt
 10084  def _client_ip
 10087  def _check_ip_rate_limit
 10100  def _record_ip_failure
 10104  def _clear_attempts
 10110  def api_register
 10166  def api_login
 10215  def api_logout
 10221  def _accounts_count
 10231  def api_me
 10241  def _first_login_guard
 10251  def api_first_login
 10275  def _first_account_id
 10280  def _is_account_owner
 10289  def api_accounts_list
 10305  def api_accounts_create
 10342  def api_guests_list
 10357  def api_guests_create
 10381  def api_guests_update
 10402  def api_guests_delete
 10418  def api_get_security_question
 10441  def _decoy_security_question_key
 10450  def api_regenerate_recovery_code
 10470  def api_reset_with_recovery
 10517  def api_app_config
 10527  def api_get_sources
 10543  def _network_up
 10567  def _smb_host_reachable
 10579  def _check_one_source_available
 10606  def api_sources_status
 10641  def _count_3d_files
 10660  def api_source_suggestions
 10712  def api_add_source
 10760  def api_add_sources_from_drop
 10835  def api_upload_dropped_files
 10915  def api_update_source
 10968  def api_delete_source
 11042  def api_get_accounts
 11060  def api_get_account
 11083  def api_get_account_key
 11107  def validate_thingiverse_account
 11194  def api_save_account
 11265  def _nexprint_save_token
 11280  def _nexprint_save_credentials
 11296  def _nexprint_load_credentials
 11314  def _nexprint_autofill_js
 11354  def _nexprint_cookie_from_window
 11372  def api_nexprint_browser_login
 11455  def api_nexprint_browser_login_status
 11483  def _host_matches
 11488  def _clean_cookie_header
 11495  def _bl_save_token
 11510  def _bl_save_credentials
 11525  def _bl_load_credentials
 11542  def _bl_autofill_js
 11595  def _bl_scan_jwt
 11605  def _bl_cookies_from_window
 11627  def api_platform_browser_login
 11734  def api_platform_browser_login_status
 11743  def api_save_printables_account
 11767  def api_delete_account
 11782  def _viewer_cache_file
 11795  def _viewer_cache_store
 11827  def _viewer_build_3mf
 11841  def api_file_mesh
 11980  def api_file_plate_count
 12015  def _unique_file_path
 12025  def _rewrite_3mf_model_settings
 12066  def _rewrite_3mf_build_items
 12086  def _rewrite_3mf_xml_parts
 12113  def _split_3mf_plate_to_3mf
 12154  def _split_3mf_plate_to_stl
 12166  class _JobCancelled
 12173  def _purge_split_jobs
 12181  def _run_split_plates
 12217  def api_split_plates
 12296  def api_split_plates_status
 12307  def api_split_plates_cancel
 12321  def _is_hidden_plate_path
 12325  def _thumb_base_path
 12330  def _has_thumb_on_disk
 12335  def _write_thumb_from_3mf_preview
 12355  def _hide_dir_on_windows
 12364  def _rescan_sources_in_background
 12385  def _expand_multiplate_3mf_for_project
 12444  def _expand_project_file_items
 12465  def api_ui_activity
 12474  def api_get_thumb
 12503  def update_cache_thumb_status
 12523  def _schedule_trailing_thumb_flush
 12535  def _run_trailing_thumb_flush
 12545  def flush_pending_thumb_updates
 12582  def pregenerate_thumbnails_on_startup
 12649  def api_thumb_failures
 12661  def api_check_thumb
 12704  def reconcile_thumbnails_with_disk
 12789  def _journal_entry_can_undo
 12804  def api_journal_list
 12834  def api_journal_undo
 12877  def api_thumb_cancel
 12903  def api_thumb_progress
 12942  def api_thumb_pause
 12953  def api_thumb_summary
 12963  def api_generate_thumb_now
 13002  def api_regen_thumb_batch
 13043  def api_analysis_run
 13051  def api_analyze_now
 13063  def api_get_tags
 13075  def api_create_tag
 13099  def api_update_tag
 13124  def api_delete_tag
 13142  def api_restore_tag
 13167  def api_assign_tags
 13195  def api_assign_tags_bulk_add
 13225  def extract_archive_to_disk
 13297  def scan_local_folder
 13360  def scan_smb_folder_recursive
 13448  def _get_or_create_tag
 13462  def _auto_tag_new_files
 13514  def _source_allowed_exts
 13531  def _filter_files_for_source
 13538  def _drop_disabled_type_files
 13560  def _do_background_scan
 13785  def _auto_scan_scheduler
 13819  def _md5_path
 13829  def _cache_listing_shared
 13855  def _read_cache_for_listing
 13869  def _fold
 13874  def _dir_of
 13886  def _listing_sort_spec
 13892  def _listing_sorted
 13906  def _file_print_columns
 13950  def api_file_print_columns
 13964  def _enrich_listing_page
 14013  def _listing_visible
 14018  def _is_bigprint_entry
 14025  def _listing_bp_paths
 14036  def _files_page_fast
 14072  def api_files_summary
 14101  def api_files_lookup
 14133  def api_get_files
 14337  def api_check_changes
 14377  def api_invalidate_cache_route
 14383  def api_scan_status
 14389  def scan_delta
 14411  def api_create_share_link
 14447  def slicer_fetch_file
 14479  def download_shared_file
 14496  def _get_or_create_local_peer_key
 14503  def _get_primary_user_id
 14511  def require_peer_key
 14526  def api_peer_handshake
 14536  def api_peer_receive_file
 14611  class _bulk_source_scope
 14624  def _get_all_source_paths
 14653  def _norm_local
 14660  def _is_under
 14668  def _is_sensitive_local_path
 14689  def _source_root_forbidden
 14713  def _is_server_owner
 14725  def _is_path_within_sources
 14784  def _get_source_root_paths
 14797  def _cleanup_empty_parent_dirs
 14819  def _show_open_with_dialog_windows
 14858  def api_open_file_with
 14897  def api_file_exists
 14955  def api_restore_trash_batch
 14963  def api_restore_trash_batch_core
 15036  def api_rename_file
 15105  def api_find_duplicates
 15152  def _analysis_db_get_many
 15177  def _similar_signature
 15181  def _group_similar
 15200  def _geometric_signatures_match
 15219  def api_find_similar_duplicates
 15316  def api_get_stats
 15458  def api_get_print_history
 15563  def api_delete_print_history
 15581  def api_clear_print_history
 15596  def _sync_print_success_links
 15621  def api_manual_print_history
 15721  def api_printed_files
 15745  def api_print_history_delete_by_file
 15787  def _multiplate_sent_from_parts
 15810  def api_print_history_mark_sent
 15839  def api_print_history_by_file
 15871  def api_rate_print_history
 15912  def api_set_print_history_cost
 15956  def api_get_print_photos
 15986  def api_add_print_photo
 16038  def api_get_print_photo_image
 16057  def api_update_print_photo
 16075  def api_delete_print_photo
 16096  def api_browse_folder
 16118  def api_move_file
 16212  def api_decompress_archive
 16277  def api_archive_extract_entry
 16316  def api_cleanup_archive
 16331  def get_slice_temp_dir
 16345  def _export_reoriented_mesh
 16377  def _slicer_reads_cad_natively
 16385  def _prepare_model_for_slicer
 16417  def _popen_kwargs_silent
 16423  def _slicer_search_roots
 16436  def _find_exe_by_glob
 16447  def _find_exe_in_registry
 16466  def _locate_slicer
 16472  def _macos_search_roots
 16477  def _macos_bundle_executable
 16506  def _find_app_bundle
 16519  def _locate_slicer_macos
 16714  def locate_slicer_by_id
 16740  def _detect_cura
 16778  def detect_installed_slicers
 16814  def get_cached_installed_slicers
 16821  def _parse_duration_to_seconds
 16836  def _seconds_to_result
 16853  def _extract_gcode_from_gcode3mf
 16883  def _filament_length_m_to_weight_g
 16888  def _extract_weight_time_from_gcode_text
 16925  def parse_bambu_orca_gcode3mf
 16932  def parse_slic3r_derived_gcode
 16948  def parse_cura_gcode
 16959  def parse_generic_output
 16969  def _json_profile_type
 16977  def run_silent_slice
 17109  def _slice_cache_set
 17115  def process_slice_estimate_queue
 17220  def detect_platform_from_path
 17232  def _cura_launch_path
 17266  def find_slicer_by_name
 17277  def _clean_scale_pct
 17285  def _slice_estimate_key
 17293  def _attached_gcode_estimate
 17312  def api_request_slice_estimate
 17348  def _get_cached_slice_estimate_seconds
 17357  def api_get_slice_estimate
 17401  def _resolve_slicer_family
 17421  def _profile_fits_family
 17430  def _normalize_hex_colour
 17437  def _assigned_spool_for_files
 17454  def _filament_profiles_with_colour
 17502  def _load_template_3mf_cfg
 17521  def _embed_profiles_for_slicer
 17568  def _build_3mf_with_settings
 17642  def _resolve_slicer_profile_paths
 17711  def _is_resin_printer_row
 17716  def _installed_resin_slicer_value
 17729  def _slicer_for_printer
 17756  def api_slicer_process_profiles
 17787  def _launch_slicer
 17811  def api_send_to_slicer
 18039  def api_slicer_send_batch
 18154  def api_pick_folder
 18174  def api_pick_file
 18199  def api_test_connection
 18266  def _find_covering_source
 18297  def api_create_download_folder
 18459  def api_download_progress
 18474  def api_download_cancel
 18492  def printables_get_model_files
 18530  def printables_get_download_link
 18580  class NexprintError
 18586  def _nexprint_clean_token
 18596  def _nexprint_json
 18620  def _nexprint_auth_strategies
 18630  def nexprint_get_model_files
 18784  def makerworld_get_model_files
 18995  def _makerworld_save_token
 19014  def makerworld_login_step1
 19047  def makerworld_login_step2
 19076  def makerworld_disconnect
 19094  class ModelPageError
 19100  def _is_public_http_url
 19118  def model_page_get_files
 19181  def _cookie_header_to_dict
 19190  def crealitycloud_get_model_files
 19262  def snapmaker_get_model_files
 19333  def _download_model_page_platform
 19439  def _makerworld_token_for_user
 19451  def _makerworld_url_parts
 19466  def _dl_tag
 19474  def _dl_select
 19479  def _dl_target_dir
 19501  def _dl_existing_names
 19509  def _dl_file_name
 19513  def _dl_choices
 19537  def _thingiverse_list_files
 19557  def _dl_account_secret
 19569  def _dl_listing
 19602  def _normalize_download_url
 19612  def api_download_preview
 19657  def api_download_file
 20358  def _ensure_download_folder_registered
 20395  def save_download_history
 20411  def api_get_download_history
 20430  def api_clear_download_history
 20446  def api_get_file_data
 20479  def _follow_model_notes
 20502  def api_model_notes_get
 20517  def api_model_notes_put
 20542  def api_get_favorites
 20562  def api_toggle_favorite
 20600  def api_get_print_queue
 20618  def api_add_to_print_queue
 20653  def api_remove_from_print_queue
 20676  def api_reorder_print_queue
 20700  def api_presence_heartbeat
 20726  def api_presence_active
 20746  def _notif_kind
 20754  def api_get_notifications
 20782  def _register_toast_identity
 20800  def _send_windows_toast
 20825  def _toast_worker
 20835  def _send_native_notification
 20851  def _send_native_notification_now
 20880  def _server_t
 20895  def _webhook_emit
 20916  def _webhook_active
 20927  def _push_notify_async
 20934  def _push_wanted
 20948  def _normalize_dedup_key
 20953  def _dedupe_notifications_once
 20982  def api_create_notification
 21024  def api_mark_notification_read
 21044  def _notif_category
 21066  def _notif_source
 21090  def api_notifications_all
 21123  def api_notifications_clear_read
 21135  def api_mark_all_notifications_read
 21154  def api_delete_notification
 21171  def _project_effective_status
 21183  def api_get_projects
 21225  def api_create_project
 21258  def api_get_project
 21304  def api_update_project
 21335  def api_delete_project
 21371  def api_restore_project
 21404  def api_add_project_files
 21438  def api_update_project_file
 21511  def _acct_redact
 21520  def _acct_log
 21526  def _acct_json_shape
 21534  def _is_latin1
 21542  def _acct_probe
 21579  def _acct_extract_list
 21597  def _acct_deep_items
 21619  def _acct_ts
 21624  def _acct_first
 21632  def _acct_norm_thingiverse
 21650  def _acct_norm_makerworld
 21677  def _acct_norm_generic
 21728  def _acct_token_for
 21749  def _acct_run_candidates
 21787  def _acct_cands
 21835  def _load_mesh_for_conversion
 21933  def _feedback_repo
 21937  def _feedback_relay
 21943  def _feedback_load
 21955  def _feedback_save
 21962  def _feedback_status
 21975  def _feedback_public
 21989  def _gh_headers
 21997  def _feedback_refresh
 22031  def _feedback_find
 22037  def api_feedback_config
 22048  def api_system_modules
 22077  def _redact_secrets
 22091  def _get_ram_info
 22117  def _printers_tech_summary
 22140  def _collect_diagnostic_info
 22224  def build_diagnostic_zip_bytes
 22240  def _log_tail_counts
 22263  def _collect_health_info
 22335  def api_diagnostic_health
 22349  def _work_draft_path
 22358  def api_work_draft
 22400  def _files_manifest
 22407  def api_diagnostic_files
 22433  def api_diagnostic_files_repair
 22458  def api_export_logs
 22470  def api_export_logs_native
 22503  def api_logs_tail
 22543  def api_debug_session_status
 22549  def api_debug_session_enable
 22562  def api_get_settings
 22599  def api_undo_settings
 22613  def api_save_settings
 22732  def load_changelog
 22752  def api_get_suggestions
 22813  def api_onboarding_status
 22847  def api_onboarding_dismiss
 22860  def api_changelog_latest
 22886  def api_changelog_recent
 22907  def api_changelog_seen
 22921  def _update_signature_required
 22930  def _fetch_update_signature
 22948  def _check_update_signature
 22960  def _fetch_expected_sha256
 22991  def _extract_release_notes_for_lang
 23011  def get_current_app_language
 23019  def get_current_version
 23025  def _release_age_minutes
 23034  def check_for_updates
 23140  def _find_real_content_dir
 23152  def _ps_quote
 23156  def _build_windows_relay_batch
 23218  def _unix_guard_prepare
 23230  def _sh_quote
 23234  def _unix_guard_check_block
 23264  def _version_from_name
 23275  def _git_binary
 23286  def _is_git_install
 23293  def _git_env
 23302  def _git_run
 23307  def _git_permission_hint
 23324  def _write_git_update_marker
 23332  def _git_self_update
 23418  def install_update
 23727  def _update_private_dir
 23737  def _update_url_allowed
 23745  def _update_forbidden
 23759  def _update_file_sha256
 23767  def download_update
 23826  def _check_for_updates_cached
 23839  def _repair_smb_sources
 23855  def _prewarm_update_check
 23864  def api_check_update
 23888  def api_get_version
 23897  def api_download_update
 23943  def api_install_update
 23972  def api_update_last_failure
 23981  def api_update_last_failure_dismiss
 23988  def api_get_printers
 24009  def _extract_bed_config
 24028  def api_add_printer
 24090  def api_discover_printers
 24133  def _klipper_fetch_job_thumbnail
 24153  def api_printer_job_thumb
 24181  def api_printer_status
 24236  def api_printer_upload
 24267  def api_printer_set_brand
 24291  def api_printer_set_power
 24320  def api_printer_camera_stream
 24365  def api_edit_printer
 24452  def api_delete_printer
 24475  def _bambuddy_base
 24489  def _bambuddy_get
 24496  def _bambuddy_clean_config
 24513  def _bambuddy_printer_id
 24520  def _bambuddy_status
 24574  def api_bambuddy_printers
 24607  def api_printer_camera_bambuddy
 24639  def _resolve_printer_camera
 24793  def _ensure_v086_tables
 24836  def _printer_status_cached
 24854  def _extract_jpeg
 24863  def _grab_mjpeg_frame
 24886  def _timelapse_grab_frame
 24956  def _compute_quality_drift
 25010  def api_printer_camera
 25027  def _fetch_moonraker_total_print_hours
 25041  def _serialize_maintenance_task
 25078  def api_printer_maintenance_list
 25135  def api_printer_maintenance_create
 25174  def api_printer_maintenance_reset
 25214  def api_printer_maintenance_update
 25253  def api_printer_maintenance_delete
 25271  def api_printer_add_hours
 25297  def api_printer_maintenance_due
 25346  def _ensure_workshop_tables
 25389  def _least_loaded_printer
 25403  def _num
 25428  def _cleanup_before_exit
 25456  def _desktop_relaunch_command
 25473  def _windows_relaunch_batch
 25489  def _spawn_windows_relay
 25512  def _spawn_direct_relaunch
 25531  def _spawn_delayed_relaunch
 25554  def api_quit_app
 25590  def api_save_cache
 25636  def _visual_ollama_opts
 25641  def _visual_local_check
 25646  def _material_ref_block
 25651  def _autofill_actual_print_time
 25689  def _sosprint_status_with_timeout
 25703  def _sosprint_printer_env_block
 25826  def api_sos_print_gcode_analyze
 25864  def api_ollama_sos_print_questions
 25980  def api_ollama_sos_print_next_question
 26203  def _prepare_sosprint_photo_b64
 26215  def _save_sosprint_conversation_photo
 26233  def api_ollama_sos_print
 26461  def _sosprint_serialize_conversation
 26500  def api_sos_print_conversations_list
 26523  def api_sos_print_conversation_get
 26532  def api_sos_print_conversation_delete
 26560  def api_sos_print_conversation_photo
 26582  def api_sos_print_conversation_add_photo
 26607  def api_sos_print_conversation_resolve
 26639  def api_sos_print_conversation_reopen
 26649  def api_ollama_semantic_search
 26769  def _analyze_mesh_for_recommendation
 26803  def _get_profile_success_stats
 26845  def _build_slim_profiles_with_history
 26857  def _resolve_recommended_profile_id
 26867  def _profile_matches_printer
 26873  def _filter_profiles_by_selection
 26885  def _find_selected_filament_profile
 26896  def _build_filament_context_note
 26914  def _format_duration_fr
 26920  def _estimate_print_seconds
 26958  def _build_process_filament_note
 26977  def api_ollama_recommend_profile
 27098  def _pack_footprints_shelf
 27133  def _pack_footprints
 27161  def _get_polygon_footprint
 27170  def _pack_polygons
 27228  def api_nesting_arrange
 27331  def api_ollama_recommend_profile_batch
 27421  def _get_spoolman_slots
 27426  def _slot_usable_g
 27435  def _slot_needs_spool_change
 27441  def _get_spool_remaining_g
 27465  def _check_restock_for_files
 27506  def api_ai_restock_check
 27518  def _get_required_weight_for_file
 27554  def _compute_estimated_cost
 27631  def _get_material_for_file
 27652  def _compute_eco_estimate
 27694  def api_eco_estimate
 27705  def _get_bambu_ams_slots
 27744  def _get_manual_filament_slots
 27804  def _tigertag_lookup_email
 27846  def _tigertag_login_throttled
 27860  def tigertag_password_login
 27926  def _tigertag_server_extra_roots
 27950  def _tigertag_studio_platform_bases
 27960  def _tigertag_studio_candidate_roots
 27988  def _tigertag_studio_scan_tokens
 28069  def tigertag_auto_detect_studio
 28151  def api_filament_spools
 28210  def _shop_site_key
 28222  def _load_ofd_shops
 28236  def _merge_ofd_shops
 28260  def load_useful_links
 28264  def _load_useful_links_base
 28285  def api_links
 28304  def _low_stock_thresholds
 28318  def _is_low_stock
 28327  def _spool_search_query
 28338  def _brand_key
 28343  def _shop_brand_aliases
 28360  def _shop_matches_brand
 28378  def _brand_shop_query
 28393  def _spool_buy_info
 28428  def api_filament_buy_links
 28469  def _prev_month
 28477  def _report_period_bounds
 28495  def _monthly_report_data
 28503  def _report_data_range
 28566  def api_report_monthly
 28585  def api_report_period
 28611  def build_report_pdf_bytes
 28693  def api_report_export
 28706  def api_report_export_native
 28740  def api_spool_report
 28797  def _model_ref_from_url
 28812  def _parse_remote_dt
 28829  def _fingerprint
 28834  def _printables_fetch_state
 28868  def _makerworld_fetch_state
 28893  def _thingiverse_fetch_state
 28913  def _insert_notification_once
 28929  def _model_updates_collect
 28949  def _thingiverse_token_for
 28963  def _check_one_model_update
 29029  def _model_updates_run
 29060  def api_model_updates_check
 29074  def api_model_updates_list
 29101  def api_model_updates_dismiss
 29122  def _append_stock_aware_warnings
 29203  def _filament_info_for_file
 29268  def _shop_norm
 29273  def _shop_tokens
 29277  def _hex_to_color_group
 29309  def _build_spool_spec
 29338  def _eval_product
 29359  def _shop_http_get
 29370  def _shop_platform
 29384  def _shop_origin
 29390  def _shop_base
 29400  def _price_str
 29408  def _shop_search_shopify
 29441  def _html_text
 29446  def _prestashop_parse_html
 29468  def _page_availability
 29480  def _shop_search_prestashop
 29528  def _shop_search_woocommerce
 29553  def _check_shop
 29585  def load_filament_shops
 29598  def _search_spool_in_shops
 29727  def api_filament_shop_availability
 29741  def api_filament_low_stock
 29801  def _restock_threshold_g
 29809  def _restock_key
 29813  def _restock_collect_spools
 29858  def _restock_forecast_days
 29866  def _forecast_daily_use
 29905  def api_filament_restock
 29974  def api_filament_restock_flag
 30001  def api_filament_restock_snooze
 30028  def _bed_fit
 30046  def _append_bed_fit_warnings
 30100  def api_pre_print_check
 30193  def api_filament_compatibility
 30263  def _slot_matches_material
 30275  def api_filament_printable_files
 30325  def api_filament_printable_now
 30398  def api_list_tigertag_spools
 30446  def _spool_import_norm
 30452  def _spool_import_color_hex
 30477  def _spool_import_read_table
 30515  def _spool_import_to_float
 30528  def _spool_import_cell_text
 30538  def _spool_import_parse
 30605  def api_manual_spools_import_preview
 30627  def api_manual_spools_import
 30670  def _consume_filament_slot
 30693  def get_local_ip
 30744  def api_slicers_installed
 30758  def api_slicers_discover
 30792  def api_slicers_discover_decline
 30800  def pwa_manifest
 30835  def api_network_info
 30848  def api_ping
 30876  def get_remote_state
 30881  def _set_remote_state
 30886  def _get_cloudflared_path
 30919  def start_remote_access
 31022  def restart_remote_access
 31028  def _kill_orphan_cloudflared
 31051  def stop_remote_access
 31071  def api_qrcode
 31141  def api_remote_access
 31151  def api_remote_access_toggle
 31173  def _remote_start_kwargs
 31181  def _normalize_custom_remote_url
 31209  def api_remote_access_custom
 31231  def api_remote_access_disable_custom
 31248  def api_remote_access_configure
 31276  def api_remote_access_disable_fixed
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
| `modules/slicer_project.py` | 750 | Stellio — projet 3MF temporaire pour l'envoi au slicer. | — |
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
| `interface/suite.js` | 1790 |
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
   989  plateEditor
  1261  refreshSvgLibNav
  1270  svglFiltered
  1275  svglCard
  1285  svglPaint
  1295  svglOpenInPlugin
  1302  svglEditName
  1322  svglEditTags
  1478  serverEdition
  1480  build
  1483  addReset
  1498  show
  1513  onShow
  1522  onShowPlugins
  1531  open
  1548  pvTheme
  1553  pvPost
  1554  pvApi
  1576  pvOpenPlugin
  1595  stOpenFileInPlugin
  1603  renderFilePluginActions
  1670  busyRunning
  1704  showPluginNews
  1716  openPluginView
  1733  paintPluginNav
  1739  refreshPluginNav
  1749  wirePluginNav
  1761  applyHostFeatures
  1787  registerTab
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
| `tests/` | tests Pytest (API, navigateur avec Playwright) et vérifications du relais en Node (`*.mjs`) | 160 |
| `tools/` | outils de maintenance (génération de cartes, signature de plugins, notes de version, démarrage à blanc) | 453 |
| `sdk/` | SDK Python et JavaScript de l'API publique | 15 |
| `browser-extension/` | extension « Envoyer vers Stellio » (Chrome, Edge, Firefox) | 9 |
| `relay/` | relais Cloudflare Worker des signalements (issues GitHub) et nettoyage des pièces jointes | 5 |
| `apk-src/` | application Android compagnon (Java) | 22 |
| `packaging/` | lanceur et fichiers de construction des installateurs | 3 |
| `docs/` | documentation (architecture, sécurité, API, plugins, confidentialité, traductions du README) | 265 |
| `.github/` | workflows de construction, de signature et de publication | 14 |

Tests : 149 fichiers `tests/test_*.py`. Instantané des routes : `docs/routes.json` (`python tests/route_contract.py --update` après un ajout de route).
