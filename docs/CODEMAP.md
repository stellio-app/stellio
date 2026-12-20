# CODEMAP — Stellio v1.4.4

Carte de navigation du code, **générée** par `tools/gen_codemap.py` (numéros de ligne exacts pour cette version). Ne pas la modifier à la main : relancer le script. L'ancienne carte rédigée à la main (jusqu'à la 1.0.7, numéros de ligne périmés) est conservée dans `docs/CODEMAP-historique.md`.

## 1. Vue d'ensemble

| Élément | Fichier | Lignes |
|---|---|---|
| Serveur Flask (routes, base SQLite, services) | `main.py` | 31039 |
| Interface (une seule page) | `interface/index.html` | 6070 |
| Logique de l'interface | `interface/script.js` | 30238 |
| Styles | `interface/style.css` | 11519 |

- Version : `CURRENT_VERSION = "1.4.4"` (`main.py` l.22072).
- Pas de framework front : les pages sont des `<div class="page" id="page-*">` affichées/masquées, les fenêtres ont l'id `modal-*`.
- Toutes les chaînes de l'interface passent par l'i18n (`languages/*.json`, `data-i18n` / `I18N.t`).

## 2. `main.py` — routes

| Ligne | Méthodes | Chemin | Fonction |
|---|---|---|---|
| 6127 | POST | `/api/csp-report` | `api_csp_report` |
| 9611 | POST | `/api/files/analyze` | `api_analyze_file` |
| 9703 | GET | `/` | `index` |
| 9703 | GET | `/index.html` | `index` |
| 9708 | GET | `/script.js` | `ui_script` |
| 9713 | GET | `/paged.js` | `ui_paged_script` |
| 9718 | GET | `/v113.js` | `ui_v113_script` |
| 9724 | GET | `/planning.js` | `ui_planning_script` |
| 9731 | GET | `/suite.js` | `suite_js` |
| 9736 | GET | `/assistant.js` | `ui_assistant_script` |
| 9741 | GET | `/api_tokens.js` | `ui_api_tokens_script` |
| 9746 | GET | `/loginlog.js` | `ui_loginlog_script` |
| 9751 | GET | `/trace.js` | `ui_trace_script` |
| 9755 | GET | `/management.js` | `ui_management_script` |
| 9759 | GET | `/filament_tags.js` | `ui_filament_tags_script` |
| 9764 | GET | `/style.css` | `ui_style` |
| 9769 | GET | `/sw.js` | `ui_service_worker` |
| 9829 | GET | `/api/auth/first-launch` | `api_first_launch` |
| 9885 | POST | `/api/auth/register` | `api_register` |
| 9941 | POST | `/api/auth/login` | `api_login` |
| 9989 | POST | `/api/auth/logout` | `api_logout` |
| 9996 | GET | `/api/auth/me` | `api_me` |
| 10016 | POST | `/api/auth/first-login` | `api_first_login` |
| 10054 | GET | `/api/auth/accounts` | `api_accounts_list` |
| 10070 | POST | `/api/auth/accounts` | `api_accounts_create` |
| 10107 | GET | `/api/auth/guests` | `api_guests_list` |
| 10122 | POST | `/api/auth/guests` | `api_guests_create` |
| 10146 | PUT | `/api/auth/guests/<int:guest_id>` | `api_guests_update` |
| 10167 | DELETE | `/api/auth/guests/<int:guest_id>` | `api_guests_delete` |
| 10183 | GET | `/api/auth/security-question` | `api_get_security_question` |
| 10201 | POST | `/api/auth/recovery-code/regenerate` | `api_regenerate_recovery_code` |
| 10221 | POST | `/api/auth/reset-with-recovery` | `api_reset_with_recovery` |
| 10268 | GET | `/api/app-config` | `api_app_config` |
| 10278 | GET | `/api/sources` | `api_get_sources` |
| 10357 | GET | `/api/sources/status` | `api_sources_status` |
| 10411 | GET | `/api/sources/suggestions` | `api_source_suggestions` |
| 10463 | POST | `/api/sources` | `api_add_source` |
| 10505 | POST | `/api/sources/drop` | `api_add_sources_from_drop` |
| 10576 | POST | `/api/files/upload-drop` | `api_upload_dropped_files` |
| 10656 | PUT | `/api/sources/<int:source_id>` | `api_update_source` |
| 10709 | DELETE | `/api/sources/<int:source_id>` | `api_delete_source` |
| 10783 | GET | `/api/accounts` | `api_get_accounts` |
| 10801 | GET | `/api/accounts/<platform>` | `api_get_account` |
| 10824 | GET | `/api/accounts/<platform>/key` | `api_get_account_key` |
| 10848 | POST | `/api/accounts/thingiverse/validate` | `validate_thingiverse_account` |
| 10935 | POST | `/api/accounts` | `api_save_account` |
| 11113 | POST | `/api/accounts/nexprint/browser-login` | `api_nexprint_browser_login` |
| 11196 | GET | `/api/accounts/nexprint/browser-login/status` | `api_nexprint_browser_login_status` |
| 11368 | POST | `/api/accounts/<platform>/browser-login` | `api_platform_browser_login` |
| 11475 | GET | `/api/accounts/<platform>/browser-login/status` | `api_platform_browser_login_status` |
| 11484 | POST | `/api/accounts/printables` | `api_save_printables_account` |
| 11508 | DELETE | `/api/accounts/<platform>` | `api_delete_account` |
| 11582 | GET | `/api/file/mesh` | `api_file_mesh` |
| 11721 | GET | `/api/file/plate-count` | `api_file_plate_count` |
| 11958 | POST | `/api/files/split-plates` | `api_split_plates` |
| 12037 | GET | `/api/files/split-plates/<job_id>` | `api_split_plates_status` |
| 12048 | POST | `/api/files/split-plates/<job_id>/cancel` | `api_split_plates_cancel` |
| 12206 | POST | `/api/ui/activity` | `api_ui_activity` |
| 12215 | GET | `/api/thumb` | `api_get_thumb` |
| 12390 | GET | `/api/thumb/failures` | `api_thumb_failures` |
| 12402 | POST | `/api/thumb/check` | `api_check_thumb` |
| 12545 | GET | `/api/journal` | `api_journal_list` |
| 12575 | POST | `/api/journal/undo` | `api_journal_undo` |
| 12618 | POST | `/api/thumb/cancel` | `api_thumb_cancel` |
| 12644 | GET | `/api/thumb/progress` | `api_thumb_progress` |
| 12683 | POST | `/api/thumb/pause` | `api_thumb_pause` |
| 12694 | GET | `/api/thumb/summary` | `api_thumb_summary` |
| 12704 | POST | `/api/thumb/generate-now` | `api_generate_thumb_now` |
| 12743 | POST | `/api/thumb/regen-batch` | `api_regen_thumb_batch` |
| 12784 | POST | `/api/analysis/run` | `api_analysis_run` |
| 12792 | POST | `/api/files/analyze-now` | `api_analyze_now` |
| 12804 | GET | `/api/tags` | `api_get_tags` |
| 12816 | POST | `/api/tags` | `api_create_tag` |
| 12840 | PUT | `/api/tags/<int:tag_id>` | `api_update_tag` |
| 12865 | DELETE | `/api/tags/<int:tag_id>` | `api_delete_tag` |
| 12883 | POST | `/api/tags/restore` | `api_restore_tag` |
| 12908 | POST | `/api/files/tags` | `api_assign_tags` |
| 12936 | POST | `/api/files/tags/bulk-add` | `api_assign_tags_bulk_add` |
| 13691 | GET | `/api/files/print-columns` | `api_file_print_columns` |
| 13813 | GET | `/api/files/summary` | `api_files_summary` |
| 13842 | POST | `/api/files/lookup` | `api_files_lookup` |
| 13874 | GET | `/api/files` | `api_get_files` |
| 14078 | GET | `/api/files/changes` | `api_check_changes` |
| 14118 | POST | `/api/files/invalidate-cache` | `api_invalidate_cache_route` |
| 14124 | GET | `/api/scan/status` | `api_scan_status` |
| 14130 | GET | `/api/scan/delta` | `scan_delta` |
| 14152 | POST | `/api/files/share` | `api_create_share_link` |
| 14188 | GET | `/api/slicer-fetch/<token>/<path:fname>` | `slicer_fetch_file` |
| 14220 | GET | `/share/<token>` | `download_shared_file` |
| 14267 | GET | `/api/peer/handshake` | `api_peer_handshake` |
| 14277 | POST | `/api/peer/receive-file` | `api_peer_receive_file` |
| 14516 | POST | `/api/files/open-with` | `api_open_file_with` |
| 14555 | GET | `/api/files/exists` | `api_file_exists` |
| 14613 | POST | `/api/files/restore-batch` | `api_restore_trash_batch` |
| 14694 | POST | `/api/files/rename` | `api_rename_file` |
| 14763 | GET | `/api/files/duplicates` | `api_find_duplicates` |
| 14877 | GET | `/api/files/duplicates/similar` | `api_find_similar_duplicates` |
| 14974 | GET | `/api/stats` | `api_get_stats` |
| 15116 | GET | `/api/print-history` | `api_get_print_history` |
| 15221 | DELETE | `/api/print-history/<int:entry_id>` | `api_delete_print_history` |
| 15239 | DELETE | `/api/print-history/clear` | `api_clear_print_history` |
| 15279 | POST | `/api/print-history/manual` | `api_manual_print_history` |
| 15379 | GET | `/api/printed-files` | `api_printed_files` |
| 15403 | DELETE | `/api/print-history/by-file` | `api_print_history_delete_by_file` |
| 15468 | POST | `/api/print-history/sent` | `api_print_history_mark_sent` |
| 15497 | GET | `/api/print-history/by-file` | `api_print_history_by_file` |
| 15529 | POST | `/api/print-history/<int:entry_id>/rate` | `api_rate_print_history` |
| 15570 | POST | `/api/print-history/<int:entry_id>/cost` | `api_set_print_history_cost` |
| 15614 | GET | `/api/print-photos` | `api_get_print_photos` |
| 15644 | POST | `/api/print-photos` | `api_add_print_photo` |
| 15696 | GET | `/api/print-photos/<int:photo_id>/image` | `api_get_print_photo_image` |
| 15715 | PATCH | `/api/print-photos/<int:photo_id>` | `api_update_print_photo` |
| 15733 | DELETE | `/api/print-photos/<int:photo_id>` | `api_delete_print_photo` |
| 15754 | POST | `/api/browse-folder` | `api_browse_folder` |
| 15776 | POST | `/api/files/move` | `api_move_file` |
| 15870 | POST | `/api/files/decompress` | `api_decompress_archive` |
| 15935 | POST | `/api/archive/extract-entry` | `api_archive_extract_entry` |
| 15974 | POST | `/api/files/cleanup-archive` | `api_cleanup_archive` |
| 16937 | POST | `/api/slicer/pre-slice-estimate` | `api_request_slice_estimate` |
| 16982 | GET | `/api/slicer/pre-slice-estimate` | `api_get_slice_estimate` |
| 17271 | GET | `/api/slicer/process-profiles` | `api_slicer_process_profiles` |
| 17304 | POST | `/api/slicer/send` | `api_send_to_slicer` |
| 17517 | POST | `/api/slicer/send-batch` | `api_slicer_send_batch` |
| 17627 | POST | `/api/picker/folder` | `api_pick_folder` |
| 17647 | POST | `/api/picker/file` | `api_pick_file` |
| 17672 | POST | `/api/test-connection` | `api_test_connection` |
| 17768 | POST | `/api/download/create-folder` | `api_create_download_folder` |
| 17930 | GET | `/api/download/progress/<int:download_id>` | `api_download_progress` |
| 17945 | POST | `/api/download/cancel/<int:download_id>` | `api_download_cancel` |
| 18485 | POST | `/api/accounts/makerworld/login` | `makerworld_login_step1` |
| 18518 | POST | `/api/accounts/makerworld/verify` | `makerworld_login_step2` |
| 18547 | DELETE | `/api/accounts/makerworld/disconnect` | `makerworld_disconnect` |
| 19083 | POST | `/api/download/preview` | `api_download_preview` |
| 19128 | POST | `/api/download` | `api_download_file` |
| 19880 | GET | `/api/download-history` | `api_get_download_history` |
| 19899 | DELETE | `/api/download-history/clear` | `api_clear_download_history` |
| 19915 | GET | `/api/file/data` | `api_get_file_data` |
| 19971 | GET | `/api/model-notes` | `api_model_notes_get` |
| 19986 | PUT | `/api/model-notes` | `api_model_notes_put` |
| 20011 | GET | `/api/favorites` | `api_get_favorites` |
| 20031 | POST | `/api/favorites` | `api_toggle_favorite` |
| 20069 | GET | `/api/print-queue` | `api_get_print_queue` |
| 20087 | POST | `/api/print-queue` | `api_add_to_print_queue` |
| 20122 | DELETE | `/api/print-queue` | `api_remove_from_print_queue` |
| 20145 | POST | `/api/print-queue/reorder` | `api_reorder_print_queue` |
| 20169 | POST | `/api/presence/heartbeat` | `api_presence_heartbeat` |
| 20195 | GET | `/api/presence/active` | `api_presence_active` |
| 20223 | GET | `/api/notifications` | `api_get_notifications` |
| 20451 | POST | `/api/notifications` | `api_create_notification` |
| 20493 | POST | `/api/notifications/<int:notif_id>/read` | `api_mark_notification_read` |
| 20559 | GET | `/api/notifications/all` | `api_notifications_all` |
| 20592 | POST | `/api/notifications/clear-read` | `api_notifications_clear_read` |
| 20604 | POST | `/api/notifications/read-all` | `api_mark_all_notifications_read` |
| 20623 | DELETE | `/api/notifications/<int:notif_id>` | `api_delete_notification` |
| 20652 | GET | `/api/projects` | `api_get_projects` |
| 20694 | POST | `/api/projects` | `api_create_project` |
| 20727 | GET | `/api/projects/<int:project_id>` | `api_get_project` |
| 20773 | PUT | `/api/projects/<int:project_id>` | `api_update_project` |
| 20804 | DELETE | `/api/projects/<int:project_id>` | `api_delete_project` |
| 20840 | POST | `/api/projects/restore` | `api_restore_project` |
| 20873 | POST | `/api/projects/<int:project_id>/files` | `api_add_project_files` |
| 20907 | PUT | `/api/projects/<int:project_id>/files` | `api_update_project_file` |
| 21493 | GET | `/api/feedback/config` | `api_feedback_config` |
| 21504 | GET | `/api/system/modules` | `api_system_modules` |
| 21791 | GET | `/api/diagnostic/health` | `api_diagnostic_health` |
| 21803 | GET | `/api/logs/export` | `api_export_logs` |
| 21815 | POST | `/api/logs/export-native` | `api_export_logs_native` |
| 21848 | GET | `/api/logs/tail` | `api_logs_tail` |
| 21888 | GET | `/api/debug/session` | `api_debug_session_status` |
| 21894 | POST | `/api/debug/enable` | `api_debug_session_enable` |
| 21907 | GET | `/api/settings` | `api_get_settings` |
| 21942 | POST | `/api/settings/undo` | `api_undo_settings` |
| 21956 | POST | `/api/settings` | `api_save_settings` |
| 22096 | GET | `/api/suggestions` | `api_get_suggestions` |
| 22157 | GET | `/api/onboarding/status` | `api_onboarding_status` |
| 22191 | POST | `/api/onboarding/dismiss` | `api_onboarding_dismiss` |
| 22204 | GET | `/api/changelog/latest` | `api_changelog_latest` |
| 22230 | GET | `/api/changelog/recent` | `api_changelog_recent` |
| 22251 | POST | `/api/changelog/seen` | `api_changelog_seen` |
| 22978 | GET | `/api/update/check` | `api_check_update` |
| 23002 | GET | `/api/update/version` | `api_get_version` |
| 23011 | POST | `/api/update/download` | `api_download_update` |
| 23039 | POST | `/api/update/install` | `api_install_update` |
| 23068 | GET | `/api/update/last-failure` | `api_update_last_failure` |
| 23077 | POST | `/api/update/last-failure/dismiss` | `api_update_last_failure_dismiss` |
| 23084 | GET | `/api/printers` | `api_get_printers` |
| 23124 | POST | `/api/printers` | `api_add_printer` |
| 23186 | GET | `/api/printers/discover` | `api_discover_printers` |
| 23249 | GET | `/api/printers/<int:pid>/job-thumb` | `api_printer_job_thumb` |
| 23277 | GET | `/api/printers/<int:pid>/status` | `api_printer_status` |
| 23332 | POST | `/api/printers/<int:pid>/upload` | `api_printer_upload` |
| 23363 | PUT | `/api/printers/<int:pid>/brand` | `api_printer_set_brand` |
| 23387 | PUT | `/api/printers/<int:pid>/power` | `api_printer_set_power` |
| 23416 | GET | `/api/printers/<int:pid>/camera/stream` | `api_printer_camera_stream` |
| 23461 | PUT | `/api/printers/<int:pid>` | `api_edit_printer` |
| 23548 | DELETE | `/api/printers/<int:pid>` | `api_delete_printer` |
| 23670 | POST | `/api/bambuddy/printers` | `api_bambuddy_printers` |
| 23703 | GET | `/api/printers/<int:pid>/camera/bambuddy` | `api_printer_camera_bambuddy` |
| 24106 | GET | `/api/printers/<int:pid>/camera` | `api_printer_camera` |
| 24174 | GET | `/api/printers/<int:pid>/maintenance` | `api_printer_maintenance_list` |
| 24231 | POST | `/api/printers/<int:pid>/maintenance` | `api_printer_maintenance_create` |
| 24270 | POST | `/api/printers/maintenance/<int:task_id>/reset` | `api_printer_maintenance_reset` |
| 24310 | PUT | `/api/printers/maintenance/<int:task_id>` | `api_printer_maintenance_update` |
| 24349 | DELETE | `/api/printers/maintenance/<int:task_id>` | `api_printer_maintenance_delete` |
| 24367 | POST | `/api/printers/<int:pid>/hours/add` | `api_printer_add_hours` |
| 24393 | GET | `/api/printers/maintenance/due` | `api_printer_maintenance_due` |
| 24590 | POST | `/api/app/quit` | `api_quit_app` |
| 24618 | POST | `/api/app/save-cache` | `api_save_cache` |
| 24854 | POST | `/api/sos-print/gcode/analyze` | `api_sos_print_gcode_analyze` |
| 24892 | POST | `/api/ollama/sos-print/questions` | `api_ollama_sos_print_questions` |
| 25008 | POST | `/api/ollama/sos-print/next-question` | `api_ollama_sos_print_next_question` |
| 25261 | POST | `/api/ollama/sos-print` | `api_ollama_sos_print` |
| 25528 | GET | `/api/sos-print/conversations` | `api_sos_print_conversations_list` |
| 25551 | GET | `/api/sos-print/conversations/<int:conv_id>` | `api_sos_print_conversation_get` |
| 25560 | DELETE | `/api/sos-print/conversations/<int:conv_id>` | `api_sos_print_conversation_delete` |
| 25588 | GET | `/api/sos-print/conversations/photo/<path:filename>` | `api_sos_print_conversation_photo` |
| 25610 | POST | `/api/sos-print/conversations/<int:conv_id>/photo` | `api_sos_print_conversation_add_photo` |
| 25635 | POST | `/api/sos-print/conversations/<int:conv_id>/resolve` | `api_sos_print_conversation_resolve` |
| 25667 | POST | `/api/sos-print/conversations/<int:conv_id>/reopen` | `api_sos_print_conversation_reopen` |
| 25677 | POST | `/api/ollama/semantic-search` | `api_ollama_semantic_search` |
| 26005 | POST | `/api/ollama/recommend-profile` | `api_ollama_recommend_profile` |
| 26256 | POST | `/api/nesting/arrange` | `api_nesting_arrange` |
| 26359 | POST | `/api/ollama/recommend-profile-batch` | `api_ollama_recommend_profile_batch` |
| 26534 | GET | `/api/ai/restock-check` | `api_ai_restock_check` |
| 26722 | GET | `/api/eco/estimate` | `api_eco_estimate` |
| 26888 | POST | `/api/accounts/tigertag/login` | `tigertag_password_login` |
| 27097 | POST | `/api/accounts/tigertag/auto-detect-studio` | `tigertag_auto_detect_studio` |
| 27179 | GET | `/api/filament/spools` | `api_filament_spools` |
| 27313 | GET | `/api/links` | `api_links` |
| 27456 | GET | `/api/filament/buy-links` | `api_filament_buy_links` |
| 27594 | GET | `/api/reports/monthly` | `api_report_monthly` |
| 27613 | GET | `/api/reports/period` | `api_report_period` |
| 27721 | POST | `/api/reports/export` | `api_report_export` |
| 27734 | POST | `/api/reports/export-native` | `api_report_export_native` |
| 27768 | GET | `/api/filament/spool-report` | `api_spool_report` |
| 28088 | POST | `/api/model-updates/check` | `api_model_updates_check` |
| 28102 | GET | `/api/model-updates` | `api_model_updates_list` |
| 28129 | POST | `/api/model-updates/<int:item_id>/dismiss` | `api_model_updates_dismiss` |
| 28755 | GET | `/api/filament/shop-availability` | `api_filament_shop_availability` |
| 28769 | GET | `/api/filament/low-stock` | `api_filament_low_stock` |
| 28933 | GET | `/api/filament/restock` | `api_filament_restock` |
| 29002 | POST | `/api/filament/restock/flag` | `api_filament_restock_flag` |
| 29029 | POST | `/api/filament/restock/snooze` | `api_filament_restock_snooze` |
| 29128 | POST | `/api/files/pre-print-check` | `api_pre_print_check` |
| 29221 | GET | `/api/filament/compatibility` | `api_filament_compatibility` |
| 29303 | GET | `/api/filament/printable-files` | `api_filament_printable_files` |
| 29353 | GET | `/api/filament/printable-now` | `api_filament_printable_now` |
| 29426 | GET | `/api/filament/tigertag` | `api_list_tigertag_spools` |
| 29633 | POST | `/api/filament/manual/import/preview` | `api_manual_spools_import_preview` |
| 29655 | POST | `/api/filament/manual/import` | `api_manual_spools_import` |
| 29772 | GET | `/api/slicers/installed` | `api_slicers_installed` |
| 29786 | GET | `/api/slicers/discover` | `api_slicers_discover` |
| 29820 | POST | `/api/slicers/discover/decline` | `api_slicers_discover_decline` |
| 29828 | GET | `/manifest.json` | `pwa_manifest` |
| 29863 | GET | `/api/network-info` | `api_network_info` |
| 29873 | GET | `/api/ping` | `api_ping` |
| 30096 | GET | `/api/qrcode` | `api_qrcode` |
| 30166 | GET | `/api/remote-access` | `api_remote_access` |
| 30176 | POST | `/api/remote-access/toggle` | `api_remote_access_toggle` |
| 30234 | POST | `/api/remote-access/custom` | `api_remote_access_custom` |
| 30256 | POST | `/api/remote-access/disable-custom` | `api_remote_access_disable_custom` |
| 30273 | POST | `/api/remote-access/configure` | `api_remote_access_configure` |
| 30301 | POST | `/api/remote-access/disable-fixed` | `api_remote_access_disable_fixed` |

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
  2238  def _check_required_modules
  2304  def _modules_report_get
  2314  def _modules_report_background
  2329  def formatSize
  2340  def _setup_rar_tool
  2370  def _setup_ffmpeg_tool
  2419  def load_settings
  2429  def save_settings
  2440  def _get_startup_launch_command
  2451  def _get_startup_launch_args
  2462  def _macos_launch_agent_path
  2465  def _linux_autostart_desktop_path
  2468  def _read_startup_registry_command
  2482  def is_startup_enabled
  2490  def is_startup_minimized
  2504  def set_startup_enabled
  2588  def save_cache_on_exit
  2620  def _cleanup_expired_shares
  2632  def _cleanup_slicer_fetch_links
  2639  def _smb_kwargs_for_path
  2663  def encrypt_password
  2674  def _decrypt_v2
  2682  def decrypt_password
  2730  def _is_encrypted_format
  2733  def _is_legacy_encrypted
  2736  def decrypt_account_secret
  2744  def _safe_int
  2752  def migrate_account_passwords_to_random_iv
  2793  def upgrade_legacy_secrets_to_gcm
  2837  def migrate_printer_api_keys
  2859  def get_db
  2868  def _tags_for_paths
  2884  def init_db
  3273  def migrate_print_history
  3317  def migrate_printer_maintenance
  3350  def migrate_stellio_extras
  3467  def migrate_print_photos
  3481  def migrate_manual_filament_spools
  3513  def migrate_users_recovery_code
  3538  def stamp_schema_version
  3604  def _build_bambu_result_from_state
  3672  class BambuPersistentConnection
  3760  def _ensure_bambu_connection
  3780  def _stop_bambu_connection
  3787  def _generate_bambu_mjpeg_stream
  3852  def _generate_bambu_auto_stream
  3863  def _generate_bambu_rtsp_mjpeg_stream
  3917  def _elegoo_sdcp_discover
  3938  def _elegoo_cc2_serial_from_http
  3953  def _elegoo_cc2_deep_merge
  3961  def _elegoo_cc2_register_ok
  3968  def _elegoo_cc2_discover
  3987  def _hosted
  3997  def _safe_quote_pdf_filename
  4006  def _ensure_quote_columns
  4013  def _migrate_legacy_quote_logo
  4019  def _discover_usb_if_loaded
  4024  def _discover_bambu_ssdp
  4071  def _sdcp_is_resin
  4081  def _discover_photon
  4124  def _discover_elegoo_broadcast
  4197  def _discover_flashforge
  4236  def _get_all_lan_prefixes
  4255  def _scan_lan_for_printers
  4342  def _build_elegoo_sdcp_result
  4366  class ElegooSDCPConnection
  4503  def _ensure_elegoo_sdcp_connection
  4523  def _stop_elegoo_sdcp_connection
  4530  def _build_creality_result
  4565  class CrealityConnection
  4650  def _ensure_creality_connection
  4665  def _stop_creality_connection
  4672  def _build_flashforge_result
  4695  class FlashForgePersistentConnection
  4770  def _ensure_flashforge_connection
  4790  def _stop_flashforge_connection
  4807  def _klipper_gcode_meta
  4833  def _klipper_gcode_bounds
  4840  def _build_elegoo_cc2_result
  4868  class ElegooCC2Connection
  5011  def _ensure_elegoo_cc2_connection
  5036  def _fetch_klipper_spoolman_active_spool
  5072  def _stop_elegoo_cc2_connection
  5086  def _clean_external_url
  5102  def _printers_ext_reload
  5129  def _local_printer_reachable
  5144  def _pbase
  5155  def _pbase_is_external
  5159  def _extra_printer_port
  5167  class PrinterManager
  5653  def parse_printer_config
  5672  def is_first_launch
  5680  def hash_pw
  5685  def _scrypt_hex
  5688  def hash_pw_strong
  5692  def verify_pw_strong
  5713  def _is_legacy_hash
  5722  def generate_recovery_code
  5729  def normalize_answer
  5732  def hash_answer
  5735  def verify_answer
  5738  def login_required
  5756  def _block_source_files
  5780  def _request_is_https
  5790  class _AutoSecureSessionInterface
  5803  def _desktop_url
  5810  def _own_ip_addresses
  5835  def _browser_blocked_response
  5854  def _is_extension_origin
  5859  def _extension_cors_preflight
  5872  def _extension_cors_headers
  5880  def _desktop_only_guard
  5904  def _desktop_only_cookie
  5911  def _csrf_protect
  5956  def _is_viewer
  5959  def _viewer_sanitize
  5968  def _viewer_guard
  6008  def _gzip_big_json
  6036  def _gzip_static_files
  6076  def _set_security_headers
  6127  def api_csp_report
  6140  def _handle_payload_too_large
  6144  def _handle_internal_error
  6154  def _step_to_trimesh
  6183  def _amf_to_trimesh
  6258  def _stl_huge_limit
  6273  class ModelTooLargeError
  6277  def _stl_is_huge
  6287  def _stl_binary_count
  6304  def _stl_looks_ascii
  6309  def _stl_is_ascii
  6322  def _stl_ascii_chunks
  6366  def _stl_iter_chunks
  6385  def stl_stream_stats
  6406  def stl_cluster_decimate
  6444  def _check_mesh_fits_in_memory
  6459  def load_model_mesh
  6498  class UnsafeArchiveError
  6501  def _assert_safe_member_path
  6518  def _assert_archive_limits
  6524  def _assert_member_sizes
  6531  def safe_extract_zip
  6539  def safe_extract_tar
  6557  def safe_extract_rar
  6567  def safe_extract_7z
  6581  def is_virtual_archive_path
  6584  def split_virtual_archive_path
  6588  def read_archive_entry_bytes
  6609  def get_cache_key
  6613  def load_file_cache
  6640  def _read_cache_json_safe
  6661  def _atomic_replace
  6679  def save_file_cache
  6707  def note_deleted_paths
  6719  def drop_recently_deleted
  6739  def invalidate_cache
  6747  def _migrate_file_cache_schema
  6819  def _backfill_multiplate_tags
  6881  def _norm_source_path
  6885  def _cache_add_downloaded_file
  6949  def _invalidate_cache_after_download
  6961  def mark_download_complete_and_refresh_thumbnail
  6979  def process_generation_queue
  7184  def _get_transformed_scene_geometries
  7204  def _concatenate_filtering_outliers
  7242  def _parse_3mf_plate_object_ids
  7274  def get_3mf_plate_count
  7283  def _plate_count_memoized
  7296  def _hex_to_rgb
  7307  def _decode_paint_state
  7341  def _read_3mf_color_context
  7388  def _read_3mf_material_groups
  7406  def _export_colored_stl
  7430  def _fast_parse_mesh_block
  7493  def _resolve_3mf_plate_mesh
  7830  def load_3mf_mesh
  7972  def _build_multiplate_overview_mesh
  8037  def create_fallback_thumbnail
  8075  def _draw_fallback_cube
  8090  def _thumb_base_rgb
  8101  def _clean_preview_background
  8135  def _prusa_mono_filament_rgb
  8155  def _extract_3mf_embedded_preview
  8205  def _extract_3mf_plate_montage
  8272  def _consume_thumb_timeout
  8281  def _live_thumb_ghosts
  8288  def _render_cancelled
  8293  def _wait_for_thumb_ghosts
  8317  def _thumb_sig
  8325  def _thumb_json_load
  8334  def _thumb_json_save
  8344  def _thumb_crash_init
  8364  def _thumb_crashed_before
  8373  def _thumb_inflight_mark
  8388  def _thumb_isolate_all_default
  8403  def _thumb_ui_gate_open
  8407  def _thumb_ui_gate_open_later
  8419  def _thumb_ui_gate_wait
  8424  def _thumb_worker_cmd
  8430  def _thumb_crash_record
  8438  def _render_thumb_isolated
  8487  def generate_thumbnail_pyrender
  8567  def _thumb_tmp_path
  8577  def _thumb_tmp_dir
  8588  def _sweep_thumb_tmp
  8611  def _thumb_tmp_space_ok
  8620  def _generate_thumbnail_pyrender_impl
  8905  def _raster_zbuffer
  8976  def _generate_thumbnail_raster
  9083  def _mesh_open_edge_count
  9110  def mesh_really_needs_repair
  9129  def _analysis_hash
  9133  def _analysis_stat
  9141  def analysis_db_get
  9162  def analysis_db_put
  9182  def analyze_3d_file_stored
  9197  def analysis_background_worker
  9260  def thumb_render_migration_worker
  9371  def _record_integrity_hint
  9387  def _take_integrity_hint
  9396  def _analyze_huge_stl
  9417  def _unc_host_unavailable
  9431  def _smb_kwargs_for_any_path
  9449  def analyze_3d_file
  9518  def _flush_analysis_pending
  9542  def _queue_analysis_for_cache
  9563  def get_cached_3d_analysis
  9611  def api_analyze_file
  9695  def _ui_file
  9703  def index
  9708  def ui_script
  9713  def ui_paged_script
  9718  def ui_v113_script
  9724  def ui_planning_script
  9731  def suite_js
  9736  def ui_assistant_script
  9741  def ui_api_tokens_script
  9746  def ui_loginlog_script
  9751  def ui_trace_script
  9755  def ui_management_script
  9759  def ui_filament_tags_script
  9764  def ui_style
  9769  def ui_service_worker
  9780  def _macos_ui_lang
  9792  def _system_ui_lang
  9829  def api_first_launch
  9840  def _check_rate_limit
  9854  def _record_failed_attempt
  9859  def _client_ip
  9862  def _check_ip_rate_limit
  9875  def _record_ip_failure
  9879  def _clear_attempts
  9885  def api_register
  9941  def api_login
  9989  def api_logout
  9996  def api_me
 10006  def _first_login_guard
 10016  def api_first_login
 10040  def _first_account_id
 10045  def _is_account_owner
 10054  def api_accounts_list
 10070  def api_accounts_create
 10107  def api_guests_list
 10122  def api_guests_create
 10146  def api_guests_update
 10167  def api_guests_delete
 10183  def api_get_security_question
 10201  def api_regenerate_recovery_code
 10221  def api_reset_with_recovery
 10268  def api_app_config
 10278  def api_get_sources
 10294  def _network_up
 10318  def _smb_host_reachable
 10330  def _check_one_source_available
 10357  def api_sources_status
 10392  def _count_3d_files
 10411  def api_source_suggestions
 10463  def api_add_source
 10505  def api_add_sources_from_drop
 10576  def api_upload_dropped_files
 10656  def api_update_source
 10709  def api_delete_source
 10783  def api_get_accounts
 10801  def api_get_account
 10824  def api_get_account_key
 10848  def validate_thingiverse_account
 10935  def api_save_account
 11006  def _nexprint_save_token
 11021  def _nexprint_save_credentials
 11037  def _nexprint_load_credentials
 11055  def _nexprint_autofill_js
 11095  def _nexprint_cookie_from_window
 11113  def api_nexprint_browser_login
 11196  def api_nexprint_browser_login_status
 11224  def _host_matches
 11229  def _clean_cookie_header
 11236  def _bl_save_token
 11251  def _bl_save_credentials
 11266  def _bl_load_credentials
 11283  def _bl_autofill_js
 11336  def _bl_scan_jwt
 11346  def _bl_cookies_from_window
 11368  def api_platform_browser_login
 11475  def api_platform_browser_login_status
 11484  def api_save_printables_account
 11508  def api_delete_account
 11523  def _viewer_cache_file
 11536  def _viewer_cache_store
 11568  def _viewer_build_3mf
 11582  def api_file_mesh
 11721  def api_file_plate_count
 11756  def _unique_file_path
 11766  def _rewrite_3mf_model_settings
 11807  def _rewrite_3mf_build_items
 11827  def _rewrite_3mf_xml_parts
 11854  def _split_3mf_plate_to_3mf
 11895  def _split_3mf_plate_to_stl
 11907  class _JobCancelled
 11914  def _purge_split_jobs
 11922  def _run_split_plates
 11958  def api_split_plates
 12037  def api_split_plates_status
 12048  def api_split_plates_cancel
 12062  def _is_hidden_plate_path
 12066  def _thumb_base_path
 12071  def _has_thumb_on_disk
 12076  def _write_thumb_from_3mf_preview
 12096  def _hide_dir_on_windows
 12105  def _rescan_sources_in_background
 12126  def _expand_multiplate_3mf_for_project
 12185  def _expand_project_file_items
 12206  def api_ui_activity
 12215  def api_get_thumb
 12244  def update_cache_thumb_status
 12264  def _schedule_trailing_thumb_flush
 12276  def _run_trailing_thumb_flush
 12286  def flush_pending_thumb_updates
 12323  def pregenerate_thumbnails_on_startup
 12390  def api_thumb_failures
 12402  def api_check_thumb
 12445  def reconcile_thumbnails_with_disk
 12530  def _journal_entry_can_undo
 12545  def api_journal_list
 12575  def api_journal_undo
 12618  def api_thumb_cancel
 12644  def api_thumb_progress
 12683  def api_thumb_pause
 12694  def api_thumb_summary
 12704  def api_generate_thumb_now
 12743  def api_regen_thumb_batch
 12784  def api_analysis_run
 12792  def api_analyze_now
 12804  def api_get_tags
 12816  def api_create_tag
 12840  def api_update_tag
 12865  def api_delete_tag
 12883  def api_restore_tag
 12908  def api_assign_tags
 12936  def api_assign_tags_bulk_add
 12966  def extract_archive_to_disk
 13038  def scan_local_folder
 13101  def scan_smb_folder_recursive
 13189  def _get_or_create_tag
 13203  def _auto_tag_new_files
 13255  def _source_allowed_exts
 13272  def _filter_files_for_source
 13279  def _drop_disabled_type_files
 13301  def _do_background_scan
 13526  def _auto_scan_scheduler
 13560  def _md5_path
 13570  def _cache_listing_shared
 13596  def _read_cache_for_listing
 13610  def _fold
 13615  def _dir_of
 13627  def _listing_sort_spec
 13633  def _listing_sorted
 13647  def _file_print_columns
 13691  def api_file_print_columns
 13705  def _enrich_listing_page
 13754  def _listing_visible
 13759  def _is_bigprint_entry
 13766  def _listing_bp_paths
 13777  def _files_page_fast
 13813  def api_files_summary
 13842  def api_files_lookup
 13874  def api_get_files
 14078  def api_check_changes
 14118  def api_invalidate_cache_route
 14124  def api_scan_status
 14130  def scan_delta
 14152  def api_create_share_link
 14188  def slicer_fetch_file
 14220  def download_shared_file
 14237  def _get_or_create_local_peer_key
 14244  def _get_primary_user_id
 14252  def require_peer_key
 14267  def api_peer_handshake
 14277  def api_peer_receive_file
 14352  class _bulk_source_scope
 14365  def _get_all_source_paths
 14386  def _is_path_within_sources
 14442  def _get_source_root_paths
 14455  def _cleanup_empty_parent_dirs
 14477  def _show_open_with_dialog_windows
 14516  def api_open_file_with
 14555  def api_file_exists
 14613  def api_restore_trash_batch
 14621  def api_restore_trash_batch_core
 14694  def api_rename_file
 14763  def api_find_duplicates
 14810  def _analysis_db_get_many
 14835  def _similar_signature
 14839  def _group_similar
 14858  def _geometric_signatures_match
 14877  def api_find_similar_duplicates
 14974  def api_get_stats
 15116  def api_get_print_history
 15221  def api_delete_print_history
 15239  def api_clear_print_history
 15254  def _sync_print_success_links
 15279  def api_manual_print_history
 15379  def api_printed_files
 15403  def api_print_history_delete_by_file
 15445  def _multiplate_sent_from_parts
 15468  def api_print_history_mark_sent
 15497  def api_print_history_by_file
 15529  def api_rate_print_history
 15570  def api_set_print_history_cost
 15614  def api_get_print_photos
 15644  def api_add_print_photo
 15696  def api_get_print_photo_image
 15715  def api_update_print_photo
 15733  def api_delete_print_photo
 15754  def api_browse_folder
 15776  def api_move_file
 15870  def api_decompress_archive
 15935  def api_archive_extract_entry
 15974  def api_cleanup_archive
 15989  def get_slice_temp_dir
 16003  def _export_reoriented_mesh
 16035  def _slicer_reads_cad_natively
 16043  def _prepare_model_for_slicer
 16075  def _popen_kwargs_silent
 16081  def _slicer_search_roots
 16094  def _find_exe_by_glob
 16105  def _find_exe_in_registry
 16124  def _locate_slicer
 16130  def _macos_search_roots
 16135  def _macos_bundle_executable
 16164  def _find_app_bundle
 16177  def _locate_slicer_macos
 16372  def locate_slicer_by_id
 16398  def _detect_cura
 16436  def detect_installed_slicers
 16472  def get_cached_installed_slicers
 16479  def _parse_duration_to_seconds
 16494  def _seconds_to_result
 16511  def _extract_gcode_from_gcode3mf
 16541  def _filament_length_m_to_weight_g
 16546  def _extract_weight_time_from_gcode_text
 16583  def parse_bambu_orca_gcode3mf
 16590  def parse_slic3r_derived_gcode
 16606  def parse_cura_gcode
 16617  def parse_generic_output
 16627  def _json_profile_type
 16635  def run_silent_slice
 16767  def _slice_cache_set
 16773  def process_slice_estimate_queue
 16878  def detect_platform_from_path
 16890  def find_slicer_by_name
 16902  def _clean_scale_pct
 16910  def _slice_estimate_key
 16918  def _attached_gcode_estimate
 16937  def api_request_slice_estimate
 16973  def _get_cached_slice_estimate_seconds
 16982  def api_get_slice_estimate
 17026  def _resolve_slicer_family
 17046  def _profile_fits_family
 17055  def _normalize_hex_colour
 17062  def _assigned_spool_for_files
 17079  def _filament_profiles_with_colour
 17127  def _embed_profiles_for_slicer
 17161  def _resolve_slicer_profile_paths
 17226  def _is_resin_printer_row
 17231  def _installed_resin_slicer_value
 17244  def _slicer_for_printer
 17271  def api_slicer_process_profiles
 17304  def api_send_to_slicer
 17517  def api_slicer_send_batch
 17627  def api_pick_folder
 17647  def api_pick_file
 17672  def api_test_connection
 17737  def _find_covering_source
 17768  def api_create_download_folder
 17930  def api_download_progress
 17945  def api_download_cancel
 17963  def printables_get_model_files
 18001  def printables_get_download_link
 18051  class NexprintError
 18057  def _nexprint_clean_token
 18067  def _nexprint_json
 18091  def _nexprint_auth_strategies
 18101  def nexprint_get_model_files
 18255  def makerworld_get_model_files
 18466  def _makerworld_save_token
 18485  def makerworld_login_step1
 18518  def makerworld_login_step2
 18547  def makerworld_disconnect
 18565  class ModelPageError
 18571  def _is_public_http_url
 18589  def model_page_get_files
 18652  def _cookie_header_to_dict
 18661  def crealitycloud_get_model_files
 18733  def snapmaker_get_model_files
 18804  def _download_model_page_platform
 18910  def _makerworld_token_for_user
 18922  def _makerworld_url_parts
 18937  def _dl_tag
 18945  def _dl_select
 18950  def _dl_target_dir
 18972  def _dl_existing_names
 18980  def _dl_file_name
 18984  def _dl_choices
 19008  def _thingiverse_list_files
 19028  def _dl_account_secret
 19040  def _dl_listing
 19073  def _normalize_download_url
 19083  def api_download_preview
 19128  def api_download_file
 19829  def _ensure_download_folder_registered
 19864  def save_download_history
 19880  def api_get_download_history
 19899  def api_clear_download_history
 19915  def api_get_file_data
 19948  def _follow_model_notes
 19971  def api_model_notes_get
 19986  def api_model_notes_put
 20011  def api_get_favorites
 20031  def api_toggle_favorite
 20069  def api_get_print_queue
 20087  def api_add_to_print_queue
 20122  def api_remove_from_print_queue
 20145  def api_reorder_print_queue
 20169  def api_presence_heartbeat
 20195  def api_presence_active
 20215  def _notif_kind
 20223  def api_get_notifications
 20251  def _register_toast_identity
 20269  def _send_windows_toast
 20294  def _toast_worker
 20304  def _send_native_notification
 20320  def _send_native_notification_now
 20349  def _server_t
 20364  def _webhook_emit
 20385  def _webhook_active
 20396  def _push_notify_async
 20403  def _push_wanted
 20417  def _normalize_dedup_key
 20422  def _dedupe_notifications_once
 20451  def api_create_notification
 20493  def api_mark_notification_read
 20513  def _notif_category
 20535  def _notif_source
 20559  def api_notifications_all
 20592  def api_notifications_clear_read
 20604  def api_mark_all_notifications_read
 20623  def api_delete_notification
 20640  def _project_effective_status
 20652  def api_get_projects
 20694  def api_create_project
 20727  def api_get_project
 20773  def api_update_project
 20804  def api_delete_project
 20840  def api_restore_project
 20873  def api_add_project_files
 20907  def api_update_project_file
 20980  def _acct_redact
 20989  def _acct_log
 20995  def _acct_json_shape
 21003  def _acct_probe
 21035  def _acct_extract_list
 21053  def _acct_deep_items
 21075  def _acct_ts
 21080  def _acct_first
 21088  def _acct_norm_thingiverse
 21106  def _acct_norm_makerworld
 21133  def _acct_norm_generic
 21184  def _acct_token_for
 21205  def _acct_run_candidates
 21243  def _acct_cands
 21291  def _load_mesh_for_conversion
 21389  def _feedback_repo
 21393  def _feedback_relay
 21399  def _feedback_load
 21411  def _feedback_save
 21418  def _feedback_status
 21431  def _feedback_public
 21445  def _gh_headers
 21453  def _feedback_refresh
 21487  def _feedback_find
 21493  def api_feedback_config
 21504  def api_system_modules
 21533  def _redact_secrets
 21547  def _get_ram_info
 21573  def _printers_tech_summary
 21596  def _collect_diagnostic_info
 21680  def build_diagnostic_zip_bytes
 21696  def _log_tail_counts
 21719  def _collect_health_info
 21791  def api_diagnostic_health
 21803  def api_export_logs
 21815  def api_export_logs_native
 21848  def api_logs_tail
 21888  def api_debug_session_status
 21894  def api_debug_session_enable
 21907  def api_get_settings
 21942  def api_undo_settings
 21956  def api_save_settings
 22076  def load_changelog
 22096  def api_get_suggestions
 22157  def api_onboarding_status
 22191  def api_onboarding_dismiss
 22204  def api_changelog_latest
 22230  def api_changelog_recent
 22251  def api_changelog_seen
 22265  def _fetch_expected_sha256
 22296  def _extract_release_notes_for_lang
 22316  def get_current_app_language
 22324  def get_current_version
 22330  def _release_age_minutes
 22339  def check_for_updates
 22430  def _find_real_content_dir
 22442  def _ps_quote
 22446  def _build_windows_relay_batch
 22508  def _unix_guard_prepare
 22520  def _sh_quote
 22524  def _unix_guard_check_block
 22554  def _version_from_name
 22559  def install_update
 22864  def _update_private_dir
 22874  def _update_url_allowed
 22882  def _update_forbidden
 22896  def _update_file_sha256
 22904  def download_update
 22963  def _check_for_updates_cached
 22978  def api_check_update
 23002  def api_get_version
 23011  def api_download_update
 23039  def api_install_update
 23068  def api_update_last_failure
 23077  def api_update_last_failure_dismiss
 23084  def api_get_printers
 23105  def _extract_bed_config
 23124  def api_add_printer
 23186  def api_discover_printers
 23229  def _klipper_fetch_job_thumbnail
 23249  def api_printer_job_thumb
 23277  def api_printer_status
 23332  def api_printer_upload
 23363  def api_printer_set_brand
 23387  def api_printer_set_power
 23416  def api_printer_camera_stream
 23461  def api_edit_printer
 23548  def api_delete_printer
 23571  def _bambuddy_base
 23585  def _bambuddy_get
 23592  def _bambuddy_clean_config
 23609  def _bambuddy_printer_id
 23616  def _bambuddy_status
 23670  def api_bambuddy_printers
 23703  def api_printer_camera_bambuddy
 23735  def _resolve_printer_camera
 23889  def _ensure_v086_tables
 23932  def _printer_status_cached
 23950  def _extract_jpeg
 23959  def _grab_mjpeg_frame
 23982  def _timelapse_grab_frame
 24052  def _compute_quality_drift
 24106  def api_printer_camera
 24123  def _fetch_moonraker_total_print_hours
 24137  def _serialize_maintenance_task
 24174  def api_printer_maintenance_list
 24231  def api_printer_maintenance_create
 24270  def api_printer_maintenance_reset
 24310  def api_printer_maintenance_update
 24349  def api_printer_maintenance_delete
 24367  def api_printer_add_hours
 24393  def api_printer_maintenance_due
 24442  def _ensure_workshop_tables
 24485  def _least_loaded_printer
 24499  def _num
 24524  def _cleanup_before_exit
 24552  def _desktop_relaunch_command
 24569  def _spawn_delayed_relaunch
 24590  def api_quit_app
 24618  def api_save_cache
 24664  def _visual_ollama_opts
 24669  def _visual_local_check
 24674  def _material_ref_block
 24679  def _autofill_actual_print_time
 24717  def _sosprint_status_with_timeout
 24731  def _sosprint_printer_env_block
 24854  def api_sos_print_gcode_analyze
 24892  def api_ollama_sos_print_questions
 25008  def api_ollama_sos_print_next_question
 25231  def _prepare_sosprint_photo_b64
 25243  def _save_sosprint_conversation_photo
 25261  def api_ollama_sos_print
 25489  def _sosprint_serialize_conversation
 25528  def api_sos_print_conversations_list
 25551  def api_sos_print_conversation_get
 25560  def api_sos_print_conversation_delete
 25588  def api_sos_print_conversation_photo
 25610  def api_sos_print_conversation_add_photo
 25635  def api_sos_print_conversation_resolve
 25667  def api_sos_print_conversation_reopen
 25677  def api_ollama_semantic_search
 25797  def _analyze_mesh_for_recommendation
 25831  def _get_profile_success_stats
 25873  def _build_slim_profiles_with_history
 25885  def _resolve_recommended_profile_id
 25895  def _profile_matches_printer
 25901  def _filter_profiles_by_selection
 25913  def _find_selected_filament_profile
 25924  def _build_filament_context_note
 25942  def _format_duration_fr
 25948  def _estimate_print_seconds
 25986  def _build_process_filament_note
 26005  def api_ollama_recommend_profile
 26126  def _pack_footprints_shelf
 26161  def _pack_footprints
 26189  def _get_polygon_footprint
 26198  def _pack_polygons
 26256  def api_nesting_arrange
 26359  def api_ollama_recommend_profile_batch
 26449  def _get_spoolman_slots
 26454  def _slot_usable_g
 26463  def _slot_needs_spool_change
 26469  def _get_spool_remaining_g
 26493  def _check_restock_for_files
 26534  def api_ai_restock_check
 26546  def _get_required_weight_for_file
 26582  def _compute_estimated_cost
 26659  def _get_material_for_file
 26680  def _compute_eco_estimate
 26722  def api_eco_estimate
 26733  def _get_bambu_ams_slots
 26772  def _get_manual_filament_slots
 26832  def _tigertag_lookup_email
 26874  def _tigertag_login_throttled
 26888  def tigertag_password_login
 26954  def _tigertag_server_extra_roots
 26978  def _tigertag_studio_platform_bases
 26988  def _tigertag_studio_candidate_roots
 27016  def _tigertag_studio_scan_tokens
 27097  def tigertag_auto_detect_studio
 27179  def api_filament_spools
 27238  def _shop_site_key
 27250  def _load_ofd_shops
 27264  def _merge_ofd_shops
 27288  def load_useful_links
 27292  def _load_useful_links_base
 27313  def api_links
 27332  def _low_stock_thresholds
 27346  def _is_low_stock
 27355  def _spool_search_query
 27366  def _brand_key
 27371  def _shop_brand_aliases
 27388  def _shop_matches_brand
 27406  def _brand_shop_query
 27421  def _spool_buy_info
 27456  def api_filament_buy_links
 27497  def _prev_month
 27505  def _report_period_bounds
 27523  def _monthly_report_data
 27531  def _report_data_range
 27594  def api_report_monthly
 27613  def api_report_period
 27639  def build_report_pdf_bytes
 27721  def api_report_export
 27734  def api_report_export_native
 27768  def api_spool_report
 27825  def _model_ref_from_url
 27840  def _parse_remote_dt
 27857  def _fingerprint
 27862  def _printables_fetch_state
 27896  def _makerworld_fetch_state
 27921  def _thingiverse_fetch_state
 27941  def _insert_notification_once
 27957  def _model_updates_collect
 27977  def _thingiverse_token_for
 27991  def _check_one_model_update
 28057  def _model_updates_run
 28088  def api_model_updates_check
 28102  def api_model_updates_list
 28129  def api_model_updates_dismiss
 28150  def _append_stock_aware_warnings
 28231  def _filament_info_for_file
 28296  def _shop_norm
 28301  def _shop_tokens
 28305  def _hex_to_color_group
 28337  def _build_spool_spec
 28366  def _eval_product
 28387  def _shop_http_get
 28398  def _shop_platform
 28412  def _shop_origin
 28418  def _shop_base
 28428  def _price_str
 28436  def _shop_search_shopify
 28469  def _html_text
 28474  def _prestashop_parse_html
 28496  def _page_availability
 28508  def _shop_search_prestashop
 28556  def _shop_search_woocommerce
 28581  def _check_shop
 28613  def load_filament_shops
 28626  def _search_spool_in_shops
 28755  def api_filament_shop_availability
 28769  def api_filament_low_stock
 28829  def _restock_threshold_g
 28837  def _restock_key
 28841  def _restock_collect_spools
 28886  def _restock_forecast_days
 28894  def _forecast_daily_use
 28933  def api_filament_restock
 29002  def api_filament_restock_flag
 29029  def api_filament_restock_snooze
 29056  def _bed_fit
 29074  def _append_bed_fit_warnings
 29128  def api_pre_print_check
 29221  def api_filament_compatibility
 29291  def _slot_matches_material
 29303  def api_filament_printable_files
 29353  def api_filament_printable_now
 29426  def api_list_tigertag_spools
 29474  def _spool_import_norm
 29480  def _spool_import_color_hex
 29505  def _spool_import_read_table
 29543  def _spool_import_to_float
 29556  def _spool_import_cell_text
 29566  def _spool_import_parse
 29633  def api_manual_spools_import_preview
 29655  def api_manual_spools_import
 29698  def _consume_filament_slot
 29721  def get_local_ip
 29772  def api_slicers_installed
 29786  def api_slicers_discover
 29820  def api_slicers_discover_decline
 29828  def pwa_manifest
 29863  def api_network_info
 29873  def api_ping
 29901  def get_remote_state
 29906  def _set_remote_state
 29911  def _get_cloudflared_path
 29944  def start_remote_access
 30047  def restart_remote_access
 30053  def _kill_orphan_cloudflared
 30076  def stop_remote_access
 30096  def api_qrcode
 30166  def api_remote_access
 30176  def api_remote_access_toggle
 30198  def _remote_start_kwargs
 30206  def _normalize_custom_remote_url
 30234  def api_remote_access_custom
 30256  def api_remote_access_disable_custom
 30273  def api_remote_access_configure
 30301  def api_remote_access_disable_fixed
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
| `modules/model_facts.py` | 328 | Stellio — faits sur chaque modèle (1.4.4). | `/api/facts/status`, `/api/facts/build`, `/api/facts/slicer-check` |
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
| `interface/script.js` | 30238 |
| `interface/style.css` | 11519 |
| `interface/suite.js` | 1581 |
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
 19436  window.selectFolderFiles
 19453  updateFolderSelectionBar
 19474  window.sendFolderSelectionToSlicer
 19484  window.clearFolderSelection
 19495  window.testFolderFiles
 19496  window.testBatchSend
 19497  window.testBatchPreview
 19515  loadRepairFiles
 19536  _repairCountLabel
 19540  updateRepairHero
 19557  renderRepairFiles
 19575  scanUnanalyzedFiles
 19625  updateRepairBadge
 19633  showRepairDiff
 19678  window.repairFile
 19723  window.repairAndRegenThumb
 19772  loadConverterFiles
 19787  getConverterFilteredList
 19802  renderConverterFiles
 19834  window.toggleConverterFileSelection
 19842  updateConverterActionState
 19864  window.convertSingleFile
 20247  checkPrinterCompatibility
 20283  displayCompatibilityIndicator
 20333  window.addPrinter
 20428  window.loadBambuddyPrinters
 20449  window.editPrinter
 20517  window.loadStats
 20636  _getRatingReasonLabels
 20648  _renderHistoryCostBadge
 20662  toggleCostEditor
 20685  saveHistoryCost
 20721  _renderHistoryRatingBlock
 20744  _resetHistoryRating
 20759  toggleFailureReasonPicker
 20773  _onFailureReasonChange
 20786  confirmFailureRating
 20796  rateHistoryEntry
 20818  _populateHistoryPlatformFilter
 20831  window.applyHistoryFilters
 20835  window.resetHistoryFilters
 20847  _historyFilterParams
 20860  _historyWeekLabel
 20871  _renderHistoryPager
 20884  window.historyGoToWeek
 20890  window.loadHistory
 21005  _refreshHistoryDay
 21014  _historyTraceChip
 21022  _historyTraceButton
 21030  window.toggleHistoryDay
 21038  _checkHistoryFileExists
 21048  window.viewHistoryFile
 21056  window.reprintHistoryFile
 21065  loadDownloadHistory
 21111  _blinkFileCard
 21131  _resolveLibraryPath
 21141  window.goToFileInLibrary
 21210  window.clearDownloadHistory
 21222  window.deleteHistoryEntry
 21236  window.clearAllHistory
 21253  loadPrinters
 21264  formatDuration
 21274  renderPrinters
 21328  _setupPrinterCardCameras
 21346  _startPrinterCardCamera
 21363  _stopPrinterCardCamera
 21376  _isResin
 21377  _printerOfflineLogoHtml
 21383  _setPrinterCardOffline
 21404  stopAllPrinterCardCameras
 21410  _costElecLabel
 21412  getPrinterIcon
 21420  _renderSpoolChips
 21447  _miniWidgetSuppressed
 21451  _applyMiniWidgetVisibility
 21463  _updateMiniPrinterWidget
 21490  window.dismissMiniPrinterWidget
 21496  window._openMiniWidgetTarget
 21506  _normalizePrintJobName
 21516  _findLibraryFileForPrintJob
 21531  _printJobThumbError
 21537  _updatePrinterCardJob
 21568  initAccountCardsCollapsible
 21597  refreshAllPrinters
 21684  _checkMaintenanceBadge
 21707  openMaintenanceModal
 21856  renderMaintenanceBrandRecommendations
 21879  onMaintenanceBrandChange
 21895  quickAddRecommendedTask
 21912  loadMaintenanceTasks
 21940  renderMaintenanceTasks
 21983  toggleEditMaintenanceTask
 22007  saveMaintenanceTaskEdit
 22031  addMaintenanceTask
 22055  resetMaintenanceTask
 22069  deleteMaintenanceTask
 22083  addManualHours
 22105  startMaintenanceDueChecker
 22111  checkMaintenanceDueGlobal
 22128  showMaintenanceAlertPopup
 22152  checkLowStockOnStartup
 22164  showLowStockToast
 22200  showLowStockListPopup
 22234  _openShopUrl
 22238  showLowStockShopPopup
 22376  openPrinterMonitor
 22400  initMonitorUI
 22462  fetchAndUpdateMonitor
 22469  updateMonitorUI
 22544  _formatPrinterFinishedAt
 22557  loadPrinterCamera
 22591  closePrinterMonitor
 22605  renderTempRow
 22614  refreshPrinterStatus
 22619  deletePrinter
 22637  window.openAddPrinterModal
 22654  _printerTypeLabel
 22659  window.discoverPrinters
 22699  window.applyDiscoveredPrinter
 22725  window.togglePrinterFields
 22774  window.manualCheckUpdate
 23109  window.showQuitConfirmation
 23156  loadAppVersion
 23182  onDiagnosticAccordToggle
 23197  refreshDebugSessionStatus
 23211  enableDebugSessionAndRestart
 23239  startDiagnosticConsolePoll
 23249  stopDiagnosticConsolePoll
 23255  pollDiagnosticConsole
 23290  _journalFolder
 23296  openJournalModal
 23302  loadJournal
 23333  undoJournalEntry
 23345  _loadDashboardHealth
 23366  openHealthAlertsPopup
 23400  _trashKindLabel
 23404  _trashLeft
 23410  _trashSub
 23419  _fetchTrashItems
 23428  _updateTrashBadge
 23434  refreshTrashBadge
 23440  showTrashedToast
 23455  _loadDashboardTrash
 23475  _trashRefreshViews
 23484  restoreTrashItem
 23500  window.restoreTrashBatch
 23502  purgeTrashItem
 23515  emptyTrash
 23528  saveTrashRetention
 23536  openTrashModal
 23542  loadTrashModal
 23571  _loadDashboardChangelog
 23591  _healthDuration
 23596  _healthRows
 23618  refreshDiagnosticHealth
 23639  copyDiagnosticHealth
 23657  cancelIntegrityCheck
 23663  cancelThumbQueue
 23675  clearDiagnosticConsole
 23681  exportDiagnosticLogs
 25639  _applyCostSpoolSelection
 25651  _applyCostPrinterSelection
 26544  _isHiddenPlatePath
 26548  projectFileThumb
 26559  window.openProjectFile3D
 26574  window.openProjectFileInSlicer
 26580  refreshProjectsViews
 26589  _pickerShowError
 26595  _pickerClearError
 26607  renderProjectsGrid
 26643  window.setProjectsFilter
 26650  loadProjects
 26670  renderProjectCard
 26704  window.openProjectFormModal
 26748  window.saveProjectForm
 26786  window.deleteProjectConfirm
 26800  window.openProjectDetailModal
 26824  _gcodeItemHtml
 26854  window.openProjectGcodeInSlicer
 26867  window.downloadProjectGcode
 26893  _projectGcodeSectionHtml
 26906  window.uploadProjectGcodes
 26927  window.openFileGcodesModal
 26949  _renderFileGcodes
 26967  window.uploadFileGcodes
 26988  window.deleteFileGcode
 26998  window.saveProjectGcodeNotes
 27006  window.deleteProjectGcode
 27015  refreshProjectDetail
 27069  _scheduleProjectDetailRefresh
 27098  window.updateProjectFileQty
 27118  window.setProjectFileNeeded
 27133  window.removeProjectFile
 27147  window.openProjectFilePicker
 27154  window.openAddToProjectModal
 27233  window.openProjectFormForFile
 27240  window.confirmAddFileToProjects
 27260  window.confirmAddFilesToProject
 27281  window.openSelectionProjectModal
 27314  window.selectionOpenNewProject
 27321  window.selectionOpenExistingProjectList
 27350  window.confirmSendSelectionToProjects
 27372  _detectMobileBrowserContext
 27387  _renderPwaBrowserHint
 27419  window.openRemoteQRModal
 27425  window.openApkQRModal
 27447  window.copyApkDownloadUrl
 27458  window.setQrFormat
 27470  _loadQrCode
 27503  window.toggleRemoteAccessEnabled
 27530  window.loadRemoteAccess
 27609  window.saveFixedRemoteAccess
 27641  window.disableFixedRemoteAccess
 27662  window.saveCustomRemoteAccess
 27695  window.disableCustomRemoteAccess
 27716  window.copyRemoteUrl
 27859  suggestBedSize
 27869  applyBedSizeSuggestion
 27896  _reportRoundRect
 27900  _reportFit
 27906  _reportLoadImage
 27914  _renderPrintReportCanvas
 28006  window.openPrintReport
 28066  _workshopStatusInfo
 28073  _workshopTileHtml
 28100  _workshopRefresh
 28122  _workshopTick
 28126  _workshopKeepAwake
 28129  window.openWorkshopMode
 28186  window.onPrinterMeterKindChange
 28199  _collectMeterConfig
 28212  _fillMeterFields
 28225  window.testPrinterMeter
 28256  _refreshMeters
 28273  _startMeterPolling
 28278  window.openEnergyModal
 28298  _renderEnergy
 28331  window.deleteEnergySession
 28340  _fmtBytes
 28341  window.openTimelapseModal
 28361  _renderTimelapseList
 28396  window.saveTimelapseInterval
 28404  window.deleteTimelapse
 28412  loadTimelapsesPage
 28441  window.openStatusLinksModal
 28510  _acctCollapsedState
 28511  _acctSaveCollapsed
 28512  _acctResetOpen
 28514  refreshAcctModelsNav
 28541  _acctDate
 28547  _acctCard
 28575  loadAcctModels
 28621  _acctDestPopup
 28698  _acctDownloadUrls
 28760  runAcctDiagnostic
 28784  loadPrintablesAccount
 28796  savePrintablesAccount
 28809  disconnectPrintables
 28819  exportSpoolTag
 28832  _ofdLoadStatus
 28856  _ofdSearch
 28882  _ofdAdd
 28897  _ofdRefresh
 28909  _ofdImportFile
 28924  _optPick
 28943  _optImport
 28958  _ofdTab
 28969  openFilamentCatalogModal
 29155  _fetchPrintedFiles
 29161  _printedBaseName
 29162  _printedBadges
 29169  _printedWhen
 29174  removePrintedFile
 29190  loadPrintedPage
 29197  renderPrintedPage
 29241  _loadDashboardPrinted
 29332  runMerge3mf
 29408  _refreshLicenseBadge
 29422  _initLicenseBadge
 29517  _getUsageProfile
 29518  applyUsageProfile
 29702  window.StellioServerSlice
 29848  window.StellioExt
 30200  _collapseAllSections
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
   889  plateEditor
  1127  refreshSvgLibNav
  1136  svglFiltered
  1141  svglCard
  1151  svglPaint
  1161  svglOpenInPlugin
  1168  svglEditName
  1188  svglEditTags
  1344  serverEdition
  1346  build
  1349  addReset
  1364  show
  1379  onShow
  1388  onShowPlugins
  1397  open
  1414  pvTheme
  1419  pvPost
  1420  pvApi
  1442  pvOpenPlugin
  1479  busyRunning
  1509  openPluginView
  1525  paintPluginNav
  1531  refreshPluginNav
  1540  wirePluginNav
  1552  applyHostFeatures
  1578  registerTab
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
| `tests/` | tests Pytest (API, navigateur avec Playwright) et vérifications du relais en Node (`*.mjs`) | 150 |
| `tools/` | outils de maintenance (génération de cartes, signature de plugins, notes de version, démarrage à blanc) | 451 |
| `sdk/` | SDK Python et JavaScript de l'API publique | 15 |
| `browser-extension/` | extension « Envoyer vers Stellio » (Chrome, Edge, Firefox) | 9 |
| `relay/` | relais Cloudflare Worker des signalements (issues GitHub) et nettoyage des pièces jointes | 5 |
| `apk-src/` | application Android compagnon (Java) | 22 |
| `packaging/` | lanceur et fichiers de construction des installateurs | 3 |
| `docs/` | documentation (architecture, sécurité, API, plugins, confidentialité, traductions du README) | 265 |
| `.github/` | workflows de construction, de signature et de publication | 14 |

Tests : 139 fichiers `tests/test_*.py`. Instantané des routes : `docs/routes.json` (`python tests/route_contract.py --update` après un ajout de route).
