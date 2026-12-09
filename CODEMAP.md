# CODEMAP — Stellio v1.3.2

Carte de navigation du code, **générée** par `tools/gen_codemap.py` (numéros de ligne exacts pour cette version). Ne pas la modifier à la main : relancer le script. L'ancienne carte rédigée à la main (jusqu'à la 1.0.7, numéros de ligne périmés) est conservée dans `docs/CODEMAP-historique.md`.

## 1. Vue d'ensemble

| Élément | Fichier | Lignes |
|---|---|---|
| Serveur Flask (routes, base SQLite, services) | `main.py` | 29647 |
| Interface (une seule page) | `interface/index.html` | 5918 |
| Logique de l'interface | `interface/script.js` | 29401 |
| Styles | `interface/style.css` | 11130 |

- Version : `CURRENT_VERSION = "1.3.2"` (`main.py` l.21359).
- Pas de framework front : les pages sont des `<div class="page" id="page-*">` affichées/masquées, les fenêtres ont l'id `modal-*`.
- Toutes les chaînes de l'interface passent par l'i18n (`languages/*.json`, `data-i18n` / `I18N.t`).

## 2. `main.py` — routes

| Ligne | Méthodes | Chemin | Fonction |
|---|---|---|---|
| 9166 | POST | `/api/files/analyze` | `api_analyze_file` |
| 9258 | GET | `/` | `index` |
| 9258 | GET | `/index.html` | `index` |
| 9263 | GET | `/script.js` | `ui_script` |
| 9268 | GET | `/paged.js` | `ui_paged_script` |
| 9273 | GET | `/v113.js` | `ui_v113_script` |
| 9279 | GET | `/planning.js` | `ui_planning_script` |
| 9286 | GET | `/suite.js` | `suite_js` |
| 9291 | GET | `/assistant.js` | `ui_assistant_script` |
| 9296 | GET | `/api_tokens.js` | `ui_api_tokens_script` |
| 9301 | GET | `/loginlog.js` | `ui_loginlog_script` |
| 9306 | GET | `/trace.js` | `ui_trace_script` |
| 9310 | GET | `/management.js` | `ui_management_script` |
| 9314 | GET | `/filament_tags.js` | `ui_filament_tags_script` |
| 9319 | GET | `/style.css` | `ui_style` |
| 9324 | GET | `/sw.js` | `ui_service_worker` |
| 9368 | GET | `/api/auth/first-launch` | `api_first_launch` |
| 9402 | POST | `/api/auth/register` | `api_register` |
| 9450 | POST | `/api/auth/login` | `api_login` |
| 9492 | POST | `/api/auth/logout` | `api_logout` |
| 9499 | GET | `/api/auth/me` | `api_me` |
| 9506 | GET | `/api/auth/guests` | `api_guests_list` |
| 9521 | POST | `/api/auth/guests` | `api_guests_create` |
| 9545 | PUT | `/api/auth/guests/<int:guest_id>` | `api_guests_update` |
| 9566 | DELETE | `/api/auth/guests/<int:guest_id>` | `api_guests_delete` |
| 9582 | GET | `/api/auth/security-question` | `api_get_security_question` |
| 9600 | POST | `/api/auth/recovery-code/regenerate` | `api_regenerate_recovery_code` |
| 9620 | POST | `/api/auth/reset-with-recovery` | `api_reset_with_recovery` |
| 9665 | GET | `/api/app-config` | `api_app_config` |
| 9675 | GET | `/api/sources` | `api_get_sources` |
| 9754 | GET | `/api/sources/status` | `api_sources_status` |
| 9808 | GET | `/api/sources/suggestions` | `api_source_suggestions` |
| 9860 | POST | `/api/sources` | `api_add_source` |
| 9902 | POST | `/api/sources/drop` | `api_add_sources_from_drop` |
| 9973 | POST | `/api/files/upload-drop` | `api_upload_dropped_files` |
| 10053 | PUT | `/api/sources/<int:source_id>` | `api_update_source` |
| 10106 | DELETE | `/api/sources/<int:source_id>` | `api_delete_source` |
| 10180 | GET | `/api/accounts` | `api_get_accounts` |
| 10198 | GET | `/api/accounts/<platform>` | `api_get_account` |
| 10221 | GET | `/api/accounts/<platform>/key` | `api_get_account_key` |
| 10245 | POST | `/api/accounts/thingiverse/validate` | `validate_thingiverse_account` |
| 10332 | POST | `/api/accounts` | `api_save_account` |
| 10510 | POST | `/api/accounts/nexprint/browser-login` | `api_nexprint_browser_login` |
| 10593 | GET | `/api/accounts/nexprint/browser-login/status` | `api_nexprint_browser_login_status` |
| 10765 | POST | `/api/accounts/<platform>/browser-login` | `api_platform_browser_login` |
| 10872 | GET | `/api/accounts/<platform>/browser-login/status` | `api_platform_browser_login_status` |
| 10881 | POST | `/api/accounts/printables` | `api_save_printables_account` |
| 10905 | DELETE | `/api/accounts/<platform>` | `api_delete_account` |
| 10979 | GET | `/api/file/mesh` | `api_file_mesh` |
| 11118 | GET | `/api/file/plate-count` | `api_file_plate_count` |
| 11355 | POST | `/api/files/split-plates` | `api_split_plates` |
| 11434 | GET | `/api/files/split-plates/<job_id>` | `api_split_plates_status` |
| 11445 | POST | `/api/files/split-plates/<job_id>/cancel` | `api_split_plates_cancel` |
| 11603 | POST | `/api/ui/activity` | `api_ui_activity` |
| 11612 | GET | `/api/thumb` | `api_get_thumb` |
| 11787 | GET | `/api/thumb/failures` | `api_thumb_failures` |
| 11799 | POST | `/api/thumb/check` | `api_check_thumb` |
| 11942 | GET | `/api/journal` | `api_journal_list` |
| 11972 | POST | `/api/journal/undo` | `api_journal_undo` |
| 12015 | POST | `/api/thumb/cancel` | `api_thumb_cancel` |
| 12041 | GET | `/api/thumb/progress` | `api_thumb_progress` |
| 12080 | POST | `/api/thumb/pause` | `api_thumb_pause` |
| 12091 | GET | `/api/thumb/summary` | `api_thumb_summary` |
| 12101 | POST | `/api/thumb/generate-now` | `api_generate_thumb_now` |
| 12140 | POST | `/api/thumb/regen-batch` | `api_regen_thumb_batch` |
| 12181 | POST | `/api/analysis/run` | `api_analysis_run` |
| 12189 | POST | `/api/files/analyze-now` | `api_analyze_now` |
| 12201 | GET | `/api/tags` | `api_get_tags` |
| 12213 | POST | `/api/tags` | `api_create_tag` |
| 12237 | PUT | `/api/tags/<int:tag_id>` | `api_update_tag` |
| 12262 | DELETE | `/api/tags/<int:tag_id>` | `api_delete_tag` |
| 12280 | POST | `/api/tags/restore` | `api_restore_tag` |
| 12305 | POST | `/api/files/tags` | `api_assign_tags` |
| 12333 | POST | `/api/files/tags/bulk-add` | `api_assign_tags_bulk_add` |
| 13080 | GET | `/api/files/print-columns` | `api_file_print_columns` |
| 13201 | GET | `/api/files/summary` | `api_files_summary` |
| 13230 | POST | `/api/files/lookup` | `api_files_lookup` |
| 13262 | GET | `/api/files` | `api_get_files` |
| 13465 | GET | `/api/files/changes` | `api_check_changes` |
| 13505 | POST | `/api/files/invalidate-cache` | `api_invalidate_cache_route` |
| 13511 | GET | `/api/scan/status` | `api_scan_status` |
| 13517 | GET | `/api/scan/delta` | `scan_delta` |
| 13538 | POST | `/api/files/share` | `api_create_share_link` |
| 13574 | GET | `/api/slicer-fetch/<token>/<path:fname>` | `slicer_fetch_file` |
| 13606 | GET | `/share/<token>` | `download_shared_file` |
| 13653 | GET | `/api/peer/handshake` | `api_peer_handshake` |
| 13663 | POST | `/api/peer/receive-file` | `api_peer_receive_file` |
| 13896 | POST | `/api/files/open-with` | `api_open_file_with` |
| 13935 | GET | `/api/files/exists` | `api_file_exists` |
| 13993 | POST | `/api/files/restore-batch` | `api_restore_trash_batch` |
| 14074 | POST | `/api/files/rename` | `api_rename_file` |
| 14143 | GET | `/api/files/duplicates` | `api_find_duplicates` |
| 14257 | GET | `/api/files/duplicates/similar` | `api_find_similar_duplicates` |
| 14354 | GET | `/api/stats` | `api_get_stats` |
| 14496 | GET | `/api/print-history` | `api_get_print_history` |
| 14601 | DELETE | `/api/print-history/<int:entry_id>` | `api_delete_print_history` |
| 14619 | DELETE | `/api/print-history/clear` | `api_clear_print_history` |
| 14659 | POST | `/api/print-history/manual` | `api_manual_print_history` |
| 14759 | GET | `/api/printed-files` | `api_printed_files` |
| 14783 | DELETE | `/api/print-history/by-file` | `api_print_history_delete_by_file` |
| 14848 | POST | `/api/print-history/sent` | `api_print_history_mark_sent` |
| 14877 | GET | `/api/print-history/by-file` | `api_print_history_by_file` |
| 14909 | POST | `/api/print-history/<int:entry_id>/rate` | `api_rate_print_history` |
| 14950 | POST | `/api/print-history/<int:entry_id>/cost` | `api_set_print_history_cost` |
| 14994 | GET | `/api/print-photos` | `api_get_print_photos` |
| 15024 | POST | `/api/print-photos` | `api_add_print_photo` |
| 15076 | GET | `/api/print-photos/<int:photo_id>/image` | `api_get_print_photo_image` |
| 15095 | PATCH | `/api/print-photos/<int:photo_id>` | `api_update_print_photo` |
| 15113 | DELETE | `/api/print-photos/<int:photo_id>` | `api_delete_print_photo` |
| 15134 | POST | `/api/browse-folder` | `api_browse_folder` |
| 15156 | POST | `/api/files/move` | `api_move_file` |
| 15250 | POST | `/api/files/decompress` | `api_decompress_archive` |
| 15315 | POST | `/api/archive/extract-entry` | `api_archive_extract_entry` |
| 15354 | POST | `/api/files/cleanup-archive` | `api_cleanup_archive` |
| 16308 | POST | `/api/slicer/pre-slice-estimate` | `api_request_slice_estimate` |
| 16353 | GET | `/api/slicer/pre-slice-estimate` | `api_get_slice_estimate` |
| 16600 | GET | `/api/slicer/process-profiles` | `api_slicer_process_profiles` |
| 16633 | POST | `/api/slicer/send` | `api_send_to_slicer` |
| 16831 | POST | `/api/slicer/send-batch` | `api_slicer_send_batch` |
| 16938 | POST | `/api/picker/folder` | `api_pick_folder` |
| 16958 | POST | `/api/picker/file` | `api_pick_file` |
| 16983 | POST | `/api/test-connection` | `api_test_connection` |
| 17079 | POST | `/api/download/create-folder` | `api_create_download_folder` |
| 17241 | GET | `/api/download/progress/<int:download_id>` | `api_download_progress` |
| 17256 | POST | `/api/download/cancel/<int:download_id>` | `api_download_cancel` |
| 17796 | POST | `/api/accounts/makerworld/login` | `makerworld_login_step1` |
| 17829 | POST | `/api/accounts/makerworld/verify` | `makerworld_login_step2` |
| 17858 | DELETE | `/api/accounts/makerworld/disconnect` | `makerworld_disconnect` |
| 18384 | POST | `/api/download/preview` | `api_download_preview` |
| 18429 | POST | `/api/download` | `api_download_file` |
| 19173 | GET | `/api/download-history` | `api_get_download_history` |
| 19190 | DELETE | `/api/download-history/clear` | `api_clear_download_history` |
| 19206 | GET | `/api/file/data` | `api_get_file_data` |
| 19262 | GET | `/api/model-notes` | `api_model_notes_get` |
| 19277 | PUT | `/api/model-notes` | `api_model_notes_put` |
| 19302 | GET | `/api/favorites` | `api_get_favorites` |
| 19322 | POST | `/api/favorites` | `api_toggle_favorite` |
| 19360 | GET | `/api/print-queue` | `api_get_print_queue` |
| 19378 | POST | `/api/print-queue` | `api_add_to_print_queue` |
| 19413 | DELETE | `/api/print-queue` | `api_remove_from_print_queue` |
| 19436 | POST | `/api/print-queue/reorder` | `api_reorder_print_queue` |
| 19460 | POST | `/api/presence/heartbeat` | `api_presence_heartbeat` |
| 19486 | GET | `/api/presence/active` | `api_presence_active` |
| 19514 | GET | `/api/notifications` | `api_get_notifications` |
| 19742 | POST | `/api/notifications` | `api_create_notification` |
| 19784 | POST | `/api/notifications/<int:notif_id>/read` | `api_mark_notification_read` |
| 19850 | GET | `/api/notifications/all` | `api_notifications_all` |
| 19883 | POST | `/api/notifications/clear-read` | `api_notifications_clear_read` |
| 19895 | POST | `/api/notifications/read-all` | `api_mark_all_notifications_read` |
| 19914 | DELETE | `/api/notifications/<int:notif_id>` | `api_delete_notification` |
| 19943 | GET | `/api/projects` | `api_get_projects` |
| 19985 | POST | `/api/projects` | `api_create_project` |
| 20018 | GET | `/api/projects/<int:project_id>` | `api_get_project` |
| 20064 | PUT | `/api/projects/<int:project_id>` | `api_update_project` |
| 20095 | DELETE | `/api/projects/<int:project_id>` | `api_delete_project` |
| 20131 | POST | `/api/projects/restore` | `api_restore_project` |
| 20164 | POST | `/api/projects/<int:project_id>/files` | `api_add_project_files` |
| 20198 | PUT | `/api/projects/<int:project_id>/files` | `api_update_project_file` |
| 20783 | GET | `/api/feedback/config` | `api_feedback_config` |
| 20792 | GET | `/api/system/modules` | `api_system_modules` |
| 21078 | GET | `/api/diagnostic/health` | `api_diagnostic_health` |
| 21090 | GET | `/api/logs/export` | `api_export_logs` |
| 21102 | POST | `/api/logs/export-native` | `api_export_logs_native` |
| 21135 | GET | `/api/logs/tail` | `api_logs_tail` |
| 21175 | GET | `/api/debug/session` | `api_debug_session_status` |
| 21181 | POST | `/api/debug/enable` | `api_debug_session_enable` |
| 21194 | GET | `/api/settings` | `api_get_settings` |
| 21229 | POST | `/api/settings/undo` | `api_undo_settings` |
| 21243 | POST | `/api/settings` | `api_save_settings` |
| 21383 | GET | `/api/suggestions` | `api_get_suggestions` |
| 21444 | GET | `/api/onboarding/status` | `api_onboarding_status` |
| 21478 | POST | `/api/onboarding/dismiss` | `api_onboarding_dismiss` |
| 21491 | GET | `/api/changelog/latest` | `api_changelog_latest` |
| 21517 | GET | `/api/changelog/recent` | `api_changelog_recent` |
| 21538 | POST | `/api/changelog/seen` | `api_changelog_seen` |
| 22061 | GET | `/api/update/check` | `api_check_update` |
| 22085 | GET | `/api/update/version` | `api_get_version` |
| 22094 | POST | `/api/update/download` | `api_download_update` |
| 22119 | POST | `/api/update/install` | `api_install_update` |
| 22135 | GET | `/api/printers` | `api_get_printers` |
| 22175 | POST | `/api/printers` | `api_add_printer` |
| 22237 | GET | `/api/printers/discover` | `api_discover_printers` |
| 22300 | GET | `/api/printers/<int:pid>/job-thumb` | `api_printer_job_thumb` |
| 22328 | GET | `/api/printers/<int:pid>/status` | `api_printer_status` |
| 22383 | POST | `/api/printers/<int:pid>/upload` | `api_printer_upload` |
| 22414 | PUT | `/api/printers/<int:pid>/brand` | `api_printer_set_brand` |
| 22438 | PUT | `/api/printers/<int:pid>/power` | `api_printer_set_power` |
| 22467 | GET | `/api/printers/<int:pid>/camera/stream` | `api_printer_camera_stream` |
| 22512 | PUT | `/api/printers/<int:pid>` | `api_edit_printer` |
| 22599 | DELETE | `/api/printers/<int:pid>` | `api_delete_printer` |
| 22721 | POST | `/api/bambuddy/printers` | `api_bambuddy_printers` |
| 22754 | GET | `/api/printers/<int:pid>/camera/bambuddy` | `api_printer_camera_bambuddy` |
| 23143 | GET | `/api/printers/<int:pid>/camera` | `api_printer_camera` |
| 23211 | GET | `/api/printers/<int:pid>/maintenance` | `api_printer_maintenance_list` |
| 23268 | POST | `/api/printers/<int:pid>/maintenance` | `api_printer_maintenance_create` |
| 23307 | POST | `/api/printers/maintenance/<int:task_id>/reset` | `api_printer_maintenance_reset` |
| 23347 | PUT | `/api/printers/maintenance/<int:task_id>` | `api_printer_maintenance_update` |
| 23386 | DELETE | `/api/printers/maintenance/<int:task_id>` | `api_printer_maintenance_delete` |
| 23404 | POST | `/api/printers/<int:pid>/hours/add` | `api_printer_add_hours` |
| 23430 | GET | `/api/printers/maintenance/due` | `api_printer_maintenance_due` |
| 23590 | POST | `/api/app/quit` | `api_quit_app` |
| 23609 | POST | `/api/app/save-cache` | `api_save_cache` |
| 23698 | POST | `/api/ollama/sos-print/questions` | `api_ollama_sos_print_questions` |
| 23797 | POST | `/api/ollama/sos-print/next-question` | `api_ollama_sos_print_next_question` |
| 23992 | POST | `/api/ollama/sos-print` | `api_ollama_sos_print` |
| 24254 | GET | `/api/sos-print/conversations` | `api_sos_print_conversations_list` |
| 24277 | GET | `/api/sos-print/conversations/<int:conv_id>` | `api_sos_print_conversation_get` |
| 24286 | DELETE | `/api/sos-print/conversations/<int:conv_id>` | `api_sos_print_conversation_delete` |
| 24314 | GET | `/api/sos-print/conversations/photo/<path:filename>` | `api_sos_print_conversation_photo` |
| 24336 | POST | `/api/sos-print/conversations/<int:conv_id>/photo` | `api_sos_print_conversation_add_photo` |
| 24361 | POST | `/api/sos-print/conversations/<int:conv_id>/resolve` | `api_sos_print_conversation_resolve` |
| 24393 | POST | `/api/sos-print/conversations/<int:conv_id>/reopen` | `api_sos_print_conversation_reopen` |
| 24403 | POST | `/api/ollama/semantic-search` | `api_ollama_semantic_search` |
| 24731 | POST | `/api/ollama/recommend-profile` | `api_ollama_recommend_profile` |
| 24982 | POST | `/api/nesting/arrange` | `api_nesting_arrange` |
| 25085 | POST | `/api/ollama/recommend-profile-batch` | `api_ollama_recommend_profile_batch` |
| 25238 | GET | `/api/ai/restock-check` | `api_ai_restock_check` |
| 25426 | GET | `/api/eco/estimate` | `api_eco_estimate` |
| 25581 | POST | `/api/accounts/tigertag/login` | `tigertag_password_login` |
| 25767 | POST | `/api/accounts/tigertag/auto-detect-studio` | `tigertag_auto_detect_studio` |
| 25834 | GET | `/api/filament/spools` | `api_filament_spools` |
| 25968 | GET | `/api/links` | `api_links` |
| 26111 | GET | `/api/filament/buy-links` | `api_filament_buy_links` |
| 26249 | GET | `/api/reports/monthly` | `api_report_monthly` |
| 26268 | GET | `/api/reports/period` | `api_report_period` |
| 26376 | POST | `/api/reports/export` | `api_report_export` |
| 26389 | POST | `/api/reports/export-native` | `api_report_export_native` |
| 26423 | GET | `/api/filament/spool-report` | `api_spool_report` |
| 26743 | POST | `/api/model-updates/check` | `api_model_updates_check` |
| 26757 | GET | `/api/model-updates` | `api_model_updates_list` |
| 26784 | POST | `/api/model-updates/<int:item_id>/dismiss` | `api_model_updates_dismiss` |
| 27410 | GET | `/api/filament/shop-availability` | `api_filament_shop_availability` |
| 27424 | GET | `/api/filament/low-stock` | `api_filament_low_stock` |
| 27586 | GET | `/api/filament/restock` | `api_filament_restock` |
| 27655 | POST | `/api/filament/restock/flag` | `api_filament_restock_flag` |
| 27682 | POST | `/api/filament/restock/snooze` | `api_filament_restock_snooze` |
| 27781 | POST | `/api/files/pre-print-check` | `api_pre_print_check` |
| 27863 | GET | `/api/filament/compatibility` | `api_filament_compatibility` |
| 27943 | GET | `/api/filament/printable-files` | `api_filament_printable_files` |
| 27993 | GET | `/api/filament/printable-now` | `api_filament_printable_now` |
| 28066 | GET | `/api/filament/tigertag` | `api_list_tigertag_spools` |
| 28265 | POST | `/api/filament/manual/import/preview` | `api_manual_spools_import_preview` |
| 28287 | POST | `/api/filament/manual/import` | `api_manual_spools_import` |
| 28403 | GET | `/api/slicers/installed` | `api_slicers_installed` |
| 28417 | GET | `/api/slicers/discover` | `api_slicers_discover` |
| 28451 | POST | `/api/slicers/discover/decline` | `api_slicers_discover_decline` |
| 28459 | GET | `/manifest.json` | `pwa_manifest` |
| 28494 | GET | `/api/network-info` | `api_network_info` |
| 28504 | GET | `/api/ping` | `api_ping` |
| 28727 | GET | `/api/qrcode` | `api_qrcode` |
| 28797 | GET | `/api/remote-access` | `api_remote_access` |
| 28807 | POST | `/api/remote-access/toggle` | `api_remote_access_toggle` |
| 28865 | POST | `/api/remote-access/custom` | `api_remote_access_custom` |
| 28887 | POST | `/api/remote-access/disable-custom` | `api_remote_access_disable_custom` |
| 28904 | POST | `/api/remote-access/configure` | `api_remote_access_configure` |
| 28932 | POST | `/api/remote-access/disable-fixed` | `api_remote_access_disable_fixed` |

## 3. `main.py` — fonctions et classes de premier niveau

```
    33  def _portable_data_dir
    47  def _early_extra_libs_dir
    68  def _early_splash_wanted
    80  def _early_splash_version
    90  def _early_splash_texts
   120  def _early_splash_theme
   136  def _early_splash_run
   212  class _EarlySplash
   234  def _early_splash_status
   302  def _find_owning_packages
   314  def _deep_check_module
   328  def _auto_install_missing_modules
   429  def _frozen_install_wheel
   475  def _frozen_http_json
   483  def _frozen_http_bytes
   502  def _frozen_supported_tags
   518  def _frozen_pick_wheel
   543  def _frozen_dist_importable
   555  def _frozen_extract_wheel
   582  def _frozen_install_pure_sdist
   626  def _frozen_resolve_dist
   699  def _frozen_repair_one
   726  def _ensure_optional_module
   746  def _early_app_version
   757  def _frozen_repair_modules
   832  def _module_check_key
   860  def _module_check_stamp_valid
   880  def _module_check_stamp_write
   895  def _run_startup_module_check
   941  class _LazyImport
  1035  def _user_is_active
  1047  def _queue_thumb_task
  1063  def _release_thumb_inflight
  1068  def _is_ignored_recently
  1077  def _load_repair_ignored
  1086  def _save_repair_ignored
  1095  def mark_repair_attempted
  1104  def _release_persistent_renderer
  1114  def _effective_cpu_count
  1140  def _smb_host_of
  1144  def _smb_host_is_paused
  1148  def _smb_host_mark_down
  1161  def _machine_is_modest
  1172  def _rss_cap_bytes
  1182  def _process_rss
  1193  def _trim_memory
  1217  def _trim_memory_if_needed
  1226  def _low_memory
  1252  def _thumb_allowed_workers
  1297  def _thumb_session_note_start
  1310  def _thumb_session_note_result
  1318  def _thumb_session_maybe_finish
  1334  def get_thumb_timeout
  1347  def _wv_dialog
  1353  def _wv_save_dialog
  1370  def _webview2_runtime_version
  1441  def _find_chromium_app_browser
  1456  def _open_app_window_fallback
  1477  def _tell_window_fallback
  1500  def _start_tray_icon
  1650  def _lower_thread_priority
  1671  def _prevent_system_sleep
  1706  def get_base_path
  1709  def get_data_path
  1724  def _detect_server_edition
  1741  def _port_is_free
  1753  def _port_held_by_stellio
  1763  def _resolve_server_port
  1788  def _local_port
  1844  def _trash_retention_seconds
  1853  def _trash_save_manifest
  1866  def _trash_load_registry
  1884  def _purge_expired_trash
  1906  def journal_log
  1929  def _journal_convert_results
  1936  def _move_file_to_trash
  1980  def setup_logging
  2047  def _check_required_modules
  2113  def _modules_report_get
  2123  def _modules_report_background
  2138  def formatSize
  2149  def _setup_rar_tool
  2179  def _setup_ffmpeg_tool
  2228  def load_settings
  2238  def save_settings
  2249  def _get_startup_launch_command
  2260  def _get_startup_launch_args
  2268  def _macos_launch_agent_path
  2271  def _linux_autostart_desktop_path
  2274  def _read_startup_registry_command
  2288  def is_startup_enabled
  2296  def is_startup_minimized
  2310  def set_startup_enabled
  2394  def save_cache_on_exit
  2426  def _cleanup_expired_shares
  2438  def _cleanup_slicer_fetch_links
  2445  def _smb_kwargs_for_path
  2469  def encrypt_password
  2480  def _decrypt_v2
  2488  def decrypt_password
  2536  def _is_encrypted_format
  2539  def _is_legacy_encrypted
  2542  def decrypt_account_secret
  2550  def _safe_int
  2558  def migrate_account_passwords_to_random_iv
  2599  def upgrade_legacy_secrets_to_gcm
  2639  def migrate_printer_api_keys
  2661  def get_db
  2670  def _tags_for_paths
  2686  def init_db
  3073  def migrate_print_history
  3117  def migrate_printer_maintenance
  3150  def migrate_stellio_extras
  3267  def migrate_print_photos
  3281  def migrate_manual_filament_spools
  3313  def migrate_users_recovery_code
  3336  def stamp_schema_version
  3402  def _build_bambu_result_from_state
  3470  class BambuPersistentConnection
  3558  def _ensure_bambu_connection
  3578  def _stop_bambu_connection
  3585  def _generate_bambu_mjpeg_stream
  3650  def _generate_bambu_auto_stream
  3661  def _generate_bambu_rtsp_mjpeg_stream
  3715  def _elegoo_sdcp_discover
  3736  def _elegoo_cc2_discover
  3755  def _hosted
  3765  def _safe_quote_pdf_filename
  3774  def _ensure_quote_columns
  3781  def _migrate_legacy_quote_logo
  3787  def _discover_usb_if_loaded
  3792  def _discover_bambu_ssdp
  3839  def _sdcp_is_resin
  3849  def _discover_photon
  3892  def _discover_elegoo_broadcast
  3965  def _discover_flashforge
  4004  def _get_all_lan_prefixes
  4023  def _scan_lan_for_printers
  4110  def _build_elegoo_sdcp_result
  4134  class ElegooSDCPConnection
  4271  def _ensure_elegoo_sdcp_connection
  4291  def _stop_elegoo_sdcp_connection
  4298  def _build_creality_result
  4333  class CrealityConnection
  4418  def _ensure_creality_connection
  4433  def _stop_creality_connection
  4440  def _build_flashforge_result
  4463  class FlashForgePersistentConnection
  4538  def _ensure_flashforge_connection
  4558  def _stop_flashforge_connection
  4575  def _klipper_gcode_meta
  4601  def _klipper_gcode_bounds
  4608  def _build_elegoo_cc2_result
  4636  class ElegooCC2Connection
  4744  def _ensure_elegoo_cc2_connection
  4769  def _fetch_klipper_spoolman_active_spool
  4805  def _stop_elegoo_cc2_connection
  4819  def _clean_external_url
  4835  def _printers_ext_reload
  4862  def _local_printer_reachable
  4877  def _pbase
  4888  def _pbase_is_external
  4892  def _extra_printer_port
  4900  class PrinterManager
  5386  def parse_printer_config
  5405  def is_first_launch
  5413  def hash_pw
  5418  def _scrypt_hex
  5421  def hash_pw_strong
  5425  def verify_pw_strong
  5446  def _is_legacy_hash
  5455  def generate_recovery_code
  5462  def normalize_answer
  5465  def hash_answer
  5468  def verify_answer
  5471  def login_required
  5489  def _block_source_files
  5518  def _desktop_url
  5525  def _own_ip_addresses
  5550  def _browser_blocked_response
  5569  def _is_extension_origin
  5574  def _extension_cors_preflight
  5587  def _extension_cors_headers
  5595  def _desktop_only_guard
  5617  def _desktop_only_cookie
  5624  def _csrf_protect
  5668  def _is_viewer
  5671  def _viewer_sanitize
  5680  def _viewer_guard
  5720  def _gzip_big_json
  5748  def _gzip_static_files
  5788  def _set_security_headers
  5818  def _handle_payload_too_large
  5822  def _handle_internal_error
  5832  def _step_to_trimesh
  5861  def _amf_to_trimesh
  5936  def _stl_huge_limit
  5951  class ModelTooLargeError
  5955  def _stl_is_huge
  5965  def _stl_binary_count
  5982  def _stl_looks_ascii
  5987  def _stl_is_ascii
  6000  def _stl_ascii_chunks
  6044  def _stl_iter_chunks
  6063  def stl_stream_stats
  6084  def stl_cluster_decimate
  6122  def _check_mesh_fits_in_memory
  6137  def load_model_mesh
  6176  class UnsafeArchiveError
  6179  def _assert_safe_member_path
  6190  def safe_extract_zip
  6195  def safe_extract_tar
  6208  def safe_extract_rar
  6213  def safe_extract_7z
  6223  def is_virtual_archive_path
  6226  def split_virtual_archive_path
  6230  def read_archive_entry_bytes
  6251  def get_cache_key
  6255  def load_file_cache
  6282  def _read_cache_json_safe
  6303  def _atomic_replace
  6321  def save_file_cache
  6349  def note_deleted_paths
  6361  def drop_recently_deleted
  6381  def invalidate_cache
  6389  def _migrate_file_cache_schema
  6461  def _backfill_multiplate_tags
  6523  def _norm_source_path
  6527  def _cache_add_downloaded_file
  6591  def _invalidate_cache_after_download
  6603  def mark_download_complete_and_refresh_thumbnail
  6621  def process_generation_queue
  6820  def _get_transformed_scene_geometries
  6840  def _concatenate_filtering_outliers
  6878  def _parse_3mf_plate_object_ids
  6910  def get_3mf_plate_count
  6919  def _plate_count_memoized
  6932  def _hex_to_rgb
  6943  def _decode_paint_state
  6977  def _read_3mf_color_context
  7024  def _read_3mf_material_groups
  7042  def _export_colored_stl
  7066  def _fast_parse_mesh_block
  7129  def _resolve_3mf_plate_mesh
  7459  def load_3mf_mesh
  7601  def _build_multiplate_overview_mesh
  7666  def create_fallback_thumbnail
  7704  def _draw_fallback_cube
  7719  def _thumb_base_rgb
  7730  def _clean_preview_background
  7764  def _prusa_mono_filament_rgb
  7784  def _extract_3mf_embedded_preview
  7834  def _extract_3mf_plate_montage
  7901  def _consume_thumb_timeout
  7910  def _live_thumb_ghosts
  7917  def _render_cancelled
  7922  def _wait_for_thumb_ghosts
  7946  def _thumb_sig
  7954  def _thumb_json_load
  7963  def _thumb_json_save
  7973  def _thumb_crash_init
  7993  def _thumb_crashed_before
  8002  def _thumb_inflight_mark
  8017  def _thumb_worker_cmd
  8023  def _thumb_crash_record
  8031  def _render_thumb_isolated
  8080  def generate_thumbnail_pyrender
  8159  def _thumb_tmp_path
  8169  def _thumb_tmp_dir
  8180  def _sweep_thumb_tmp
  8203  def _thumb_tmp_space_ok
  8212  def _generate_thumbnail_pyrender_impl
  8494  def _raster_zbuffer
  8565  def _generate_thumbnail_raster
  8672  def _mesh_open_edge_count
  8699  def mesh_really_needs_repair
  8718  def _analysis_hash
  8722  def _analysis_stat
  8730  def analysis_db_get
  8751  def analysis_db_put
  8771  def analyze_3d_file_stored
  8784  def analysis_background_worker
  8847  def thumb_render_migration_worker
  8958  def _record_integrity_hint
  8974  def _take_integrity_hint
  8983  def _analyze_huge_stl
  9004  def analyze_3d_file
  9073  def _flush_analysis_pending
  9097  def _queue_analysis_for_cache
  9118  def get_cached_3d_analysis
  9166  def api_analyze_file
  9250  def _ui_file
  9258  def index
  9263  def ui_script
  9268  def ui_paged_script
  9273  def ui_v113_script
  9279  def ui_planning_script
  9286  def suite_js
  9291  def ui_assistant_script
  9296  def ui_api_tokens_script
  9301  def ui_loginlog_script
  9306  def ui_trace_script
  9310  def ui_management_script
  9314  def ui_filament_tags_script
  9319  def ui_style
  9324  def ui_service_worker
  9335  def _system_ui_lang
  9368  def api_first_launch
  9377  def _check_rate_limit
  9391  def _record_failed_attempt
  9396  def _clear_attempts
  9402  def api_register
  9450  def api_login
  9492  def api_logout
  9499  def api_me
  9506  def api_guests_list
  9521  def api_guests_create
  9545  def api_guests_update
  9566  def api_guests_delete
  9582  def api_get_security_question
  9600  def api_regenerate_recovery_code
  9620  def api_reset_with_recovery
  9665  def api_app_config
  9675  def api_get_sources
  9691  def _network_up
  9715  def _smb_host_reachable
  9727  def _check_one_source_available
  9754  def api_sources_status
  9789  def _count_3d_files
  9808  def api_source_suggestions
  9860  def api_add_source
  9902  def api_add_sources_from_drop
  9973  def api_upload_dropped_files
 10053  def api_update_source
 10106  def api_delete_source
 10180  def api_get_accounts
 10198  def api_get_account
 10221  def api_get_account_key
 10245  def validate_thingiverse_account
 10332  def api_save_account
 10403  def _nexprint_save_token
 10418  def _nexprint_save_credentials
 10434  def _nexprint_load_credentials
 10452  def _nexprint_autofill_js
 10492  def _nexprint_cookie_from_window
 10510  def api_nexprint_browser_login
 10593  def api_nexprint_browser_login_status
 10621  def _host_matches
 10626  def _clean_cookie_header
 10633  def _bl_save_token
 10648  def _bl_save_credentials
 10663  def _bl_load_credentials
 10680  def _bl_autofill_js
 10733  def _bl_scan_jwt
 10743  def _bl_cookies_from_window
 10765  def api_platform_browser_login
 10872  def api_platform_browser_login_status
 10881  def api_save_printables_account
 10905  def api_delete_account
 10920  def _viewer_cache_file
 10933  def _viewer_cache_store
 10965  def _viewer_build_3mf
 10979  def api_file_mesh
 11118  def api_file_plate_count
 11153  def _unique_file_path
 11163  def _rewrite_3mf_model_settings
 11204  def _rewrite_3mf_build_items
 11224  def _rewrite_3mf_xml_parts
 11251  def _split_3mf_plate_to_3mf
 11292  def _split_3mf_plate_to_stl
 11304  class _JobCancelled
 11311  def _purge_split_jobs
 11319  def _run_split_plates
 11355  def api_split_plates
 11434  def api_split_plates_status
 11445  def api_split_plates_cancel
 11459  def _is_hidden_plate_path
 11463  def _thumb_base_path
 11468  def _has_thumb_on_disk
 11473  def _write_thumb_from_3mf_preview
 11493  def _hide_dir_on_windows
 11502  def _rescan_sources_in_background
 11523  def _expand_multiplate_3mf_for_project
 11582  def _expand_project_file_items
 11603  def api_ui_activity
 11612  def api_get_thumb
 11641  def update_cache_thumb_status
 11661  def _schedule_trailing_thumb_flush
 11673  def _run_trailing_thumb_flush
 11683  def flush_pending_thumb_updates
 11720  def pregenerate_thumbnails_on_startup
 11787  def api_thumb_failures
 11799  def api_check_thumb
 11842  def reconcile_thumbnails_with_disk
 11927  def _journal_entry_can_undo
 11942  def api_journal_list
 11972  def api_journal_undo
 12015  def api_thumb_cancel
 12041  def api_thumb_progress
 12080  def api_thumb_pause
 12091  def api_thumb_summary
 12101  def api_generate_thumb_now
 12140  def api_regen_thumb_batch
 12181  def api_analysis_run
 12189  def api_analyze_now
 12201  def api_get_tags
 12213  def api_create_tag
 12237  def api_update_tag
 12262  def api_delete_tag
 12280  def api_restore_tag
 12305  def api_assign_tags
 12333  def api_assign_tags_bulk_add
 12363  def extract_archive_to_disk
 12435  def scan_local_folder
 12496  def scan_smb_folder_recursive
 12584  def _get_or_create_tag
 12598  def _auto_tag_new_files
 12650  def _source_allowed_exts
 12667  def _filter_files_for_source
 12674  def _drop_disabled_type_files
 12696  def _do_background_scan
 12915  def _auto_scan_scheduler
 12949  def _md5_path
 12959  def _cache_listing_shared
 12985  def _read_cache_for_listing
 12999  def _fold
 13004  def _dir_of
 13016  def _listing_sort_spec
 13022  def _listing_sorted
 13036  def _file_print_columns
 13080  def api_file_print_columns
 13094  def _enrich_listing_page
 13142  def _listing_visible
 13147  def _is_bigprint_entry
 13154  def _listing_bp_paths
 13165  def _files_page_fast
 13201  def api_files_summary
 13230  def api_files_lookup
 13262  def api_get_files
 13465  def api_check_changes
 13505  def api_invalidate_cache_route
 13511  def api_scan_status
 13517  def scan_delta
 13538  def api_create_share_link
 13574  def slicer_fetch_file
 13606  def download_shared_file
 13623  def _get_or_create_local_peer_key
 13630  def _get_primary_user_id
 13638  def require_peer_key
 13653  def api_peer_handshake
 13663  def api_peer_receive_file
 13738  class _bulk_source_scope
 13751  def _get_all_source_paths
 13772  def _is_path_within_sources
 13822  def _get_source_root_paths
 13835  def _cleanup_empty_parent_dirs
 13857  def _show_open_with_dialog_windows
 13896  def api_open_file_with
 13935  def api_file_exists
 13993  def api_restore_trash_batch
 14001  def api_restore_trash_batch_core
 14074  def api_rename_file
 14143  def api_find_duplicates
 14190  def _analysis_db_get_many
 14215  def _similar_signature
 14219  def _group_similar
 14238  def _geometric_signatures_match
 14257  def api_find_similar_duplicates
 14354  def api_get_stats
 14496  def api_get_print_history
 14601  def api_delete_print_history
 14619  def api_clear_print_history
 14634  def _sync_print_success_links
 14659  def api_manual_print_history
 14759  def api_printed_files
 14783  def api_print_history_delete_by_file
 14825  def _multiplate_sent_from_parts
 14848  def api_print_history_mark_sent
 14877  def api_print_history_by_file
 14909  def api_rate_print_history
 14950  def api_set_print_history_cost
 14994  def api_get_print_photos
 15024  def api_add_print_photo
 15076  def api_get_print_photo_image
 15095  def api_update_print_photo
 15113  def api_delete_print_photo
 15134  def api_browse_folder
 15156  def api_move_file
 15250  def api_decompress_archive
 15315  def api_archive_extract_entry
 15354  def api_cleanup_archive
 15369  def get_slice_temp_dir
 15383  def _export_reoriented_mesh
 15415  def _slicer_reads_cad_natively
 15423  def _prepare_model_for_slicer
 15455  def _popen_kwargs_silent
 15461  def _slicer_search_roots
 15474  def _find_exe_by_glob
 15485  def _find_exe_in_registry
 15504  def _locate_slicer
 15510  def _macos_search_roots
 15515  def _macos_bundle_executable
 15544  def _find_app_bundle
 15557  def _locate_slicer_macos
 15743  def locate_slicer_by_id
 15769  def _detect_cura
 15807  def detect_installed_slicers
 15843  def get_cached_installed_slicers
 15850  def _parse_duration_to_seconds
 15865  def _seconds_to_result
 15882  def _extract_gcode_from_gcode3mf
 15912  def _filament_length_m_to_weight_g
 15917  def _extract_weight_time_from_gcode_text
 15954  def parse_bambu_orca_gcode3mf
 15961  def parse_slic3r_derived_gcode
 15977  def parse_cura_gcode
 15988  def parse_generic_output
 15998  def _json_profile_type
 16006  def run_silent_slice
 16138  def _slice_cache_set
 16144  def process_slice_estimate_queue
 16249  def detect_platform_from_path
 16261  def find_slicer_by_name
 16273  def _clean_scale_pct
 16281  def _slice_estimate_key
 16289  def _attached_gcode_estimate
 16308  def api_request_slice_estimate
 16344  def _get_cached_slice_estimate_seconds
 16353  def api_get_slice_estimate
 16391  def _resolve_slicer_family
 16409  def _profile_fits_family
 16418  def _normalize_hex_colour
 16425  def _assigned_spool_for_files
 16442  def _filament_profiles_with_colour
 16490  def _resolve_slicer_profile_paths
 16555  def _is_resin_printer_row
 16560  def _installed_resin_slicer_value
 16573  def _slicer_for_printer
 16600  def api_slicer_process_profiles
 16633  def api_send_to_slicer
 16831  def api_slicer_send_batch
 16938  def api_pick_folder
 16958  def api_pick_file
 16983  def api_test_connection
 17048  def _find_covering_source
 17079  def api_create_download_folder
 17241  def api_download_progress
 17256  def api_download_cancel
 17274  def printables_get_model_files
 17312  def printables_get_download_link
 17362  class NexprintError
 17368  def _nexprint_clean_token
 17378  def _nexprint_json
 17402  def _nexprint_auth_strategies
 17412  def nexprint_get_model_files
 17566  def makerworld_get_model_files
 17777  def _makerworld_save_token
 17796  def makerworld_login_step1
 17829  def makerworld_login_step2
 17858  def makerworld_disconnect
 17876  class ModelPageError
 17882  def _is_public_http_url
 17898  def model_page_get_files
 17961  def _cookie_header_to_dict
 17970  def crealitycloud_get_model_files
 18042  def snapmaker_get_model_files
 18113  def _download_model_page_platform
 18219  def _makerworld_token_for_user
 18231  def _makerworld_url_parts
 18246  def _dl_tag
 18254  def _dl_select
 18259  def _dl_target_dir
 18281  def _dl_existing_names
 18289  def _dl_file_name
 18293  def _dl_choices
 18317  def _thingiverse_list_files
 18337  def _dl_account_secret
 18349  def _dl_listing
 18384  def api_download_preview
 18429  def api_download_file
 19122  def _ensure_download_folder_registered
 19157  def save_download_history
 19173  def api_get_download_history
 19190  def api_clear_download_history
 19206  def api_get_file_data
 19239  def _follow_model_notes
 19262  def api_model_notes_get
 19277  def api_model_notes_put
 19302  def api_get_favorites
 19322  def api_toggle_favorite
 19360  def api_get_print_queue
 19378  def api_add_to_print_queue
 19413  def api_remove_from_print_queue
 19436  def api_reorder_print_queue
 19460  def api_presence_heartbeat
 19486  def api_presence_active
 19506  def _notif_kind
 19514  def api_get_notifications
 19542  def _register_toast_identity
 19560  def _send_windows_toast
 19585  def _toast_worker
 19595  def _send_native_notification
 19611  def _send_native_notification_now
 19640  def _server_t
 19655  def _webhook_emit
 19676  def _webhook_active
 19687  def _push_notify_async
 19694  def _push_wanted
 19708  def _normalize_dedup_key
 19713  def _dedupe_notifications_once
 19742  def api_create_notification
 19784  def api_mark_notification_read
 19804  def _notif_category
 19826  def _notif_source
 19850  def api_notifications_all
 19883  def api_notifications_clear_read
 19895  def api_mark_all_notifications_read
 19914  def api_delete_notification
 19931  def _project_effective_status
 19943  def api_get_projects
 19985  def api_create_project
 20018  def api_get_project
 20064  def api_update_project
 20095  def api_delete_project
 20131  def api_restore_project
 20164  def api_add_project_files
 20198  def api_update_project_file
 20271  def _acct_redact
 20280  def _acct_log
 20286  def _acct_json_shape
 20294  def _acct_probe
 20326  def _acct_extract_list
 20344  def _acct_deep_items
 20366  def _acct_ts
 20371  def _acct_first
 20379  def _acct_norm_thingiverse
 20397  def _acct_norm_makerworld
 20424  def _acct_norm_generic
 20475  def _acct_token_for
 20496  def _acct_run_candidates
 20534  def _acct_cands
 20582  def _load_mesh_for_conversion
 20680  def _feedback_repo
 20684  def _feedback_relay
 20690  def _feedback_load
 20702  def _feedback_save
 20709  def _feedback_status
 20722  def _feedback_public
 20735  def _gh_headers
 20743  def _feedback_refresh
 20777  def _feedback_find
 20783  def api_feedback_config
 20792  def api_system_modules
 20820  def _redact_secrets
 20834  def _get_ram_info
 20860  def _printers_tech_summary
 20883  def _collect_diagnostic_info
 20967  def build_diagnostic_zip_bytes
 20983  def _log_tail_counts
 21006  def _collect_health_info
 21078  def api_diagnostic_health
 21090  def api_export_logs
 21102  def api_export_logs_native
 21135  def api_logs_tail
 21175  def api_debug_session_status
 21181  def api_debug_session_enable
 21194  def api_get_settings
 21229  def api_undo_settings
 21243  def api_save_settings
 21363  def load_changelog
 21383  def api_get_suggestions
 21444  def api_onboarding_status
 21478  def api_onboarding_dismiss
 21491  def api_changelog_latest
 21517  def api_changelog_recent
 21538  def api_changelog_seen
 21552  def _fetch_expected_sha256
 21583  def _extract_release_notes_for_lang
 21603  def get_current_app_language
 21611  def get_current_version
 21617  def _release_age_minutes
 21626  def check_for_updates
 21717  def _find_real_content_dir
 21729  def install_update
 21992  def download_update
 22046  def _check_for_updates_cached
 22061  def api_check_update
 22085  def api_get_version
 22094  def api_download_update
 22119  def api_install_update
 22135  def api_get_printers
 22156  def _extract_bed_config
 22175  def api_add_printer
 22237  def api_discover_printers
 22280  def _klipper_fetch_job_thumbnail
 22300  def api_printer_job_thumb
 22328  def api_printer_status
 22383  def api_printer_upload
 22414  def api_printer_set_brand
 22438  def api_printer_set_power
 22467  def api_printer_camera_stream
 22512  def api_edit_printer
 22599  def api_delete_printer
 22622  def _bambuddy_base
 22636  def _bambuddy_get
 22643  def _bambuddy_clean_config
 22660  def _bambuddy_printer_id
 22667  def _bambuddy_status
 22721  def api_bambuddy_printers
 22754  def api_printer_camera_bambuddy
 22786  def _resolve_printer_camera
 22926  def _ensure_v086_tables
 22969  def _printer_status_cached
 22987  def _extract_jpeg
 22996  def _grab_mjpeg_frame
 23019  def _timelapse_grab_frame
 23089  def _compute_quality_drift
 23143  def api_printer_camera
 23160  def _fetch_moonraker_total_print_hours
 23174  def _serialize_maintenance_task
 23211  def api_printer_maintenance_list
 23268  def api_printer_maintenance_create
 23307  def api_printer_maintenance_reset
 23347  def api_printer_maintenance_update
 23386  def api_printer_maintenance_delete
 23404  def api_printer_add_hours
 23430  def api_printer_maintenance_due
 23479  def _ensure_workshop_tables
 23522  def _least_loaded_printer
 23536  def _num
 23561  def _cleanup_before_exit
 23590  def api_quit_app
 23609  def api_save_cache
 23655  def _visual_ollama_opts
 23660  def _visual_local_check
 23665  def _material_ref_block
 23670  def _autofill_actual_print_time
 23698  def api_ollama_sos_print_questions
 23797  def api_ollama_sos_print_next_question
 23962  def _prepare_sosprint_photo_b64
 23974  def _save_sosprint_conversation_photo
 23992  def api_ollama_sos_print
 24216  def _sosprint_serialize_conversation
 24254  def api_sos_print_conversations_list
 24277  def api_sos_print_conversation_get
 24286  def api_sos_print_conversation_delete
 24314  def api_sos_print_conversation_photo
 24336  def api_sos_print_conversation_add_photo
 24361  def api_sos_print_conversation_resolve
 24393  def api_sos_print_conversation_reopen
 24403  def api_ollama_semantic_search
 24523  def _analyze_mesh_for_recommendation
 24557  def _get_profile_success_stats
 24599  def _build_slim_profiles_with_history
 24611  def _resolve_recommended_profile_id
 24621  def _profile_matches_printer
 24627  def _filter_profiles_by_selection
 24639  def _find_selected_filament_profile
 24650  def _build_filament_context_note
 24668  def _format_duration_fr
 24674  def _estimate_print_seconds
 24712  def _build_process_filament_note
 24731  def api_ollama_recommend_profile
 24852  def _pack_footprints_shelf
 24887  def _pack_footprints
 24915  def _get_polygon_footprint
 24924  def _pack_polygons
 24982  def api_nesting_arrange
 25085  def api_ollama_recommend_profile_batch
 25175  def _get_spoolman_slots
 25180  def _get_spool_remaining_g
 25197  def _check_restock_for_files
 25238  def api_ai_restock_check
 25250  def _get_required_weight_for_file
 25286  def _compute_estimated_cost
 25363  def _get_material_for_file
 25384  def _compute_eco_estimate
 25426  def api_eco_estimate
 25437  def _get_bambu_ams_slots
 25476  def _get_manual_filament_slots
 25532  def _tigertag_lookup_email
 25567  def _tigertag_login_throttled
 25581  def tigertag_password_login
 25647  def _tigertag_server_extra_roots
 25671  def _tigertag_studio_candidate_roots
 25696  def _tigertag_studio_scan_tokens
 25767  def tigertag_auto_detect_studio
 25834  def api_filament_spools
 25893  def _shop_site_key
 25905  def _load_ofd_shops
 25919  def _merge_ofd_shops
 25943  def load_useful_links
 25947  def _load_useful_links_base
 25968  def api_links
 25987  def _low_stock_thresholds
 26001  def _is_low_stock
 26010  def _spool_search_query
 26021  def _brand_key
 26026  def _shop_brand_aliases
 26043  def _shop_matches_brand
 26061  def _brand_shop_query
 26076  def _spool_buy_info
 26111  def api_filament_buy_links
 26152  def _prev_month
 26160  def _report_period_bounds
 26178  def _monthly_report_data
 26186  def _report_data_range
 26249  def api_report_monthly
 26268  def api_report_period
 26294  def build_report_pdf_bytes
 26376  def api_report_export
 26389  def api_report_export_native
 26423  def api_spool_report
 26480  def _model_ref_from_url
 26495  def _parse_remote_dt
 26512  def _fingerprint
 26517  def _printables_fetch_state
 26551  def _makerworld_fetch_state
 26576  def _thingiverse_fetch_state
 26596  def _insert_notification_once
 26612  def _model_updates_collect
 26632  def _thingiverse_token_for
 26646  def _check_one_model_update
 26712  def _model_updates_run
 26743  def api_model_updates_check
 26757  def api_model_updates_list
 26784  def api_model_updates_dismiss
 26805  def _append_stock_aware_warnings
 26886  def _filament_info_for_file
 26951  def _shop_norm
 26956  def _shop_tokens
 26960  def _hex_to_color_group
 26992  def _build_spool_spec
 27021  def _eval_product
 27042  def _shop_http_get
 27053  def _shop_platform
 27067  def _shop_origin
 27073  def _shop_base
 27083  def _price_str
 27091  def _shop_search_shopify
 27124  def _html_text
 27129  def _prestashop_parse_html
 27151  def _page_availability
 27163  def _shop_search_prestashop
 27211  def _shop_search_woocommerce
 27236  def _check_shop
 27268  def load_filament_shops
 27281  def _search_spool_in_shops
 27410  def api_filament_shop_availability
 27424  def api_filament_low_stock
 27482  def _restock_threshold_g
 27490  def _restock_key
 27494  def _restock_collect_spools
 27539  def _restock_forecast_days
 27547  def _forecast_daily_use
 27586  def api_filament_restock
 27655  def api_filament_restock_flag
 27682  def api_filament_restock_snooze
 27709  def _bed_fit
 27727  def _append_bed_fit_warnings
 27781  def api_pre_print_check
 27863  def api_filament_compatibility
 27931  def _slot_matches_material
 27943  def api_filament_printable_files
 27993  def api_filament_printable_now
 28066  def api_list_tigertag_spools
 28106  def _spool_import_norm
 28112  def _spool_import_color_hex
 28137  def _spool_import_read_table
 28175  def _spool_import_to_float
 28188  def _spool_import_cell_text
 28198  def _spool_import_parse
 28265  def api_manual_spools_import_preview
 28287  def api_manual_spools_import
 28330  def _consume_filament_slot
 28353  def get_local_ip
 28403  def api_slicers_installed
 28417  def api_slicers_discover
 28451  def api_slicers_discover_decline
 28459  def pwa_manifest
 28494  def api_network_info
 28504  def api_ping
 28532  def get_remote_state
 28537  def _set_remote_state
 28542  def _get_cloudflared_path
 28575  def start_remote_access
 28678  def restart_remote_access
 28684  def _kill_orphan_cloudflared
 28707  def stop_remote_access
 28727  def api_qrcode
 28797  def api_remote_access
 28807  def api_remote_access_toggle
 28829  def _remote_start_kwargs
 28837  def _normalize_custom_remote_url
 28865  def api_remote_access_custom
 28887  def api_remote_access_disable_custom
 28904  def api_remote_access_configure
 28932  def api_remote_access_disable_fixed
```

## 4. `modules/` — modules Python séparés de `main.py`

Chaque module expose `init(globals())`, appelé par `main.py` une fois ses services définis (voir `modules/__init__.py`).

| Module | Lignes | Rôle | Routes déclarées |
|---|---|---|---|
| `modules/_goo.py` | 288 | Lecture des fichiers .goo (imprimantes résine Elegoo / Anycubic Photon Mono, format « GOO » v3). | — |
| `modules/_hashing.py` | 22 | Empreintes non cryptographiques (clés de cache, identifiants de fichiers). | — |
| `modules/access_control.py` | 472 | Stellio — équipes, rôles et permissions (1.1.7). | `/api/team`, `/api/team/me`, `/api/team/members/<int:guest_id>/role`, `/api/team/permissions` … (+7) |
| `modules/account_platforms.py` | 729 | Stellio — Plateformes de comptes (Thingiverse, MakerWorld, Creality Cloud, Printables, Nexprint, Snapmaker) : likes et créations | `/api/account-models/overview`, `/api/account-models/<kind>`, `/api/account-models/sync`, `/api/account-models/debug` |
| `modules/ai_providers.py` | 366 | Stellio — hub des fournisseurs IA : registre, clés, aiguillage des appels (le code de chaque fournisseur est un plugin intégré) | `/api/ai/providers`, `/api/ai/provider-key`, `/api/ai/provider-key/delete`, `/api/ai/cloud-models` … (+1) |
| `modules/audit_log.py` | 269 | Stellio — journal d'audit général (1.1.7). | `/api/audit`, `/api/audit/export.csv` |
| `modules/auto_backup_routes.py` | 193 | Stellio — sauvegarde automatique : routes de configuration, liste, restauration | `/api/backup/auto/config`, `/api/backup/auto/config`, `/api/backup/auto/missed`, `/api/backup/auto/missed` … (+4) |
| `modules/auto_organize.py` | 465 | Stellio — règles d'auto-organisation de la bibliothèque (1.1.7). | `/api/organize/rules`, `/api/organize/rules`, `/api/organize/rules/<int:rid>`, `/api/organize/preview` … (+3) |
| `modules/backup_restore.py` | 536 | Stellio — Sauvegarde : export, import, restauration, planification automatique (helpers) | `/api/backup/export`, `/api/backup/export-native`, `/api/backup/import` |
| `modules/collections_sets.py` | 302 | Stellio — collections de modèles (v1.1.3) | `/api/collections`, `/api/collections/<int:cid>`, `/api/collections/save`, `/api/collections/delete` … (+5) |
| `modules/compat.py` | 278 | Stellio — tests de compatibilité modèle ↔ imprimante (1.1.7). | `/api/compat/model`, `/api/compat/printers`, `/api/compat/printers/<int:pid>` |
| `modules/extras131.py` | 892 | Stellio 1.3.1 — étiquettes QR (bobines, bacs de pièces), commandes en ligne (WooCommerce / Shopify → projets), slicer sans interface. | `/api/fs/browse`, `/api/labels/spools`, `/api/labels/parts`, `/api/labels/data` … (+18) |
| `modules/failure_stats.py` | 165 | Stellio — statistiques des échecs d'impression : « pourquoi mes impressions ratent » (v1.1.3) | `/api/failure-stats` |
| `modules/federation.py` | 378 | Stellio — fédération minimale entre instances publiques (v1.2.4). | `/api/federation/feed`, `/api/federation/thumb/<tid>`, `/api/federation/settings`, `/api/federation/shareable` … (+3) |
| `modules/feedback.py` | 344 | Stellio — suggestions et signalements envoyés comme issues GitHub | `/api/feedback/submit`, `/api/feedback/media`, `/api/feedback/requests`, `/api/feedback/request/<int:number>` … (+2) |
| `modules/filament_spools.py` | 249 | Stellio — stocks de bobines manuelles et affectation d'une bobine à un fichier (1.2.1). | `/api/files/assign-filament`, `/api/files/filament-assignment`, `/api/files/unassign-filament`, `/api/filament/manual` … (+3) |
| `modules/filament_weighing.py` | 261 | Stellio — pesées de bobines (TigerTag, pesée manuelle) et prévision de rupture de filament | `/api/filament/forecast`, `/api/filament/weigh-sync`, `/api/filament/weigh`, `/api/filament/weighings` |
| `modules/file_origin_delete.py` | 473 | Stellio — Origine du modèle (lien, auteur, licence, notes) et suppression de fichiers | `/api/files/origin`, `/api/files/origin`, `/api/files/license-info`, `/api/files/delete` … (+1) |
| `modules/gcode_archive.py` | 563 | Stellio — Archive G-code d'un projet | `/api/projects/<int:project_id>/gcodes`, `/api/gcodes`, `/api/files/gcodes`, `/api/files/gcode-estimate` … (+8) |
| `modules/integrity_check.py` | 333 | Stellio — Vérification d'intégrité des fichiers (état, progression, annulation) | `/api/integrity/check`, `/api/integrity/cancel`, `/api/integrity/progress` |
| `modules/intelligence.py` | 508 | Stellio Intelligence (v1.1.7) — recommandation de réglages et causes probables d'échec, apprises de TES impressions notées. | `/api/intelligence/feedback`, `/api/intelligence/feedback/add`, `/api/intelligence/overview`, `/api/intelligence/recommend` … (+1) |
| `modules/job_manager.py` | 310 | Stellio — gestionnaire central des tâches de fond (1.1.7). | `/api/jobs`, `/api/jobs/<job_id>`, `/api/jobs/<job_id>/cancel`, `/api/jobs/<job_id>/pause` … (+1) |
| `modules/license_watch.py` | 209 | Stellio — alertes d'expiration de licence (1.1.7). | `/api/licenses/expiring`, `/api/files/license-expiry` |
| `modules/login_log.py` | 151 | Stellio — journal des connexions (1.1.6) : qui s'est connecté, quand, depuis quelle adresse, et les tentatives échouées. | `/api/auth/log` |
| `modules/migrations.py` | 224 | Stellio — migrations de base de données versionnées (1.1.7). | `/api/db/migrations` |
| `modules/model_diff.py` | 337 | Stellio — diff 3D visuel entre deux versions d'un modèle (1.1.7). | `/api/model-diff` |
| `modules/model_lighten.py` | 145 | Stellio — version allégée d'un STL volumineux (1.1.7). | `/api/files/lighten` |
| `modules/model_versions.py` | 338 | Stellio — versions d'un modèle (v1.1.3) | `/api/versions`, `/api/versions/save`, `/api/versions/restore`, `/api/versions/delete` … (+2) |
| `modules/open_filament_db.py` | 342 | Stellio — catalogue Open Filament Database (OFD) | `/api/ofd/status`, `/api/ofd/refresh`, `/api/ofd/import-file`, `/api/ofd/search` … (+2) |
| `modules/openprinttag.py` | 817 | Stellio — OpenPrintTag (étiquettes NFC de bobines, standard ouvert de Prusa Research, licence MIT) | `/api/openprinttag/decode`, `/api/openprinttag/import`, `/api/openprinttag/export/<int:spool_id>`, `/api/openprinttag/aux` |
| `modules/part_dossier.py` | 143 | Stellio — fiche pièce (1.1.7) : tout ce que Stellio sait d'un modèle, sur une seule page. | `/api/part-dossier` |
| `modules/plugin_host.py` | 473 | Stellio — plugins intégrés (1.1.7). | — |
| `modules/plugin_security.py` | 474 | Stellio — durcissement des plugins externes (1.1.8) : signature, audit automatique, restrictions. | `/api/plugins/security` |
| `modules/plugins.py` | 1164 | Stellio — plugins et SDK (1.1.7). | `/api/plugins`, `/api/plugins/features`, `/api/plugins/install`, `/api/plugins/log` … (+7) |
| `modules/print_check.py` | 338 | Stellio — vérification avant impression et orientation conseillée (1.1.7). | `/api/print-check`, `/api/print-check/oriented` |
| `modules/print_enrich.py` | 226 | Stellio — historique d'impression enrichi (1.1.7) : températures réelles et version du slicer. | `/api/history/<int:hid>/enrich`, `/api/history/enrich-all`, `/api/history/<int:hid>/details` |
| `modules/print_events.py` | 182 | Stellio — surveillance des imprimantes : source des évènements d'impression (1.1.7). | — |
| `modules/print_gcode_archive.py` | 206 | Stellio — archive du G-code réellement imprimé, rattachée à une ligne de l'historique de fabrication (1.1.7). | `/api/print-history/<int:hid>/gcode`, `/api/print-history/<int:hid>/gcode`, `/api/print-history/<int:hid>/gcode/download`, `/api/print-history/<int:hid>/gcode` |
| `modules/print_session.py` | 829 | Stellio — suivi des sessions d'impression (v1.0.4). | `/api/printers/<int:pid>/meter/test`, `/api/printers/meters/live`, `/api/energy/summary`, `/api/energy/sessions/<int:sid>` |
| `modules/print_traceability.py` | 444 | Stellio — traçabilité d'impression : modèle → version → profil de slicer → résultat (v1.1.6 ; empreinte du profil de slicer : v1.1.7) | `/api/trace/model`, `/api/trace/overview`, `/api/trace/link`, `/api/trace/entry` |
| `modules/printer_dispatch.py` | 185 | Stellio — répartition intelligente des tâches d'impression entre les imprimantes | `/api/dispatch/suggestions`, `/api/dispatch/apply` |
| `modules/printers_extra.py` | 322 | Stellio — imprimantes Duet (RepRapFirmware) et Repetier-Server (v1.1.3) | — |
| `modules/production_flow.py` | 475 | Stellio — flux de production assisté (1.1.8) : proposer → valider (humain) → envoyer → vérifier le résultat. | `/api/production`, `/api/production/propose`, `/api/production/<int:rid>/validate`, `/api/production/<int:rid>/send` … (+2) |
| `modules/public_api.py` | 847 | Stellio — API publique, partie 1 (v1.1.7) : jetons d'accès, routes /api/v1 réduites, documentation OpenAPI, journal. | `/api/tokens`, `/api/tokens`, `/api/tokens/<int:tid>`, `/api/tokens/log` … (+2) |
| `modules/report_csv.py` | 120 | Stellio — export CSV du bilan d'impression (1.2.2). | `/api/reports/period.csv` |
| `modules/session_manager.py` | 198 | Stellio — sessions actives : liste, révocation d'une session ou de toutes les autres (1.1.7). | `/api/sessions`, `/api/sessions/<sid>/revoke`, `/api/sessions/revoke-others` |
| `modules/shape_search.py` | 359 | Stellio — recherche géométrique « pièces similaires » (1.1.7). | `/api/similar`, `/api/similar/status`, `/api/similar/skipped`, `/api/similar/skipped/retry` … (+1) |
| `modules/slicer_import.py` | 579 | Stellio — Profils de slicer : lecture, normalisation, import (base de slicer_profiles) | — |
| `modules/slicer_profiles.py` | 398 | Stellio — profils de slicer (import, affectation, détection automatique, synchronisation) | `/api/slicer-profiles`, `/api/slicer-profiles/import`, `/api/slicer-profiles/import-json`, `/api/slicer-profiles/<profile_id>/printer` … (+4) |
| `modules/sosprint_helpers.py` | 359 | Stellio — S.O.S Print : conversations, cas de référence, réglages | — |
| `modules/thumb_recent.py` | 54 | Dernières miniatures générées (fonction pure, v1.1.4 / publiée en 1.2.6). | — |
| `modules/tigertag.py` | 272 | Stellio — inventaire TigerTag (session Firebase, références, étiquettes) | — |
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
| `interface/filament_tags.js` | 195 |
| `interface/index.html` | 5918 |
| `interface/loginlog.js` | 38 |
| `interface/management.js` | 371 |
| `interface/paged.js` | 217 |
| `interface/planning.js` | 248 |
| `interface/script.js` | 29401 |
| `interface/style.css` | 11130 |
| `interface/suite.js` | 1429 |
| `interface/sw.js` | 72 |
| `interface/trace.js` | 189 |
| `interface/v113.js` | 580 |

### Pages et fenêtres de `interface/index.html`

```
   661  page-dashboard
  1035  page-library
  1045  page-stats
  1146  page-projects
  1174  page-management
  1182  page-print-queue
  1203  page-gallery
  1225  page-timelapses
  1234  page-printed
  1257  page-history
  1329  page-filters
  1355  page-filters-size-min
  1356  page-filters-size-max
  1365  page-settings
  2939  page-repair
  3005  page-trace
  3014  page-plugin-view
  3018  page-plugins
  3025  page-suite
  3032  page-planning
  3067  modal-planning-settings
  3074  page-bigprint
  3190  page-converter
  3266  page-sosprint
  3526  page-acct-likes
  3536  page-acct-creations
  3546  page-printers
  3561  page-resin
  3564  page-spoolman
  3764  modal-select-type
  3786  modal-backup-options
  3837  modal-local-manual
  3863  modal-smb
  3908  modal-nfs
  3945  modal-slicer-import-assign
  3964  modal-slicer
  4020  modal-merge3mf
  4058  modal-nesting
  4117  modal-confirm
  4135  modal-3d-viewer
  4198  modal-partners
  4210  modal-feedback
  4282  modal-about
  4350  modal-trash
  4374  modal-journal
  4399  modal-shortcuts
  4439  modal-source-types
  4468  modal-rename-source
  4492  modal-filters
  4636  modal-tag-manager
  4686  modal-bulk-tag
  4716  modal-download
  4927  modal-add-remote-instance
  4962  modal-add-printer
  5232  modal-already-printed
  5265  modal-file-actions
  5386  modal-file-metadata
  5396  modal-print-photos
  5428  modal-photo-source
  5451  modal-share-file
  5488  modal-move-file
  5517  modal-delete-file
  5535  modal-rename-file
  5557  modal-split-plates
  5595  modal-duplicates
  5630  modal-qrcode-remote
  5683  modal-qrcode-apk
  5729  modal-whats-new
  5760  modal-bulk-rename
  5831  modal-repair-diff
  5896  modal-bp-picker
```

### Fonctions de premier niveau de `interface/script.js`

```
    66  detectBrowserLang
   283  installStellioApp
   295  _getCsrfCookie
   320  window.fetch
   347  _isBigPrintPath
   348  _dedupeFilesByPath
   370  _fileCountLabel
   375  rebuildFilteredFiles
   405  _typeFilterTotal
   410  hasActiveFilters
   416  clearSearchAndFilters
   447  _hoverThrottleSet
   454  translateSortOptions
   462  translateAuthFields
   506  loadAppConfig
   523  _fetchServerBootId
   531  _checkServerRestarted
   542  startServerRestartWatcher
   550  watchServerRestartFast
   560  balanceSettingsColumns
   581  applyServerEditionUI
   599  applyAllowedSourceTypes
   622  openLocalManualModal
   655  exportBackup
   673  runBackupExport
   731  importBackup
   771  showConfirmDialog
   813  showBackupRestartPopup
   834  initKofiButton
   847  _fbT
   853  _fbStatusLabel
   858  _fbTypeLabel
   863  _fbFmtDate
   868  openFeedbackOnGithub
   874  _fbNewReplyBadge
   882  _fbUpdateBadge
   890  _fbSaveDraft
   901  _fbLoadDraft
   912  _fbUpdateCounters
   917  _fbShowError
   923  switchFeedbackTab
   931  openFeedbackModal
   965  _fbValidate
   976  _fbMediaKind
   983  _fbMediaSize
   984  _fbMediaAdd
   998  _fbMediaRender
  1028  _fbMediaClear
  1029  _fbMediaWire
  1044  _fbMediaUploadAll
  1060  submitFeedback
  1127  openPrefilledIssue
  1136  loadFeedbackList
  1173  closeFeedbackDetail
  1179  openFeedbackDetail
  1213  closeFeedbackRequest
  1229  removeFeedbackRequest
  1245  checkFeedbackUpdatesOnStartup
  1263  checkModulesOnStartup
  1288  openBackupSettings
  1300  _loadDashboardBackups
  1348  dashboardBackupNow
  1363  _loadDashboardIssues
  1401  dashboardOpenIssue
  1410  _abT
  1416  _abFmtDate
  1421  _abFmtSize
  1426  autoBackupToggleFields
  1435  _abFillWeekdays
  1444  _abRenderFolder
  1453  _abRenderStatus
  1464  loadAutoBackupSettings
  1484  _abCollectInclude
  1490  saveAutoBackupSettings
  1523  autoBackupBrowseFolder
  1539  autoBackupResetFolder
  1547  runBackupNow
  1570  checkMissedBackupOnStartup
  1607  loadBackupList
  1653  restoreBackupFromList
  1679  deleteBackupFromList
  1701  startIntegrityCheck
  1743  pollIntegrityProgress
  1764  updateIntegrityUI
  1779  renderIntegrityResults
  1804  deleteFileFromIntegrity
  1828  repairFileFromIntegrity
  1868  isTypingContext
  1875  _getGridColumnCount
  1889  _updateKeyboardFocusVisual
  1901  setupKeyboardShortcuts
  2022  setupHoverDelegation
  2074  populateLanguageSelectors
  2105  window.handleThumbnailError
  2134  generateVisibleThumbnails
  2193  _applyTextSize
  2198  _applyColorblind
  2202  window.setTextSize
  2207  window.setColorblindMode
  2213  window.toggleHighContrast
  2218  window.toggleReduceMotion
  2223  _checkSettingsUndoAvailable
  2233  window.undoLastSettingsChange
  2250  window.requestThumbGeneration
  2317  refreshFileThumbnail
  2342  window.requestMetadataAnalysis
  2384  _showStockWarningToast
  2392  checkFavoritesRestock
  2404  _refreshFavoritesRestockBadge
  2418  loadFavorites
  2431  loadSeenFiles
  2442  _setFavoriteStarDom
  2453  _removeCardFromFavoritesView
  2459  _inFavoritesView
  2460  window.toggleFavorite
  2517  window.purgeDeletedFromLibrary
  2532  loadPrintQueueSet
  2545  updatePrintQueueCount
  2555  window.togglePrintQueue
  2587  loadPrintQueue
  2596  renderPrintQueue
  2634  setupPrintQueueDragDrop
  2656  persistPrintQueueOrder
  2680  updateFavoritesCount
  2688  toggleFavoritesFilter
  2735  window.toggleFavoritesFilterFromNav
  2768  decompressFile
  2791  extractArchiveEntry
  2818  showDecompressConfirmToast
  2833  window.dismissDecompressToast
  2842  window.confirmArchiveCleanup
  2874  _b64encodeUtf8
  2877  _b64decodeUtf8
  2881  prefillRememberedLogin
  2898  _isSessionConfirmed
  2901  _markSessionConfirmed
  2904  _clearSessionConfirmed
  2908  showAutoLoginConfirm
  2930  showDemoBanner
  2943  checkAuth
  2988  showPanel
  2995  showApp
  3073  checkWhatsNew
  3090  dismissWhatsNew
  3104  _syncAppHeight
  3119  loadDashboard
  3157  _loadOnboardingChecklist
  3188  window._runOnboardingAction
  3192  window.dismissOnboardingChecklist
  3201  _getStoredDashboardConfig
  3211  _normalizeDashboardConfig
  3217  _paintDashboardConfig
  3235  applyDashboardConfig
  3273  _getCurrentDashboardOrder
  3277  _getCurrentDashboardHidden
  3283  _saveDashboardConfig
  3302  _widgetLabel
  3307  _renderHiddenWidgetsPanel
  3326  window.hideDashboardWidget
  3331  window.showDashboardWidget
  3336  window.toggleDashboardEditMode
  3358  _setupDashboardDragAndDrop
  3398  _loadDashboardSos
  3431  _loadDashboardFavorites
  3464  _loadDashboardGcodes
  3494  window.openGcodeDetails
  3554  _loadDashboardProjects
  3581  _isProjectDone
  3585  _loadDashboardDoneProjects
  3621  _dashGalleryStop
  3625  _dashGalleryStart
  3637  _dashGalleryGo
  3648  window.dashboardGalleryStep
  3654  window.dashboardGalleryOpen
  3659  _loadDashboardGallery
  3702  _quoteDateLabel
  3708  _loadDashboardQuotes
  3755  _quoteLabels
  3783  _quoteDiscountCalc
  3791  _quoteApplyTotals
  3814  _quoteParseMoney
  3819  _quoteLongDate
  3823  _quoteFormOverlay
  3845  _quoteFetchPayload
  3851  _quoteBaseValues
  3864  window.openQuoteEditModal
  3933  window.openQuoteInvoiceModal
  4011  _quoteStatusLabel
  4012  _quoteTypeLabel
  4013  _isoOffset
  4017  _isoToLong
  4018  _isoToShort
  4021  _quoteClientsLoad
  4034  _quoteClientDetails
  4041  _quoteClientInfo
  4048  _quotePost
  4054  _quoteRefreshViews
  4058  window.setQuoteStatus
  4066  window.openQuoteRowMenu
  4094  window.openQuoteDepositModal
  4165  window.openQuoteCreditModal
  4217  window.openQuoteEmailModal
  4290  window.openClientsModal
  4306  _clientsRenderList
  4329  window._clientsImport
  4335  window._clientsRenderForm
  4391  window.openAccountingExportModal
  4422  _collectSmtpSettings
  4429  loadSmtpSettings
  4442  window.saveSmtpSettings
  4446  window.testSmtp
  4455  _ordersApi
  4461  _orderStatusLabel
  4464  window.openOrdersModal
  4479  _ordersRender
  4527  _orderMarginHtml
  4539  window._orderAdd
  4550  window._orderSet
  4555  window._orderTrack
  4627  window._orderDelete
  4634  loadWorkshopSettings
  4643  window.saveWorkshopSettings
  4653  _renderQuoteHistory
  4697  window.openQuoteHistoryModal
  4722  window.openQuotePdf
  4747  window.downloadStoredQuote
  4772  window.deleteStoredQuote
  4790  _loadDashboardTimelapses
  4829  _loadDashboardMqtt
  4868  window.openMqttEntitiesModal
  4924  _loadDashboardStats
  4949  _loadDashboardMaintenance
  4985  _loadDashboardQueue
  5013  _loadDashboardDownloads
  5046  _loadDashboardInstances
  5078  _loadDashboardAccounts
  5130  _loadDashboardUpdate
  5149  _filamentSwatchStyle
  5159  _renderDashboardUpdate
  5175  _loadDashboardSuggestions
  5231  goToFileInLibrary
  5246  loadNotifications
  5265  _updateNotifBadge
  5272  _notifText
  5288  _renderNotifList
  5319  _formatRelativeTime
  5327  window.toggleNotificationPanel
  5351  window.handleNotificationClick
  5364  window.openAllNotifications
  5370  window.markAllNotificationsRead
  5380  window.deleteNotificationItem
  5390  createNotification
  5405  startNotificationPolling
  5412  _getPresenceClientId
  5425  _currentPageName
  5429  _sendPresenceHeartbeat
  5450  _renderPresenceIndicator
  5466  startPresence
  5473  isFileViewedByOther
  5480  updateBrowserNotifStatus
  5498  window.requestBrowserNotifPermission
  5506  maybeFireBrowserNotifications
  5525  getTourSteps
  5602  window.startTour
  5610  _tourDemoThumb
  5615  _tourDemoData
  5631  _tourAddDemoCard
  5650  _tourRemoveDemo
  5657  _tourOpenDemoModal
  5677  _showTourStepAt
  5710  _isTourTargetVisible
  5716  _positionTourStep
  5758  window.nextTourStep
  5762  window.prevTourStep
  5766  window.skipTour
  5770  endTour
  5781  _markWhatsNewSeen
  5790  maybePromptAddSource
  5817  window.closeAddSourcePrompt
  5818  window.confirmAddSourcePrompt
  5823  maybeAutoStartTour
  5832  _staticCommands
  5846  _navCommands
  5862  _fileCommands
  5877  _tagCommands
  5898  _filamentCommands
  5912  _slicerProfileCommands
  5926  _loadCommandPaletteCaches
  5941  _filterAndScore
  5949  _rebuildCommandResults
  5996  _highlightSelectedCommand
  6003  _executeCommand
  6010  window.openCommandPalette
  6020  window.closeCommandPalette
  6043  _loadDashboardPrinters
  6091  _stopDashboardCameras
  6100  _renderDashboardCameras
  6148  _ensureModal
  6162  _closeCameraPopup
  6168  openCameraPopup
  6203  openCameraPicker
  6239  _loadDashboardHistory
  6268  _ensureLowStockThresholds
  6285  _isLowStockUI
  6292  loadLowStockSettings
  6305  window.saveLowStockSettings
  6334  _loadDashboardStock
  6384  _restockKeyOf
  6388  window.toggleRestockFlag
  6405  _loadDashboardRestock
  6457  _restockLabel
  6462  window.restockOrder
  6469  window.restockSnooze
  6489  _recentAdded
  6490  _recentRank
  6491  _recentFilesTop
  6492  _recentSignature
  6493  _recentTrackNewFiles
  6510  _loadDashboardRecentFiles
  6542  showToast
  6560  showProgressToast
  6588  postFormWithProgress
  6610  showUndoToast
  6656  showGenericUndoToast
  6752  checkSpoolmanAutoDiscovery
  6784  checkSlicerDefaultDiscovery
  6794  showSlicerDefaultPopup
  6870  checkAccountsStatusOnStartup
  6905  startAutoFileMonitor
  6944  escapeHtml
  6950  escapeJs
  6960  formatSize
  6966  openLinksModal
  7003  openModal
  7009  loadSourceSuggestions
  7056  closeModal
  7064  pickPhoto
  7101  loadFileMetadata
  7112  addSource
  7131  loadRemoteInstances
  7148  discoverRemoteInstances
  7180  addDiscoveredRemoteInstance
  7188  _renderRemoteInstances
  7212  copyLocalPeerKey
  7221  openAddRemoteInstanceModal
  7266  pingRemoteInstance
  7283  deleteRemoteInstance
  7295  sendFileToRemoteInstance
  7313  _openSendToInstancePicker
  7345  _doSendToRemoteInstance
  7349  _sendToRemoteInstanceNow
  7365  _openRemoteFolderPicker
  7455  loadSources
  7466  renderSources
  7477  window.openSourceTypes
  7491  window.toggleAllSourceTypes
  7496  window.saveSourceTypes
  7521  window.editSourceName
  7532  showConfirmModal
  7545  deleteSource
  7576  _kickFileAnalysis
  7587  loadFiles
  7662  pollScanProgress
  7735  updateScanBadge
  7753  showScanBadge
  7773  hideScanBadge
  7785  updateFooterCounts
  7810  _detailSortFn
  7830  _folderFilesSort
  7835  _headerSortValue
  7839  refreshFilePrintColumns
  7862  _detailDate
  7867  _detailDuration
  7884  buildDetailsHeader
  7913  applySorting
  7949  _applyThumbPausedUI
  7963  toggleThumbPause
  7974  startThumbProgressMonitor
  8046  _applySourceMap
  8056  _markNetworkSourcesDown
  8062  loadSourceStatus
  8084  _sourceStateHtml
  8088  _refreshSourceBadges
  8098  _loadDashboardSources
  8106  _renderDashboardSources
  8152  _fileInfoFetchMeta
  8172  _fileInfoLoadCostSettings
  8193  window.openFileInfoModal
  8500  renderFileCard
  8593  window.toggleSelectionMode
  8608  window.toggleFileSelection
  8630  window.selectAllFiles
  8636  updateSelectionCount
  8642  _stockConfirmMessage
  8646  _batchSpoolStep
  8716  _slicerBatchPost
  8730  window.sendSelectedToSlicer
  8757  window.deleteSelectedFiles
  8800  _pollRegeneratedThumbs
  8844  window.regenSelectedThumbnails
  8877  buildLibraryEmptyStateHTML
  8907  _libFolderCollapsed
  8908  _libFolderSave
  8928  renderFiles
  8988  buildFolderBlock
  9012  armMoreSentinel
  9039  renderChunk
  9083  startPendingThumbPolling
  9129  startThumbnailGeneration
  9135  processBatch
  9176  updateFileThumbnail
  9200  startThumbAutoRefresh
  9236  startThumbFailureMonitor
  9257  showThumbSummaryModal
  9310  loadTags
  9321  renderTagFilters
  9332  updateSidebarCounts
  9346  openTagModal
  9349  openTagManagerModal
  9408  createGlobalTag
  9439  applyTagsToFile
  9468  openBulkTagModal
  9485  openBulkRenameModal
  9504  _toggleBulkRenameFields
  9510  _computeBulkRenameName
  9538  window.updateBulkRenamePreview
  9560  window.applyBulkRename
  9606  applyTagsToSelection
  9636  window.deleteTag
  9664  window.editTag
  9689  updateThingiverseFooterStatus
  9696  _fillDownloadSources
  9712  loadDownloadSources
  9735  openDownloadModal
  9748  chooseDownloadFiles
  9790  handleDownload
  9818  startDownload
  9868  createDownloadToast
  9881  updateDownloadToast
  9898  removeDownloadToast
  9908  reorganizeDownloadToasts
  9919  cancelDownload
  9932  window.openCreateFolderModal
 10073  window.browseDownloadLocation
 10087  _filterByAdvancedFilters
 10105  applyFilters
 10125  toggleAstuceSubmenu
 10138  openFiltersModal
 10158  applyFiltersFromModal
 10196  resetFilters
 10238  renderSmartCollections
 10254  window.toggleSmartCollection
 10261  _loadSavedFilters
 10269  _persistSavedFilters
 10273  renderSavedFiltersList
 10290  window.saveCurrentFilterSet
 10312  window.applySavedFilterSet
 10335  window.deleteSavedFilterSet
 10341  renderFilterTagsModal
 10362  openFileWith
 10388  _fillPrinterSlicerSelect
 10401  _slicerLabelFor
 10406  _refreshSlicerPrinterHint
 10428  sendToSlicer
 10447  _loadSlicerQuickEstimate
 10488  _runPrePrintCheck
 10512  _loadProcessProfileSelect
 10550  _spoolDotHex
 10554  _spoolDotGradient
 10561  _spoolDotStyle
 10568  _slicerSpoolRefresh
 10589  _slicerSpoolRenderOptions
 10598  window.filterSlicerSpools
 10601  _loadSlicerSpoolBox
 10634  window.onSlicerSpoolChange
 10661  recenterViewerCamera
 10670  disposeViewer3D
 10730  _sourceUnavailableReason
 10748  showSourceUnavailablePopup
 10771  open3DViewer
 10788  sendViewerFileToSlicer
 10796  updatePlateNavUI
 10813  goToPlate
 10821  close3DViewer
 10846  makeAxisLabelSprite
 10868  buildAxisGizmo
 10892  _getViewerOrientationMatrix
 10904  setViewerOrientation
 10934  computeOverhangVertexColors
 10977  _scoreMeshOrientation
 11027  computeOrientationSuggestions
 11059  suggestBestOrientation
 11096  _explainOrientationSuggestion
 11122  _applySuggestedOrientation
 11133  toggleOverhangView
 11145  _viewerLiftRGB
 11152  _viewerLiftColorArray
 11163  _syncViewerColorAttr
 11171  _createViewerRenderer
 11191  load3DModel
 11368  loadSlicerSettings
 11408  _profileTypeMeta
 11416  loadSlicerProfiles
 11431  showSlicerAutoImportPopup
 11477  filterSlicerProfiles
 11482  filterSlicerProfilesByType
 11487  _populatePrinterSelects
 11513  _populateMaterialSelects
 11548  renderSlicerProfiles
 11621  reassignSlicerProfilePrinter
 11635  confirmSlicerProfileMatch
 11639  reassignSlicerProfileType
 11654  importSlicerProfiles
 11679  _confirmSlicerImportWithoutPrinters
 11692  window.openSlicerProfileFilePicker
 11700  window.openSlicerImportAssignModal
 11724  confirmSlicerImportAssign
 11774  autoDetectSlicerProfiles
 11803  importSlicerProfileJson
 11831  saveSlicerProfilesWatchDir
 11865  refreshSlicerProfiles
 11889  deleteSlicerProfile
 11908  _t3
 11916  requestProfileRecommendation
 11954  _fmtDurationSec
 11962  renderProfileSuggestions
 12001  _useSuggestedProfile
 12020  _refineSuggestionTime
 12055  renderProfileRecommendation
 12085  openNestingModal
 12098  runNesting
 12131  renderNestingPreview
 12167  requestBatchProfileRecommendation
 12206  sendNestedPlateToSlicer
 12213  _hexToRgb
 12217  _shadeColor
 12224  applyCustomAccent
 12231  clearCustomAccent
 12237  _getPaletteId
 12242  _getCustomColors
 12250  _saveCustomColors
 12256  applyCustomColors
 12261  _syncThemeColorMeta
 12267  applyPalette
 12274  _rgb2hsl
 12285  _hsl2hex
 12291  _paletteFromPixels
 12316  _buildPalette
 12334  _getMatchedPalette
 12341  _isMatchedActive
 12346  _applyMatchedPalette
 12353  _syncMatchedCard
 12364  _matchColorsToBackground
 12387  _cssColorToHex
 12397  _currentBgUrl
 12403  _getBgOpts
 12411  _bgFocusX
 12421  applyBackgroundImage
 12444  _downscaleImageToDataUrl
 12460  setBackgroundImageFromFile
 12474  resetBackgroundImage
 12478  removeBackgroundImage
 12483  refreshBackgroundControls
 12495  _wireBackgroundControls
 12520  buildThemeEditor
 12644  refreshThemeEditor
 12662  applyTheme
 12672  applyFabricant
 12675  initSettings
 12759  _accordIsPopup
 12762  _accordPopupKey
 12763  _accordClosePopup
 12773  _accordOpenPopup
 12786  toggleAccord
 12813  normalizeSpoolmanUrl
 12828  saveSpoolmanUrl
 12854  loadSpoolmanSettings
 12878  deleteSpoolmanUrl
 12902  loadOllamaSettings
 12930  applyAiEnabledUI
 12960  applyOrientationSuggestAiState
 12969  applyProfileRecommendAiState
 12981  applySosprintAiState
 12994  toggleAiEnabled
 13013  applyAutoScanUI
 13021  toggleAutoScanEnabled
 13040  saveAutoScanInterval
 13063  loadAutoScanSettings
 13077  loadThumbColorSetting
 13088  loadThumbPerfSetting
 13098  window.applyThumbPerf
 13111  _syncSplashTheme
 13129  _thumbIsManual
 13130  _syncThumbColorControls
 13138  window.setThumbManual
 13150  _followThumbColor
 13162  resetThumbColor
 13169  applyThumbColor
 13202  loadManualInventorySettings
 13214  toggleManualInventoryEnabled
 13240  applyLaunchAtStartupUI
 13249  toggleLaunchAtStartup
 13275  toggleLaunchMinimized
 13297  loadStartupSettings
 13327  formatCost
 13333  applyCurrencySymbols
 13339  _sourceLabelFor
 13346  renderSpoolsList
 13377  loadCostSpoolsFromInventory
 13411  updateSpoolPrice
 13418  setDefaultSpool
 13425  applyCommercialFlag
 13438  window.onCommercialToggle
 13448  onSettingsPrinterPowerSelectChange
 13458  loadPrintCostSettings
 13494  savePrintCostSettings
 13560  _renderQuoteLogoPreview
 13583  _fillQuoteSettingsForm
 13599  onQuoteLogoSelected
 13628  removeQuoteLogo
 13634  window.fillQuoteTermsDefault
 13636  saveQuoteSettings
 13677  toggleOllamaGuide
 13684  copyOllamaCmd
 13695  copyOllamaGuideCmd
 13701  ollamaErrorMessage
 13715  _aiProviderInfo
 13719  loadAiProviderSettings
 13730  refreshAiProviderUI
 13762  onAiProviderChange
 13792  saveAiProviderKey
 13813  deleteAiProviderKey
 13827  saveAiProviderModel
 13840  _aiCloudStatus
 13850  listAiProviderModels
 13870  testAiProvider
 13894  testOllamaConnection
 13944  recommendOllamaModel
 14010  saveOllamaSettings
 14026  ollamaAutoTag
 14087  ollamaAddSuggestedTag
 14132  mergeSosprintHypotheses
 14142  getSosprintFormValues
 14153  _sosprintSettingsMode
 14158  _sosprintProfileState
 14162  updateSosprintSettingsVisibility
 14176  getSosprintPrintSettings
 14201  loadSosprintProfiles
 14225  onSosprintProfileChange
 14241  onSosprintProfileStateChange
 14245  setSosprintPrintSettings
 14277  setSosprintPhoto
 14303  clearSosprintPhoto
 14375  runSosprintDiagnosis
 14520  renderSosprintSuspects
 14549  renderSosprintQuestionStep
 14577  resetSosprintInvestigation
 14587  resetSosprintResolveBox
 14713  loadSosprintHistory
 14762  resumeSosprintConversation
 14826  deleteSosprintConversation
 15030  getSpoolmanUrl
 15041  loadSpoolmanPage
 15109  loadSpoolmanServer
 15145  loadManualSpoolInventory
 15179  _manualSpoolFilterValue
 15187  _manualSpoolFilterState
 15196  _populateManualSpoolFilterOptions
 15216  _applyManualSpoolFiltersAndSort
 15240  _bindManualSpoolFilterListeners
 15266  renderManualSpoolGrid
 15274  _renderManualSpoolCards
 15349  openSpoolInventoryModal
 15426  saveSpoolInventoryEntry
 15458  openSpoolImportModal
 15491  previewSpoolImport
 15527  confirmSpoolImport
 15549  toggleArchiveManualSpool
 15562  deleteManualSpoolFromInventory
 15577  _tf
 15583  applyRoleUI
 15603  _extrasGetPrinters
 15612  _extrasPrinterOptions
 15617  _extrasNumInput
 15621  _initSpoolDetailExtras
 15637  _extrasFmtDate
 15641  _loadSpoolDrying
 15652  _dryPost
 15666  _renderSpoolDrying
 15739  _calibSummary
 15751  _loadSpoolCalib
 15764  _renderSpoolCalib
 15824  _loadSlicerCalibBox
 15853  _partCatLabel
 15858  openPartsModal
 15888  loadParts
 15936  _partsShowForm
 15971  _maintenancePartOptions
 15980  _maintenancePartOptionsHtml
 15986  _refreshMaintenancePartSelect
 15992  _handleMaintenanceResetPart
 16002  checkPartsLowAlerts
 16016  checkDryingDueAlerts
 16031  checkStellioExtrasAlerts
 16038  loadGuests
 16076  createGuest
 16094  _prePrintWarningHtml
 16119  _pushShowProviderFields
 16124  loadPushSettings
 16139  _collectPushSettings
 16149  savePushSettings
 16157  testPush
 16167  _collectMqttSettings
 16183  loadMqttSettings
 16203  refreshMqttStatus
 16215  saveMqttSettings
 16223  testMqtt
 16241  _reportFmtGrams
 16242  _reportFmtHours
 16243  _reportDelta
 16255  _reportTitle
 16259  _reportLoadFreq
 16262  _reportSaveFreq
 16264  _reportIso
 16265  _reportParseIso
 16267  _reportModel
 16293  _reportPeriodLabel
 16309  openMonthlyReport
 16359  _reportShift
 16371  loadReport
 16408  exportReportCsv
 16421  exportReport
 16459  _loadSpoolReport
 16495  loadModelUpdates
 16515  _renderModelUpdates
 16567  autoCheckModelUpdates
 16583  _detailFromSpoolman
 16608  _detailFromManual
 16627  _detailFromTigerTag
 16649  _typicalTempsFor
 16654  showSpoolDetailPopup
 16764  renderSpoolmanGrid
 16817  updateAccountBadge
 16833  showAccountKeyConfigured
 16839  showAccountKeyInput
 16860  saveAccountKey
 16885  nexprintBrowserLogin
 16931  platformBrowserLogin
 16981  makerWorldStep1
 17011  makerWorldStep2
 17033  makerWorldReset
 17043  makerWorldShowLogin
 17051  makerWorldOnConnected
 17068  makerWorldDisconnect
 17084  tigerTagAutoDetectStudio
 17110  tigerTagPasswordLogin
 17139  loadTigerTagStudioDir
 17148  saveTigerTagStudioDir
 17179  tigerTagOnConnected
 17191  tigerTagShowLogin
 17199  tigerTagDisconnect
 17216  loadTigerTagSpools
 17235  startTigerTagAutoRefresh
 17248  renderTigerTagGrid
 17283  loadAccountBadges
 17330  setupNavDragAndDrop
 17367  getNavOrderFromList
 17370  applyNavOrderToSidebar
 17378  applyNavOrderToList
 17386  onNavOrderChanged
 17400  loadNavOrder
 17423  setupEventListeners
 17483  loadSecurityQuestionFor
 17564  showRecoveryCodeModal
 17624  updateHeaderVisibilityForPage
 17661  resetGlobalSearch
 17726  openMobileSidebar
 17731  closeMobileSidebar
 17736  toggleMobileSidebar
 17767  applyLibraryView
 17827  _uploadDroppedFiles
 17864  window.__stellioHandleDroppedPaths
 18018  handleFilePicker
 18053  rebuildFilteredFiles
 18084  _photoErr
 18095  _photoResize
 18103  _photoRefreshIndex
 18125  window._photoIndexCtl
 18130  window.openPhotoSearch
 18191  cancelSemanticSearch
 18213  isSemanticQuery
 18221  setSearchMode
 18246  runSemanticSearch
 18323  handleSearchInput
 18372  clearSearchInput
 18384  getRecentSearches
 18392  saveRecentSearch
 18401  removeRecentSearch
 18406  clearRecentSearches
 18410  renderRecentSearchesDropdown
 18448  setupRecentSearches
 18477  openMobileSearch
 18482  closeMobileSearch
 18490  toggleNavItem
 18581  _openInPcSlicer
 18603  _confirmSendToSlicer
 18764  window.selectFolderFiles
 18781  updateFolderSelectionBar
 18802  window.sendFolderSelectionToSlicer
 18812  window.clearFolderSelection
 18823  window.testFolderFiles
 18824  window.testBatchSend
 18825  window.testBatchPreview
 18843  loadRepairFiles
 18864  _repairCountLabel
 18868  updateRepairHero
 18885  renderRepairFiles
 18903  scanUnanalyzedFiles
 18953  updateRepairBadge
 18961  showRepairDiff
 19006  window.repairFile
 19051  window.repairAndRegenThumb
 19100  loadConverterFiles
 19115  getConverterFilteredList
 19130  renderConverterFiles
 19162  window.toggleConverterFileSelection
 19170  updateConverterActionState
 19192  window.convertSingleFile
 19575  checkPrinterCompatibility
 19611  displayCompatibilityIndicator
 19661  window.addPrinter
 19755  window.loadBambuddyPrinters
 19776  window.editPrinter
 19843  window.loadStats
 19962  _getRatingReasonLabels
 19974  _renderHistoryCostBadge
 19988  toggleCostEditor
 20011  saveHistoryCost
 20047  _renderHistoryRatingBlock
 20070  _resetHistoryRating
 20085  toggleFailureReasonPicker
 20099  _onFailureReasonChange
 20112  confirmFailureRating
 20122  rateHistoryEntry
 20144  _populateHistoryPlatformFilter
 20157  window.applyHistoryFilters
 20161  window.resetHistoryFilters
 20173  _historyFilterParams
 20186  _historyWeekLabel
 20197  _renderHistoryPager
 20210  window.historyGoToWeek
 20216  window.loadHistory
 20331  _refreshHistoryDay
 20340  _historyTraceChip
 20348  _historyTraceButton
 20356  window.toggleHistoryDay
 20364  _checkHistoryFileExists
 20374  window.viewHistoryFile
 20382  window.reprintHistoryFile
 20391  loadDownloadHistory
 20437  window.goToFileInLibrary
 20497  window.clearDownloadHistory
 20509  window.deleteHistoryEntry
 20523  window.clearAllHistory
 20540  loadPrinters
 20551  formatDuration
 20561  renderPrinters
 20615  _setupPrinterCardCameras
 20633  _startPrinterCardCamera
 20650  _stopPrinterCardCamera
 20663  _isResin
 20664  _printerOfflineLogoHtml
 20670  _setPrinterCardOffline
 20691  stopAllPrinterCardCameras
 20697  _costElecLabel
 20699  getPrinterIcon
 20707  _renderSpoolChips
 20734  _miniWidgetSuppressed
 20738  _applyMiniWidgetVisibility
 20750  _updateMiniPrinterWidget
 20777  window.dismissMiniPrinterWidget
 20783  window._openMiniWidgetTarget
 20793  _normalizePrintJobName
 20803  _findLibraryFileForPrintJob
 20818  _printJobThumbError
 20824  _updatePrinterCardJob
 20855  initAccountCardsCollapsible
 20884  refreshAllPrinters
 20971  _checkMaintenanceBadge
 20994  openMaintenanceModal
 21143  renderMaintenanceBrandRecommendations
 21166  onMaintenanceBrandChange
 21182  quickAddRecommendedTask
 21199  loadMaintenanceTasks
 21227  renderMaintenanceTasks
 21270  toggleEditMaintenanceTask
 21294  saveMaintenanceTaskEdit
 21318  addMaintenanceTask
 21342  resetMaintenanceTask
 21356  deleteMaintenanceTask
 21370  addManualHours
 21392  startMaintenanceDueChecker
 21398  checkMaintenanceDueGlobal
 21415  showMaintenanceAlertPopup
 21439  checkLowStockOnStartup
 21451  showLowStockToast
 21487  showLowStockListPopup
 21521  _openShopUrl
 21525  showLowStockShopPopup
 21663  openPrinterMonitor
 21687  initMonitorUI
 21749  fetchAndUpdateMonitor
 21756  updateMonitorUI
 21831  _formatPrinterFinishedAt
 21844  loadPrinterCamera
 21878  closePrinterMonitor
 21892  renderTempRow
 21901  refreshPrinterStatus
 21906  deletePrinter
 21924  window.openAddPrinterModal
 21941  _printerTypeLabel
 21946  window.discoverPrinters
 21986  window.applyDiscoveredPrinter
 22012  window.togglePrinterFields
 22061  window.manualCheckUpdate
 22387  window.showQuitConfirmation
 22434  loadAppVersion
 22460  onDiagnosticAccordToggle
 22475  refreshDebugSessionStatus
 22489  enableDebugSessionAndRestart
 22517  startDiagnosticConsolePoll
 22527  stopDiagnosticConsolePoll
 22533  pollDiagnosticConsole
 22568  _journalFolder
 22574  openJournalModal
 22580  loadJournal
 22611  undoJournalEntry
 22623  _loadDashboardHealth
 22644  openHealthAlertsPopup
 22678  _trashKindLabel
 22682  _trashLeft
 22688  _trashSub
 22697  _fetchTrashItems
 22706  _updateTrashBadge
 22712  refreshTrashBadge
 22718  showTrashedToast
 22733  _loadDashboardTrash
 22753  _trashRefreshViews
 22762  restoreTrashItem
 22778  window.restoreTrashBatch
 22780  purgeTrashItem
 22793  emptyTrash
 22806  saveTrashRetention
 22814  openTrashModal
 22820  loadTrashModal
 22849  _loadDashboardChangelog
 22870  _healthDuration
 22875  _healthRows
 22897  refreshDiagnosticHealth
 22918  copyDiagnosticHealth
 22936  cancelIntegrityCheck
 22942  cancelThumbQueue
 22954  clearDiagnosticConsole
 22960  exportDiagnosticLogs
 24873  _applyCostSpoolSelection
 24885  _applyCostPrinterSelection
 25778  _isHiddenPlatePath
 25782  projectFileThumb
 25793  window.openProjectFile3D
 25808  window.openProjectFileInSlicer
 25814  refreshProjectsViews
 25823  _pickerShowError
 25829  _pickerClearError
 25841  renderProjectsGrid
 25877  window.setProjectsFilter
 25884  loadProjects
 25904  renderProjectCard
 25938  window.openProjectFormModal
 25982  window.saveProjectForm
 26020  window.deleteProjectConfirm
 26034  window.openProjectDetailModal
 26058  _gcodeItemHtml
 26088  window.openProjectGcodeInSlicer
 26101  window.downloadProjectGcode
 26127  _projectGcodeSectionHtml
 26140  window.uploadProjectGcodes
 26161  window.openFileGcodesModal
 26183  _renderFileGcodes
 26201  window.uploadFileGcodes
 26222  window.deleteFileGcode
 26232  window.saveProjectGcodeNotes
 26240  window.deleteProjectGcode
 26249  refreshProjectDetail
 26303  _scheduleProjectDetailRefresh
 26332  window.updateProjectFileQty
 26352  window.setProjectFileNeeded
 26367  window.removeProjectFile
 26381  window.openProjectFilePicker
 26388  window.openAddToProjectModal
 26467  window.openProjectFormForFile
 26474  window.confirmAddFileToProjects
 26494  window.confirmAddFilesToProject
 26515  window.openSelectionProjectModal
 26548  window.selectionOpenNewProject
 26555  window.selectionOpenExistingProjectList
 26584  window.confirmSendSelectionToProjects
 26606  _detectMobileBrowserContext
 26621  _renderPwaBrowserHint
 26653  window.openRemoteQRModal
 26659  window.openApkQRModal
 26681  window.copyApkDownloadUrl
 26692  window.setQrFormat
 26704  _loadQrCode
 26737  window.toggleRemoteAccessEnabled
 26764  window.loadRemoteAccess
 26843  window.saveFixedRemoteAccess
 26875  window.disableFixedRemoteAccess
 26896  window.saveCustomRemoteAccess
 26929  window.disableCustomRemoteAccess
 26950  window.copyRemoteUrl
 27093  suggestBedSize
 27103  applyBedSizeSuggestion
 27130  _reportRoundRect
 27134  _reportFit
 27140  _reportLoadImage
 27148  _renderPrintReportCanvas
 27240  window.openPrintReport
 27300  _workshopStatusInfo
 27307  _workshopTileHtml
 27334  _workshopRefresh
 27356  _workshopTick
 27360  _workshopKeepAwake
 27363  window.openWorkshopMode
 27420  window.onPrinterMeterKindChange
 27433  _collectMeterConfig
 27446  _fillMeterFields
 27459  window.testPrinterMeter
 27490  _refreshMeters
 27507  _startMeterPolling
 27512  window.openEnergyModal
 27532  _renderEnergy
 27565  window.deleteEnergySession
 27574  _fmtBytes
 27575  window.openTimelapseModal
 27595  _renderTimelapseList
 27630  window.saveTimelapseInterval
 27638  window.deleteTimelapse
 27646  loadTimelapsesPage
 27675  window.openStatusLinksModal
 27744  _acctCollapsedState
 27745  _acctSaveCollapsed
 27746  _acctResetOpen
 27748  refreshAcctModelsNav
 27775  _acctDate
 27781  _acctCard
 27809  loadAcctModels
 27855  _acctDestPopup
 27932  _acctDownloadUrls
 27992  runAcctDiagnostic
 28016  loadPrintablesAccount
 28028  savePrintablesAccount
 28041  disconnectPrintables
 28051  exportSpoolTag
 28064  _ofdLoadStatus
 28088  _ofdSearch
 28114  _ofdAdd
 28129  _ofdRefresh
 28141  _ofdImportFile
 28156  _optPick
 28175  _optImport
 28190  _ofdTab
 28201  openFilamentCatalogModal
 28377  _fetchPrintedFiles
 28383  _printedBaseName
 28384  _printedBadges
 28391  _printedWhen
 28396  removePrintedFile
 28412  loadPrintedPage
 28419  renderPrintedPage
 28463  _loadDashboardPrinted
 28554  runMerge3mf
 28630  _refreshLicenseBadge
 28644  _initLicenseBadge
 28720  _getUsageProfile
 28721  applyUsageProfile
 28905  window.StellioServerSlice
 29051  window.StellioExt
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

### `interface/suite.js` (33 fonctions de premier niveau)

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
   554  openSkipped
   600  installFlow
   878  plateEditor
  1206  serverEdition
  1208  build
  1211  addReset
  1226  show
  1241  onShow
  1250  onShowPlugins
  1259  open
  1275  pvTheme
  1280  pvPost
  1281  pvApi
  1329  busyRunning
  1359  openPluginView
  1374  paintPluginNav
  1380  refreshPluginNav
  1389  wirePluginNav
  1401  applyHostFeatures
  1426  registerTab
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
   151  addHeaderButton
   162  decorateCards
   186  start
```

## 7. Langues

| Langue | Clés |
|---|---|
| `de.json` | 4206 |
| `en.json` | 4206 |
| `es.json` | 4206 |
| `fr.json` | 4206 |
| `it.json` | 4206 |
| `ja.json` | 4206 |
| `pt.json` | 4206 |
| `zh.json` | 4206 |

## 8. Autres dossiers

| Dossier | Contenu | Fichiers |
|---|---|---|
| `tests/` | tests Pytest (API, navigateur avec Playwright) et vérifications du relais en Node (`*.mjs`) | 105 |
| `tools/` | outils de maintenance (génération de cartes, signature de plugins, notes de version, démarrage à blanc) | 19 |
| `sdk/` | SDK Python et JavaScript de l'API publique | 15 |
| `browser-extension/` | extension « Envoyer vers Stellio » (Chrome, Edge, Firefox) | 9 |
| `relay/` | relais Cloudflare Worker des signalements (issues GitHub) et nettoyage des pièces jointes | 5 |
| `apk-src/` | application Android compagnon (Java) | 22 |
| `packaging/` | lanceur et fichiers de construction des installateurs | 3 |
| `docs/` | documentation (architecture, sécurité, API, plugins, confidentialité, traductions du README) | 262 |
| `.github/` | workflows de construction, de signature et de publication | 11 |

Tests : 96 fichiers `tests/test_*.py`. Instantané des routes : `routes.json` (`python tests/route_contract.py --update` après un ajout de route).
