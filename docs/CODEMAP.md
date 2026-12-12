# CODEMAP — Stellio v1.3.5

Carte de navigation du code, **générée** par `tools/gen_codemap.py` (numéros de ligne exacts pour cette version). Ne pas la modifier à la main : relancer le script. L'ancienne carte rédigée à la main (jusqu'à la 1.0.7, numéros de ligne périmés) est conservée dans `docs/CODEMAP-historique.md`.

## 1. Vue d'ensemble

| Élément | Fichier | Lignes |
|---|---|---|
| Serveur Flask (routes, base SQLite, services) | `main.py` | 29982 |
| Interface (une seule page) | `interface/index.html` | 5974 |
| Logique de l'interface | `interface/script.js` | 29797 |
| Styles | `interface/style.css` | 11261 |

- Version : `CURRENT_VERSION = "1.3.5"` (`main.py` l.21596).
- Pas de framework front : les pages sont des `<div class="page" id="page-*">` affichées/masquées, les fenêtres ont l'id `modal-*`.
- Toutes les chaînes de l'interface passent par l'i18n (`languages/*.json`, `data-i18n` / `I18N.t`).

## 2. `main.py` — routes

| Ligne | Méthodes | Chemin | Fonction |
|---|---|---|---|
| 9340 | POST | `/api/files/analyze` | `api_analyze_file` |
| 9432 | GET | `/` | `index` |
| 9432 | GET | `/index.html` | `index` |
| 9437 | GET | `/script.js` | `ui_script` |
| 9442 | GET | `/paged.js` | `ui_paged_script` |
| 9447 | GET | `/v113.js` | `ui_v113_script` |
| 9453 | GET | `/planning.js` | `ui_planning_script` |
| 9460 | GET | `/suite.js` | `suite_js` |
| 9465 | GET | `/assistant.js` | `ui_assistant_script` |
| 9470 | GET | `/api_tokens.js` | `ui_api_tokens_script` |
| 9475 | GET | `/loginlog.js` | `ui_loginlog_script` |
| 9480 | GET | `/trace.js` | `ui_trace_script` |
| 9484 | GET | `/management.js` | `ui_management_script` |
| 9488 | GET | `/filament_tags.js` | `ui_filament_tags_script` |
| 9493 | GET | `/style.css` | `ui_style` |
| 9498 | GET | `/sw.js` | `ui_service_worker` |
| 9558 | GET | `/api/auth/first-launch` | `api_first_launch` |
| 9614 | POST | `/api/auth/register` | `api_register` |
| 9662 | POST | `/api/auth/login` | `api_login` |
| 9707 | POST | `/api/auth/logout` | `api_logout` |
| 9714 | GET | `/api/auth/me` | `api_me` |
| 9721 | GET | `/api/auth/guests` | `api_guests_list` |
| 9736 | POST | `/api/auth/guests` | `api_guests_create` |
| 9760 | PUT | `/api/auth/guests/<int:guest_id>` | `api_guests_update` |
| 9781 | DELETE | `/api/auth/guests/<int:guest_id>` | `api_guests_delete` |
| 9797 | GET | `/api/auth/security-question` | `api_get_security_question` |
| 9815 | POST | `/api/auth/recovery-code/regenerate` | `api_regenerate_recovery_code` |
| 9835 | POST | `/api/auth/reset-with-recovery` | `api_reset_with_recovery` |
| 9882 | GET | `/api/app-config` | `api_app_config` |
| 9892 | GET | `/api/sources` | `api_get_sources` |
| 9971 | GET | `/api/sources/status` | `api_sources_status` |
| 10025 | GET | `/api/sources/suggestions` | `api_source_suggestions` |
| 10077 | POST | `/api/sources` | `api_add_source` |
| 10119 | POST | `/api/sources/drop` | `api_add_sources_from_drop` |
| 10190 | POST | `/api/files/upload-drop` | `api_upload_dropped_files` |
| 10270 | PUT | `/api/sources/<int:source_id>` | `api_update_source` |
| 10323 | DELETE | `/api/sources/<int:source_id>` | `api_delete_source` |
| 10397 | GET | `/api/accounts` | `api_get_accounts` |
| 10415 | GET | `/api/accounts/<platform>` | `api_get_account` |
| 10438 | GET | `/api/accounts/<platform>/key` | `api_get_account_key` |
| 10462 | POST | `/api/accounts/thingiverse/validate` | `validate_thingiverse_account` |
| 10549 | POST | `/api/accounts` | `api_save_account` |
| 10727 | POST | `/api/accounts/nexprint/browser-login` | `api_nexprint_browser_login` |
| 10810 | GET | `/api/accounts/nexprint/browser-login/status` | `api_nexprint_browser_login_status` |
| 10982 | POST | `/api/accounts/<platform>/browser-login` | `api_platform_browser_login` |
| 11089 | GET | `/api/accounts/<platform>/browser-login/status` | `api_platform_browser_login_status` |
| 11098 | POST | `/api/accounts/printables` | `api_save_printables_account` |
| 11122 | DELETE | `/api/accounts/<platform>` | `api_delete_account` |
| 11196 | GET | `/api/file/mesh` | `api_file_mesh` |
| 11335 | GET | `/api/file/plate-count` | `api_file_plate_count` |
| 11572 | POST | `/api/files/split-plates` | `api_split_plates` |
| 11651 | GET | `/api/files/split-plates/<job_id>` | `api_split_plates_status` |
| 11662 | POST | `/api/files/split-plates/<job_id>/cancel` | `api_split_plates_cancel` |
| 11820 | POST | `/api/ui/activity` | `api_ui_activity` |
| 11829 | GET | `/api/thumb` | `api_get_thumb` |
| 12004 | GET | `/api/thumb/failures` | `api_thumb_failures` |
| 12016 | POST | `/api/thumb/check` | `api_check_thumb` |
| 12159 | GET | `/api/journal` | `api_journal_list` |
| 12189 | POST | `/api/journal/undo` | `api_journal_undo` |
| 12232 | POST | `/api/thumb/cancel` | `api_thumb_cancel` |
| 12258 | GET | `/api/thumb/progress` | `api_thumb_progress` |
| 12297 | POST | `/api/thumb/pause` | `api_thumb_pause` |
| 12308 | GET | `/api/thumb/summary` | `api_thumb_summary` |
| 12318 | POST | `/api/thumb/generate-now` | `api_generate_thumb_now` |
| 12357 | POST | `/api/thumb/regen-batch` | `api_regen_thumb_batch` |
| 12398 | POST | `/api/analysis/run` | `api_analysis_run` |
| 12406 | POST | `/api/files/analyze-now` | `api_analyze_now` |
| 12418 | GET | `/api/tags` | `api_get_tags` |
| 12430 | POST | `/api/tags` | `api_create_tag` |
| 12454 | PUT | `/api/tags/<int:tag_id>` | `api_update_tag` |
| 12479 | DELETE | `/api/tags/<int:tag_id>` | `api_delete_tag` |
| 12497 | POST | `/api/tags/restore` | `api_restore_tag` |
| 12522 | POST | `/api/files/tags` | `api_assign_tags` |
| 12550 | POST | `/api/files/tags/bulk-add` | `api_assign_tags_bulk_add` |
| 13297 | GET | `/api/files/print-columns` | `api_file_print_columns` |
| 13418 | GET | `/api/files/summary` | `api_files_summary` |
| 13447 | POST | `/api/files/lookup` | `api_files_lookup` |
| 13479 | GET | `/api/files` | `api_get_files` |
| 13682 | GET | `/api/files/changes` | `api_check_changes` |
| 13722 | POST | `/api/files/invalidate-cache` | `api_invalidate_cache_route` |
| 13728 | GET | `/api/scan/status` | `api_scan_status` |
| 13734 | GET | `/api/scan/delta` | `scan_delta` |
| 13755 | POST | `/api/files/share` | `api_create_share_link` |
| 13791 | GET | `/api/slicer-fetch/<token>/<path:fname>` | `slicer_fetch_file` |
| 13823 | GET | `/share/<token>` | `download_shared_file` |
| 13870 | GET | `/api/peer/handshake` | `api_peer_handshake` |
| 13880 | POST | `/api/peer/receive-file` | `api_peer_receive_file` |
| 14113 | POST | `/api/files/open-with` | `api_open_file_with` |
| 14152 | GET | `/api/files/exists` | `api_file_exists` |
| 14210 | POST | `/api/files/restore-batch` | `api_restore_trash_batch` |
| 14291 | POST | `/api/files/rename` | `api_rename_file` |
| 14360 | GET | `/api/files/duplicates` | `api_find_duplicates` |
| 14474 | GET | `/api/files/duplicates/similar` | `api_find_similar_duplicates` |
| 14571 | GET | `/api/stats` | `api_get_stats` |
| 14713 | GET | `/api/print-history` | `api_get_print_history` |
| 14818 | DELETE | `/api/print-history/<int:entry_id>` | `api_delete_print_history` |
| 14836 | DELETE | `/api/print-history/clear` | `api_clear_print_history` |
| 14876 | POST | `/api/print-history/manual` | `api_manual_print_history` |
| 14976 | GET | `/api/printed-files` | `api_printed_files` |
| 15000 | DELETE | `/api/print-history/by-file` | `api_print_history_delete_by_file` |
| 15065 | POST | `/api/print-history/sent` | `api_print_history_mark_sent` |
| 15094 | GET | `/api/print-history/by-file` | `api_print_history_by_file` |
| 15126 | POST | `/api/print-history/<int:entry_id>/rate` | `api_rate_print_history` |
| 15167 | POST | `/api/print-history/<int:entry_id>/cost` | `api_set_print_history_cost` |
| 15211 | GET | `/api/print-photos` | `api_get_print_photos` |
| 15241 | POST | `/api/print-photos` | `api_add_print_photo` |
| 15293 | GET | `/api/print-photos/<int:photo_id>/image` | `api_get_print_photo_image` |
| 15312 | PATCH | `/api/print-photos/<int:photo_id>` | `api_update_print_photo` |
| 15330 | DELETE | `/api/print-photos/<int:photo_id>` | `api_delete_print_photo` |
| 15351 | POST | `/api/browse-folder` | `api_browse_folder` |
| 15373 | POST | `/api/files/move` | `api_move_file` |
| 15467 | POST | `/api/files/decompress` | `api_decompress_archive` |
| 15532 | POST | `/api/archive/extract-entry` | `api_archive_extract_entry` |
| 15571 | POST | `/api/files/cleanup-archive` | `api_cleanup_archive` |
| 16525 | POST | `/api/slicer/pre-slice-estimate` | `api_request_slice_estimate` |
| 16570 | GET | `/api/slicer/pre-slice-estimate` | `api_get_slice_estimate` |
| 16817 | GET | `/api/slicer/process-profiles` | `api_slicer_process_profiles` |
| 16850 | POST | `/api/slicer/send` | `api_send_to_slicer` |
| 17048 | POST | `/api/slicer/send-batch` | `api_slicer_send_batch` |
| 17155 | POST | `/api/picker/folder` | `api_pick_folder` |
| 17175 | POST | `/api/picker/file` | `api_pick_file` |
| 17200 | POST | `/api/test-connection` | `api_test_connection` |
| 17296 | POST | `/api/download/create-folder` | `api_create_download_folder` |
| 17458 | GET | `/api/download/progress/<int:download_id>` | `api_download_progress` |
| 17473 | POST | `/api/download/cancel/<int:download_id>` | `api_download_cancel` |
| 18013 | POST | `/api/accounts/makerworld/login` | `makerworld_login_step1` |
| 18046 | POST | `/api/accounts/makerworld/verify` | `makerworld_login_step2` |
| 18075 | DELETE | `/api/accounts/makerworld/disconnect` | `makerworld_disconnect` |
| 18609 | POST | `/api/download/preview` | `api_download_preview` |
| 18654 | POST | `/api/download` | `api_download_file` |
| 19406 | GET | `/api/download-history` | `api_get_download_history` |
| 19425 | DELETE | `/api/download-history/clear` | `api_clear_download_history` |
| 19441 | GET | `/api/file/data` | `api_get_file_data` |
| 19497 | GET | `/api/model-notes` | `api_model_notes_get` |
| 19512 | PUT | `/api/model-notes` | `api_model_notes_put` |
| 19537 | GET | `/api/favorites` | `api_get_favorites` |
| 19557 | POST | `/api/favorites` | `api_toggle_favorite` |
| 19595 | GET | `/api/print-queue` | `api_get_print_queue` |
| 19613 | POST | `/api/print-queue` | `api_add_to_print_queue` |
| 19648 | DELETE | `/api/print-queue` | `api_remove_from_print_queue` |
| 19671 | POST | `/api/print-queue/reorder` | `api_reorder_print_queue` |
| 19695 | POST | `/api/presence/heartbeat` | `api_presence_heartbeat` |
| 19721 | GET | `/api/presence/active` | `api_presence_active` |
| 19749 | GET | `/api/notifications` | `api_get_notifications` |
| 19977 | POST | `/api/notifications` | `api_create_notification` |
| 20019 | POST | `/api/notifications/<int:notif_id>/read` | `api_mark_notification_read` |
| 20085 | GET | `/api/notifications/all` | `api_notifications_all` |
| 20118 | POST | `/api/notifications/clear-read` | `api_notifications_clear_read` |
| 20130 | POST | `/api/notifications/read-all` | `api_mark_all_notifications_read` |
| 20149 | DELETE | `/api/notifications/<int:notif_id>` | `api_delete_notification` |
| 20178 | GET | `/api/projects` | `api_get_projects` |
| 20220 | POST | `/api/projects` | `api_create_project` |
| 20253 | GET | `/api/projects/<int:project_id>` | `api_get_project` |
| 20299 | PUT | `/api/projects/<int:project_id>` | `api_update_project` |
| 20330 | DELETE | `/api/projects/<int:project_id>` | `api_delete_project` |
| 20366 | POST | `/api/projects/restore` | `api_restore_project` |
| 20399 | POST | `/api/projects/<int:project_id>/files` | `api_add_project_files` |
| 20433 | PUT | `/api/projects/<int:project_id>/files` | `api_update_project_file` |
| 21018 | GET | `/api/feedback/config` | `api_feedback_config` |
| 21029 | GET | `/api/system/modules` | `api_system_modules` |
| 21315 | GET | `/api/diagnostic/health` | `api_diagnostic_health` |
| 21327 | GET | `/api/logs/export` | `api_export_logs` |
| 21339 | POST | `/api/logs/export-native` | `api_export_logs_native` |
| 21372 | GET | `/api/logs/tail` | `api_logs_tail` |
| 21412 | GET | `/api/debug/session` | `api_debug_session_status` |
| 21418 | POST | `/api/debug/enable` | `api_debug_session_enable` |
| 21431 | GET | `/api/settings` | `api_get_settings` |
| 21466 | POST | `/api/settings/undo` | `api_undo_settings` |
| 21480 | POST | `/api/settings` | `api_save_settings` |
| 21620 | GET | `/api/suggestions` | `api_get_suggestions` |
| 21681 | GET | `/api/onboarding/status` | `api_onboarding_status` |
| 21715 | POST | `/api/onboarding/dismiss` | `api_onboarding_dismiss` |
| 21728 | GET | `/api/changelog/latest` | `api_changelog_latest` |
| 21754 | GET | `/api/changelog/recent` | `api_changelog_recent` |
| 21775 | POST | `/api/changelog/seen` | `api_changelog_seen` |
| 22298 | GET | `/api/update/check` | `api_check_update` |
| 22322 | GET | `/api/update/version` | `api_get_version` |
| 22331 | POST | `/api/update/download` | `api_download_update` |
| 22356 | POST | `/api/update/install` | `api_install_update` |
| 22372 | GET | `/api/printers` | `api_get_printers` |
| 22412 | POST | `/api/printers` | `api_add_printer` |
| 22474 | GET | `/api/printers/discover` | `api_discover_printers` |
| 22537 | GET | `/api/printers/<int:pid>/job-thumb` | `api_printer_job_thumb` |
| 22565 | GET | `/api/printers/<int:pid>/status` | `api_printer_status` |
| 22620 | POST | `/api/printers/<int:pid>/upload` | `api_printer_upload` |
| 22651 | PUT | `/api/printers/<int:pid>/brand` | `api_printer_set_brand` |
| 22675 | PUT | `/api/printers/<int:pid>/power` | `api_printer_set_power` |
| 22704 | GET | `/api/printers/<int:pid>/camera/stream` | `api_printer_camera_stream` |
| 22749 | PUT | `/api/printers/<int:pid>` | `api_edit_printer` |
| 22836 | DELETE | `/api/printers/<int:pid>` | `api_delete_printer` |
| 22958 | POST | `/api/bambuddy/printers` | `api_bambuddy_printers` |
| 22991 | GET | `/api/printers/<int:pid>/camera/bambuddy` | `api_printer_camera_bambuddy` |
| 23380 | GET | `/api/printers/<int:pid>/camera` | `api_printer_camera` |
| 23448 | GET | `/api/printers/<int:pid>/maintenance` | `api_printer_maintenance_list` |
| 23505 | POST | `/api/printers/<int:pid>/maintenance` | `api_printer_maintenance_create` |
| 23544 | POST | `/api/printers/maintenance/<int:task_id>/reset` | `api_printer_maintenance_reset` |
| 23584 | PUT | `/api/printers/maintenance/<int:task_id>` | `api_printer_maintenance_update` |
| 23623 | DELETE | `/api/printers/maintenance/<int:task_id>` | `api_printer_maintenance_delete` |
| 23641 | POST | `/api/printers/<int:pid>/hours/add` | `api_printer_add_hours` |
| 23667 | GET | `/api/printers/maintenance/due` | `api_printer_maintenance_due` |
| 23827 | POST | `/api/app/quit` | `api_quit_app` |
| 23846 | POST | `/api/app/save-cache` | `api_save_cache` |
| 23935 | POST | `/api/ollama/sos-print/questions` | `api_ollama_sos_print_questions` |
| 24034 | POST | `/api/ollama/sos-print/next-question` | `api_ollama_sos_print_next_question` |
| 24229 | POST | `/api/ollama/sos-print` | `api_ollama_sos_print` |
| 24491 | GET | `/api/sos-print/conversations` | `api_sos_print_conversations_list` |
| 24514 | GET | `/api/sos-print/conversations/<int:conv_id>` | `api_sos_print_conversation_get` |
| 24523 | DELETE | `/api/sos-print/conversations/<int:conv_id>` | `api_sos_print_conversation_delete` |
| 24551 | GET | `/api/sos-print/conversations/photo/<path:filename>` | `api_sos_print_conversation_photo` |
| 24573 | POST | `/api/sos-print/conversations/<int:conv_id>/photo` | `api_sos_print_conversation_add_photo` |
| 24598 | POST | `/api/sos-print/conversations/<int:conv_id>/resolve` | `api_sos_print_conversation_resolve` |
| 24630 | POST | `/api/sos-print/conversations/<int:conv_id>/reopen` | `api_sos_print_conversation_reopen` |
| 24640 | POST | `/api/ollama/semantic-search` | `api_ollama_semantic_search` |
| 24968 | POST | `/api/ollama/recommend-profile` | `api_ollama_recommend_profile` |
| 25219 | POST | `/api/nesting/arrange` | `api_nesting_arrange` |
| 25322 | POST | `/api/ollama/recommend-profile-batch` | `api_ollama_recommend_profile_batch` |
| 25497 | GET | `/api/ai/restock-check` | `api_ai_restock_check` |
| 25685 | GET | `/api/eco/estimate` | `api_eco_estimate` |
| 25851 | POST | `/api/accounts/tigertag/login` | `tigertag_password_login` |
| 26060 | POST | `/api/accounts/tigertag/auto-detect-studio` | `tigertag_auto_detect_studio` |
| 26142 | GET | `/api/filament/spools` | `api_filament_spools` |
| 26276 | GET | `/api/links` | `api_links` |
| 26419 | GET | `/api/filament/buy-links` | `api_filament_buy_links` |
| 26557 | GET | `/api/reports/monthly` | `api_report_monthly` |
| 26576 | GET | `/api/reports/period` | `api_report_period` |
| 26684 | POST | `/api/reports/export` | `api_report_export` |
| 26697 | POST | `/api/reports/export-native` | `api_report_export_native` |
| 26731 | GET | `/api/filament/spool-report` | `api_spool_report` |
| 27051 | POST | `/api/model-updates/check` | `api_model_updates_check` |
| 27065 | GET | `/api/model-updates` | `api_model_updates_list` |
| 27092 | POST | `/api/model-updates/<int:item_id>/dismiss` | `api_model_updates_dismiss` |
| 27718 | GET | `/api/filament/shop-availability` | `api_filament_shop_availability` |
| 27732 | GET | `/api/filament/low-stock` | `api_filament_low_stock` |
| 27896 | GET | `/api/filament/restock` | `api_filament_restock` |
| 27965 | POST | `/api/filament/restock/flag` | `api_filament_restock_flag` |
| 27992 | POST | `/api/filament/restock/snooze` | `api_filament_restock_snooze` |
| 28091 | POST | `/api/files/pre-print-check` | `api_pre_print_check` |
| 28184 | GET | `/api/filament/compatibility` | `api_filament_compatibility` |
| 28266 | GET | `/api/filament/printable-files` | `api_filament_printable_files` |
| 28316 | GET | `/api/filament/printable-now` | `api_filament_printable_now` |
| 28389 | GET | `/api/filament/tigertag` | `api_list_tigertag_spools` |
| 28596 | POST | `/api/filament/manual/import/preview` | `api_manual_spools_import_preview` |
| 28618 | POST | `/api/filament/manual/import` | `api_manual_spools_import` |
| 28734 | GET | `/api/slicers/installed` | `api_slicers_installed` |
| 28748 | GET | `/api/slicers/discover` | `api_slicers_discover` |
| 28782 | POST | `/api/slicers/discover/decline` | `api_slicers_discover_decline` |
| 28790 | GET | `/manifest.json` | `pwa_manifest` |
| 28825 | GET | `/api/network-info` | `api_network_info` |
| 28835 | GET | `/api/ping` | `api_ping` |
| 29058 | GET | `/api/qrcode` | `api_qrcode` |
| 29128 | GET | `/api/remote-access` | `api_remote_access` |
| 29138 | POST | `/api/remote-access/toggle` | `api_remote_access_toggle` |
| 29196 | POST | `/api/remote-access/custom` | `api_remote_access_custom` |
| 29218 | POST | `/api/remote-access/disable-custom` | `api_remote_access_disable_custom` |
| 29235 | POST | `/api/remote-access/configure` | `api_remote_access_configure` |
| 29263 | POST | `/api/remote-access/disable-fixed` | `api_remote_access_disable_fixed` |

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
  1154  def _smb_host_is_paused
  1158  def _smb_host_mark_down
  1171  def _machine_is_modest
  1182  def _rss_cap_bytes
  1192  def _process_rss
  1203  def _trim_memory
  1227  def _trim_memory_if_needed
  1236  def _low_memory
  1262  def _thumb_resources_line
  1279  def _machine_saturated
  1287  def _thumb_floor_workers
  1291  def _thumb_allowed_workers
  1336  def _thumb_session_note_start
  1349  def _thumb_session_note_result
  1357  def _thumb_session_maybe_finish
  1373  def get_thumb_timeout
  1386  def _wv_dialog
  1392  def _wv_save_dialog
  1409  def _webview2_runtime_version
  1480  def _find_chromium_app_browser
  1495  def _open_app_window_fallback
  1516  def _tell_window_fallback
  1539  def _start_tray_icon
  1689  def _lower_thread_priority
  1711  def _prevent_system_sleep
  1751  def _server_bind_host
  1756  def get_base_path
  1759  def get_data_path
  1774  def _detect_server_edition
  1791  def _port_is_free
  1803  def _port_held_by_stellio
  1813  def _resolve_server_port
  1838  def _local_port
  1894  def _trash_retention_seconds
  1903  def _trash_save_manifest
  1916  def _trash_load_registry
  1934  def _purge_expired_trash
  1956  def journal_log
  1979  def _journal_convert_results
  1986  def _move_file_to_trash
  2030  def setup_logging
  2097  def _check_required_modules
  2163  def _modules_report_get
  2173  def _modules_report_background
  2188  def formatSize
  2199  def _setup_rar_tool
  2229  def _setup_ffmpeg_tool
  2278  def load_settings
  2288  def save_settings
  2299  def _get_startup_launch_command
  2310  def _get_startup_launch_args
  2321  def _macos_launch_agent_path
  2324  def _linux_autostart_desktop_path
  2327  def _read_startup_registry_command
  2341  def is_startup_enabled
  2349  def is_startup_minimized
  2363  def set_startup_enabled
  2447  def save_cache_on_exit
  2479  def _cleanup_expired_shares
  2491  def _cleanup_slicer_fetch_links
  2498  def _smb_kwargs_for_path
  2522  def encrypt_password
  2533  def _decrypt_v2
  2541  def decrypt_password
  2589  def _is_encrypted_format
  2592  def _is_legacy_encrypted
  2595  def decrypt_account_secret
  2603  def _safe_int
  2611  def migrate_account_passwords_to_random_iv
  2652  def upgrade_legacy_secrets_to_gcm
  2696  def migrate_printer_api_keys
  2718  def get_db
  2727  def _tags_for_paths
  2743  def init_db
  3130  def migrate_print_history
  3174  def migrate_printer_maintenance
  3207  def migrate_stellio_extras
  3324  def migrate_print_photos
  3338  def migrate_manual_filament_spools
  3370  def migrate_users_recovery_code
  3393  def stamp_schema_version
  3459  def _build_bambu_result_from_state
  3527  class BambuPersistentConnection
  3615  def _ensure_bambu_connection
  3635  def _stop_bambu_connection
  3642  def _generate_bambu_mjpeg_stream
  3707  def _generate_bambu_auto_stream
  3718  def _generate_bambu_rtsp_mjpeg_stream
  3772  def _elegoo_sdcp_discover
  3793  def _elegoo_cc2_serial_from_http
  3808  def _elegoo_cc2_deep_merge
  3816  def _elegoo_cc2_register_ok
  3823  def _elegoo_cc2_discover
  3842  def _hosted
  3852  def _safe_quote_pdf_filename
  3861  def _ensure_quote_columns
  3868  def _migrate_legacy_quote_logo
  3874  def _discover_usb_if_loaded
  3879  def _discover_bambu_ssdp
  3926  def _sdcp_is_resin
  3936  def _discover_photon
  3979  def _discover_elegoo_broadcast
  4052  def _discover_flashforge
  4091  def _get_all_lan_prefixes
  4110  def _scan_lan_for_printers
  4197  def _build_elegoo_sdcp_result
  4221  class ElegooSDCPConnection
  4358  def _ensure_elegoo_sdcp_connection
  4378  def _stop_elegoo_sdcp_connection
  4385  def _build_creality_result
  4420  class CrealityConnection
  4505  def _ensure_creality_connection
  4520  def _stop_creality_connection
  4527  def _build_flashforge_result
  4550  class FlashForgePersistentConnection
  4625  def _ensure_flashforge_connection
  4645  def _stop_flashforge_connection
  4662  def _klipper_gcode_meta
  4688  def _klipper_gcode_bounds
  4695  def _build_elegoo_cc2_result
  4723  class ElegooCC2Connection
  4866  def _ensure_elegoo_cc2_connection
  4891  def _fetch_klipper_spoolman_active_spool
  4927  def _stop_elegoo_cc2_connection
  4941  def _clean_external_url
  4957  def _printers_ext_reload
  4984  def _local_printer_reachable
  4999  def _pbase
  5010  def _pbase_is_external
  5014  def _extra_printer_port
  5022  class PrinterManager
  5508  def parse_printer_config
  5527  def is_first_launch
  5535  def hash_pw
  5540  def _scrypt_hex
  5543  def hash_pw_strong
  5547  def verify_pw_strong
  5568  def _is_legacy_hash
  5577  def generate_recovery_code
  5584  def normalize_answer
  5587  def hash_answer
  5590  def verify_answer
  5593  def login_required
  5611  def _block_source_files
  5635  def _request_is_https
  5645  class _AutoSecureSessionInterface
  5658  def _desktop_url
  5665  def _own_ip_addresses
  5690  def _browser_blocked_response
  5709  def _is_extension_origin
  5714  def _extension_cors_preflight
  5727  def _extension_cors_headers
  5735  def _desktop_only_guard
  5757  def _desktop_only_cookie
  5764  def _csrf_protect
  5808  def _is_viewer
  5811  def _viewer_sanitize
  5820  def _viewer_guard
  5860  def _gzip_big_json
  5888  def _gzip_static_files
  5928  def _set_security_headers
  5958  def _handle_payload_too_large
  5962  def _handle_internal_error
  5972  def _step_to_trimesh
  6001  def _amf_to_trimesh
  6076  def _stl_huge_limit
  6091  class ModelTooLargeError
  6095  def _stl_is_huge
  6105  def _stl_binary_count
  6122  def _stl_looks_ascii
  6127  def _stl_is_ascii
  6140  def _stl_ascii_chunks
  6184  def _stl_iter_chunks
  6203  def stl_stream_stats
  6224  def stl_cluster_decimate
  6262  def _check_mesh_fits_in_memory
  6277  def load_model_mesh
  6316  class UnsafeArchiveError
  6319  def _assert_safe_member_path
  6333  def _assert_archive_limits
  6339  def safe_extract_zip
  6346  def safe_extract_tar
  6361  def safe_extract_rar
  6371  def safe_extract_7z
  6385  def is_virtual_archive_path
  6388  def split_virtual_archive_path
  6392  def read_archive_entry_bytes
  6413  def get_cache_key
  6417  def load_file_cache
  6444  def _read_cache_json_safe
  6465  def _atomic_replace
  6483  def save_file_cache
  6511  def note_deleted_paths
  6523  def drop_recently_deleted
  6543  def invalidate_cache
  6551  def _migrate_file_cache_schema
  6623  def _backfill_multiplate_tags
  6685  def _norm_source_path
  6689  def _cache_add_downloaded_file
  6753  def _invalidate_cache_after_download
  6765  def mark_download_complete_and_refresh_thumbnail
  6783  def process_generation_queue
  6987  def _get_transformed_scene_geometries
  7007  def _concatenate_filtering_outliers
  7045  def _parse_3mf_plate_object_ids
  7077  def get_3mf_plate_count
  7086  def _plate_count_memoized
  7099  def _hex_to_rgb
  7110  def _decode_paint_state
  7144  def _read_3mf_color_context
  7191  def _read_3mf_material_groups
  7209  def _export_colored_stl
  7233  def _fast_parse_mesh_block
  7296  def _resolve_3mf_plate_mesh
  7633  def load_3mf_mesh
  7775  def _build_multiplate_overview_mesh
  7840  def create_fallback_thumbnail
  7878  def _draw_fallback_cube
  7893  def _thumb_base_rgb
  7904  def _clean_preview_background
  7938  def _prusa_mono_filament_rgb
  7958  def _extract_3mf_embedded_preview
  8008  def _extract_3mf_plate_montage
  8075  def _consume_thumb_timeout
  8084  def _live_thumb_ghosts
  8091  def _render_cancelled
  8096  def _wait_for_thumb_ghosts
  8120  def _thumb_sig
  8128  def _thumb_json_load
  8137  def _thumb_json_save
  8147  def _thumb_crash_init
  8167  def _thumb_crashed_before
  8176  def _thumb_inflight_mark
  8191  def _thumb_worker_cmd
  8197  def _thumb_crash_record
  8205  def _render_thumb_isolated
  8254  def generate_thumbnail_pyrender
  8333  def _thumb_tmp_path
  8343  def _thumb_tmp_dir
  8354  def _sweep_thumb_tmp
  8377  def _thumb_tmp_space_ok
  8386  def _generate_thumbnail_pyrender_impl
  8668  def _raster_zbuffer
  8739  def _generate_thumbnail_raster
  8846  def _mesh_open_edge_count
  8873  def mesh_really_needs_repair
  8892  def _analysis_hash
  8896  def _analysis_stat
  8904  def analysis_db_get
  8925  def analysis_db_put
  8945  def analyze_3d_file_stored
  8958  def analysis_background_worker
  9021  def thumb_render_migration_worker
  9132  def _record_integrity_hint
  9148  def _take_integrity_hint
  9157  def _analyze_huge_stl
  9178  def analyze_3d_file
  9247  def _flush_analysis_pending
  9271  def _queue_analysis_for_cache
  9292  def get_cached_3d_analysis
  9340  def api_analyze_file
  9424  def _ui_file
  9432  def index
  9437  def ui_script
  9442  def ui_paged_script
  9447  def ui_v113_script
  9453  def ui_planning_script
  9460  def suite_js
  9465  def ui_assistant_script
  9470  def ui_api_tokens_script
  9475  def ui_loginlog_script
  9480  def ui_trace_script
  9484  def ui_management_script
  9488  def ui_filament_tags_script
  9493  def ui_style
  9498  def ui_service_worker
  9509  def _macos_ui_lang
  9521  def _system_ui_lang
  9558  def api_first_launch
  9569  def _check_rate_limit
  9583  def _record_failed_attempt
  9588  def _client_ip
  9591  def _check_ip_rate_limit
  9604  def _record_ip_failure
  9608  def _clear_attempts
  9614  def api_register
  9662  def api_login
  9707  def api_logout
  9714  def api_me
  9721  def api_guests_list
  9736  def api_guests_create
  9760  def api_guests_update
  9781  def api_guests_delete
  9797  def api_get_security_question
  9815  def api_regenerate_recovery_code
  9835  def api_reset_with_recovery
  9882  def api_app_config
  9892  def api_get_sources
  9908  def _network_up
  9932  def _smb_host_reachable
  9944  def _check_one_source_available
  9971  def api_sources_status
 10006  def _count_3d_files
 10025  def api_source_suggestions
 10077  def api_add_source
 10119  def api_add_sources_from_drop
 10190  def api_upload_dropped_files
 10270  def api_update_source
 10323  def api_delete_source
 10397  def api_get_accounts
 10415  def api_get_account
 10438  def api_get_account_key
 10462  def validate_thingiverse_account
 10549  def api_save_account
 10620  def _nexprint_save_token
 10635  def _nexprint_save_credentials
 10651  def _nexprint_load_credentials
 10669  def _nexprint_autofill_js
 10709  def _nexprint_cookie_from_window
 10727  def api_nexprint_browser_login
 10810  def api_nexprint_browser_login_status
 10838  def _host_matches
 10843  def _clean_cookie_header
 10850  def _bl_save_token
 10865  def _bl_save_credentials
 10880  def _bl_load_credentials
 10897  def _bl_autofill_js
 10950  def _bl_scan_jwt
 10960  def _bl_cookies_from_window
 10982  def api_platform_browser_login
 11089  def api_platform_browser_login_status
 11098  def api_save_printables_account
 11122  def api_delete_account
 11137  def _viewer_cache_file
 11150  def _viewer_cache_store
 11182  def _viewer_build_3mf
 11196  def api_file_mesh
 11335  def api_file_plate_count
 11370  def _unique_file_path
 11380  def _rewrite_3mf_model_settings
 11421  def _rewrite_3mf_build_items
 11441  def _rewrite_3mf_xml_parts
 11468  def _split_3mf_plate_to_3mf
 11509  def _split_3mf_plate_to_stl
 11521  class _JobCancelled
 11528  def _purge_split_jobs
 11536  def _run_split_plates
 11572  def api_split_plates
 11651  def api_split_plates_status
 11662  def api_split_plates_cancel
 11676  def _is_hidden_plate_path
 11680  def _thumb_base_path
 11685  def _has_thumb_on_disk
 11690  def _write_thumb_from_3mf_preview
 11710  def _hide_dir_on_windows
 11719  def _rescan_sources_in_background
 11740  def _expand_multiplate_3mf_for_project
 11799  def _expand_project_file_items
 11820  def api_ui_activity
 11829  def api_get_thumb
 11858  def update_cache_thumb_status
 11878  def _schedule_trailing_thumb_flush
 11890  def _run_trailing_thumb_flush
 11900  def flush_pending_thumb_updates
 11937  def pregenerate_thumbnails_on_startup
 12004  def api_thumb_failures
 12016  def api_check_thumb
 12059  def reconcile_thumbnails_with_disk
 12144  def _journal_entry_can_undo
 12159  def api_journal_list
 12189  def api_journal_undo
 12232  def api_thumb_cancel
 12258  def api_thumb_progress
 12297  def api_thumb_pause
 12308  def api_thumb_summary
 12318  def api_generate_thumb_now
 12357  def api_regen_thumb_batch
 12398  def api_analysis_run
 12406  def api_analyze_now
 12418  def api_get_tags
 12430  def api_create_tag
 12454  def api_update_tag
 12479  def api_delete_tag
 12497  def api_restore_tag
 12522  def api_assign_tags
 12550  def api_assign_tags_bulk_add
 12580  def extract_archive_to_disk
 12652  def scan_local_folder
 12713  def scan_smb_folder_recursive
 12801  def _get_or_create_tag
 12815  def _auto_tag_new_files
 12867  def _source_allowed_exts
 12884  def _filter_files_for_source
 12891  def _drop_disabled_type_files
 12913  def _do_background_scan
 13132  def _auto_scan_scheduler
 13166  def _md5_path
 13176  def _cache_listing_shared
 13202  def _read_cache_for_listing
 13216  def _fold
 13221  def _dir_of
 13233  def _listing_sort_spec
 13239  def _listing_sorted
 13253  def _file_print_columns
 13297  def api_file_print_columns
 13311  def _enrich_listing_page
 13359  def _listing_visible
 13364  def _is_bigprint_entry
 13371  def _listing_bp_paths
 13382  def _files_page_fast
 13418  def api_files_summary
 13447  def api_files_lookup
 13479  def api_get_files
 13682  def api_check_changes
 13722  def api_invalidate_cache_route
 13728  def api_scan_status
 13734  def scan_delta
 13755  def api_create_share_link
 13791  def slicer_fetch_file
 13823  def download_shared_file
 13840  def _get_or_create_local_peer_key
 13847  def _get_primary_user_id
 13855  def require_peer_key
 13870  def api_peer_handshake
 13880  def api_peer_receive_file
 13955  class _bulk_source_scope
 13968  def _get_all_source_paths
 13989  def _is_path_within_sources
 14039  def _get_source_root_paths
 14052  def _cleanup_empty_parent_dirs
 14074  def _show_open_with_dialog_windows
 14113  def api_open_file_with
 14152  def api_file_exists
 14210  def api_restore_trash_batch
 14218  def api_restore_trash_batch_core
 14291  def api_rename_file
 14360  def api_find_duplicates
 14407  def _analysis_db_get_many
 14432  def _similar_signature
 14436  def _group_similar
 14455  def _geometric_signatures_match
 14474  def api_find_similar_duplicates
 14571  def api_get_stats
 14713  def api_get_print_history
 14818  def api_delete_print_history
 14836  def api_clear_print_history
 14851  def _sync_print_success_links
 14876  def api_manual_print_history
 14976  def api_printed_files
 15000  def api_print_history_delete_by_file
 15042  def _multiplate_sent_from_parts
 15065  def api_print_history_mark_sent
 15094  def api_print_history_by_file
 15126  def api_rate_print_history
 15167  def api_set_print_history_cost
 15211  def api_get_print_photos
 15241  def api_add_print_photo
 15293  def api_get_print_photo_image
 15312  def api_update_print_photo
 15330  def api_delete_print_photo
 15351  def api_browse_folder
 15373  def api_move_file
 15467  def api_decompress_archive
 15532  def api_archive_extract_entry
 15571  def api_cleanup_archive
 15586  def get_slice_temp_dir
 15600  def _export_reoriented_mesh
 15632  def _slicer_reads_cad_natively
 15640  def _prepare_model_for_slicer
 15672  def _popen_kwargs_silent
 15678  def _slicer_search_roots
 15691  def _find_exe_by_glob
 15702  def _find_exe_in_registry
 15721  def _locate_slicer
 15727  def _macos_search_roots
 15732  def _macos_bundle_executable
 15761  def _find_app_bundle
 15774  def _locate_slicer_macos
 15960  def locate_slicer_by_id
 15986  def _detect_cura
 16024  def detect_installed_slicers
 16060  def get_cached_installed_slicers
 16067  def _parse_duration_to_seconds
 16082  def _seconds_to_result
 16099  def _extract_gcode_from_gcode3mf
 16129  def _filament_length_m_to_weight_g
 16134  def _extract_weight_time_from_gcode_text
 16171  def parse_bambu_orca_gcode3mf
 16178  def parse_slic3r_derived_gcode
 16194  def parse_cura_gcode
 16205  def parse_generic_output
 16215  def _json_profile_type
 16223  def run_silent_slice
 16355  def _slice_cache_set
 16361  def process_slice_estimate_queue
 16466  def detect_platform_from_path
 16478  def find_slicer_by_name
 16490  def _clean_scale_pct
 16498  def _slice_estimate_key
 16506  def _attached_gcode_estimate
 16525  def api_request_slice_estimate
 16561  def _get_cached_slice_estimate_seconds
 16570  def api_get_slice_estimate
 16608  def _resolve_slicer_family
 16626  def _profile_fits_family
 16635  def _normalize_hex_colour
 16642  def _assigned_spool_for_files
 16659  def _filament_profiles_with_colour
 16707  def _resolve_slicer_profile_paths
 16772  def _is_resin_printer_row
 16777  def _installed_resin_slicer_value
 16790  def _slicer_for_printer
 16817  def api_slicer_process_profiles
 16850  def api_send_to_slicer
 17048  def api_slicer_send_batch
 17155  def api_pick_folder
 17175  def api_pick_file
 17200  def api_test_connection
 17265  def _find_covering_source
 17296  def api_create_download_folder
 17458  def api_download_progress
 17473  def api_download_cancel
 17491  def printables_get_model_files
 17529  def printables_get_download_link
 17579  class NexprintError
 17585  def _nexprint_clean_token
 17595  def _nexprint_json
 17619  def _nexprint_auth_strategies
 17629  def nexprint_get_model_files
 17783  def makerworld_get_model_files
 17994  def _makerworld_save_token
 18013  def makerworld_login_step1
 18046  def makerworld_login_step2
 18075  def makerworld_disconnect
 18093  class ModelPageError
 18099  def _is_public_http_url
 18115  def model_page_get_files
 18178  def _cookie_header_to_dict
 18187  def crealitycloud_get_model_files
 18259  def snapmaker_get_model_files
 18330  def _download_model_page_platform
 18436  def _makerworld_token_for_user
 18448  def _makerworld_url_parts
 18463  def _dl_tag
 18471  def _dl_select
 18476  def _dl_target_dir
 18498  def _dl_existing_names
 18506  def _dl_file_name
 18510  def _dl_choices
 18534  def _thingiverse_list_files
 18554  def _dl_account_secret
 18566  def _dl_listing
 18599  def _normalize_download_url
 18609  def api_download_preview
 18654  def api_download_file
 19355  def _ensure_download_folder_registered
 19390  def save_download_history
 19406  def api_get_download_history
 19425  def api_clear_download_history
 19441  def api_get_file_data
 19474  def _follow_model_notes
 19497  def api_model_notes_get
 19512  def api_model_notes_put
 19537  def api_get_favorites
 19557  def api_toggle_favorite
 19595  def api_get_print_queue
 19613  def api_add_to_print_queue
 19648  def api_remove_from_print_queue
 19671  def api_reorder_print_queue
 19695  def api_presence_heartbeat
 19721  def api_presence_active
 19741  def _notif_kind
 19749  def api_get_notifications
 19777  def _register_toast_identity
 19795  def _send_windows_toast
 19820  def _toast_worker
 19830  def _send_native_notification
 19846  def _send_native_notification_now
 19875  def _server_t
 19890  def _webhook_emit
 19911  def _webhook_active
 19922  def _push_notify_async
 19929  def _push_wanted
 19943  def _normalize_dedup_key
 19948  def _dedupe_notifications_once
 19977  def api_create_notification
 20019  def api_mark_notification_read
 20039  def _notif_category
 20061  def _notif_source
 20085  def api_notifications_all
 20118  def api_notifications_clear_read
 20130  def api_mark_all_notifications_read
 20149  def api_delete_notification
 20166  def _project_effective_status
 20178  def api_get_projects
 20220  def api_create_project
 20253  def api_get_project
 20299  def api_update_project
 20330  def api_delete_project
 20366  def api_restore_project
 20399  def api_add_project_files
 20433  def api_update_project_file
 20506  def _acct_redact
 20515  def _acct_log
 20521  def _acct_json_shape
 20529  def _acct_probe
 20561  def _acct_extract_list
 20579  def _acct_deep_items
 20601  def _acct_ts
 20606  def _acct_first
 20614  def _acct_norm_thingiverse
 20632  def _acct_norm_makerworld
 20659  def _acct_norm_generic
 20710  def _acct_token_for
 20731  def _acct_run_candidates
 20769  def _acct_cands
 20817  def _load_mesh_for_conversion
 20915  def _feedback_repo
 20919  def _feedback_relay
 20925  def _feedback_load
 20937  def _feedback_save
 20944  def _feedback_status
 20957  def _feedback_public
 20970  def _gh_headers
 20978  def _feedback_refresh
 21012  def _feedback_find
 21018  def api_feedback_config
 21029  def api_system_modules
 21057  def _redact_secrets
 21071  def _get_ram_info
 21097  def _printers_tech_summary
 21120  def _collect_diagnostic_info
 21204  def build_diagnostic_zip_bytes
 21220  def _log_tail_counts
 21243  def _collect_health_info
 21315  def api_diagnostic_health
 21327  def api_export_logs
 21339  def api_export_logs_native
 21372  def api_logs_tail
 21412  def api_debug_session_status
 21418  def api_debug_session_enable
 21431  def api_get_settings
 21466  def api_undo_settings
 21480  def api_save_settings
 21600  def load_changelog
 21620  def api_get_suggestions
 21681  def api_onboarding_status
 21715  def api_onboarding_dismiss
 21728  def api_changelog_latest
 21754  def api_changelog_recent
 21775  def api_changelog_seen
 21789  def _fetch_expected_sha256
 21820  def _extract_release_notes_for_lang
 21840  def get_current_app_language
 21848  def get_current_version
 21854  def _release_age_minutes
 21863  def check_for_updates
 21954  def _find_real_content_dir
 21966  def install_update
 22229  def download_update
 22283  def _check_for_updates_cached
 22298  def api_check_update
 22322  def api_get_version
 22331  def api_download_update
 22356  def api_install_update
 22372  def api_get_printers
 22393  def _extract_bed_config
 22412  def api_add_printer
 22474  def api_discover_printers
 22517  def _klipper_fetch_job_thumbnail
 22537  def api_printer_job_thumb
 22565  def api_printer_status
 22620  def api_printer_upload
 22651  def api_printer_set_brand
 22675  def api_printer_set_power
 22704  def api_printer_camera_stream
 22749  def api_edit_printer
 22836  def api_delete_printer
 22859  def _bambuddy_base
 22873  def _bambuddy_get
 22880  def _bambuddy_clean_config
 22897  def _bambuddy_printer_id
 22904  def _bambuddy_status
 22958  def api_bambuddy_printers
 22991  def api_printer_camera_bambuddy
 23023  def _resolve_printer_camera
 23163  def _ensure_v086_tables
 23206  def _printer_status_cached
 23224  def _extract_jpeg
 23233  def _grab_mjpeg_frame
 23256  def _timelapse_grab_frame
 23326  def _compute_quality_drift
 23380  def api_printer_camera
 23397  def _fetch_moonraker_total_print_hours
 23411  def _serialize_maintenance_task
 23448  def api_printer_maintenance_list
 23505  def api_printer_maintenance_create
 23544  def api_printer_maintenance_reset
 23584  def api_printer_maintenance_update
 23623  def api_printer_maintenance_delete
 23641  def api_printer_add_hours
 23667  def api_printer_maintenance_due
 23716  def _ensure_workshop_tables
 23759  def _least_loaded_printer
 23773  def _num
 23798  def _cleanup_before_exit
 23827  def api_quit_app
 23846  def api_save_cache
 23892  def _visual_ollama_opts
 23897  def _visual_local_check
 23902  def _material_ref_block
 23907  def _autofill_actual_print_time
 23935  def api_ollama_sos_print_questions
 24034  def api_ollama_sos_print_next_question
 24199  def _prepare_sosprint_photo_b64
 24211  def _save_sosprint_conversation_photo
 24229  def api_ollama_sos_print
 24453  def _sosprint_serialize_conversation
 24491  def api_sos_print_conversations_list
 24514  def api_sos_print_conversation_get
 24523  def api_sos_print_conversation_delete
 24551  def api_sos_print_conversation_photo
 24573  def api_sos_print_conversation_add_photo
 24598  def api_sos_print_conversation_resolve
 24630  def api_sos_print_conversation_reopen
 24640  def api_ollama_semantic_search
 24760  def _analyze_mesh_for_recommendation
 24794  def _get_profile_success_stats
 24836  def _build_slim_profiles_with_history
 24848  def _resolve_recommended_profile_id
 24858  def _profile_matches_printer
 24864  def _filter_profiles_by_selection
 24876  def _find_selected_filament_profile
 24887  def _build_filament_context_note
 24905  def _format_duration_fr
 24911  def _estimate_print_seconds
 24949  def _build_process_filament_note
 24968  def api_ollama_recommend_profile
 25089  def _pack_footprints_shelf
 25124  def _pack_footprints
 25152  def _get_polygon_footprint
 25161  def _pack_polygons
 25219  def api_nesting_arrange
 25322  def api_ollama_recommend_profile_batch
 25412  def _get_spoolman_slots
 25417  def _slot_usable_g
 25426  def _slot_needs_spool_change
 25432  def _get_spool_remaining_g
 25456  def _check_restock_for_files
 25497  def api_ai_restock_check
 25509  def _get_required_weight_for_file
 25545  def _compute_estimated_cost
 25622  def _get_material_for_file
 25643  def _compute_eco_estimate
 25685  def api_eco_estimate
 25696  def _get_bambu_ams_slots
 25735  def _get_manual_filament_slots
 25795  def _tigertag_lookup_email
 25837  def _tigertag_login_throttled
 25851  def tigertag_password_login
 25917  def _tigertag_server_extra_roots
 25941  def _tigertag_studio_platform_bases
 25951  def _tigertag_studio_candidate_roots
 25979  def _tigertag_studio_scan_tokens
 26060  def tigertag_auto_detect_studio
 26142  def api_filament_spools
 26201  def _shop_site_key
 26213  def _load_ofd_shops
 26227  def _merge_ofd_shops
 26251  def load_useful_links
 26255  def _load_useful_links_base
 26276  def api_links
 26295  def _low_stock_thresholds
 26309  def _is_low_stock
 26318  def _spool_search_query
 26329  def _brand_key
 26334  def _shop_brand_aliases
 26351  def _shop_matches_brand
 26369  def _brand_shop_query
 26384  def _spool_buy_info
 26419  def api_filament_buy_links
 26460  def _prev_month
 26468  def _report_period_bounds
 26486  def _monthly_report_data
 26494  def _report_data_range
 26557  def api_report_monthly
 26576  def api_report_period
 26602  def build_report_pdf_bytes
 26684  def api_report_export
 26697  def api_report_export_native
 26731  def api_spool_report
 26788  def _model_ref_from_url
 26803  def _parse_remote_dt
 26820  def _fingerprint
 26825  def _printables_fetch_state
 26859  def _makerworld_fetch_state
 26884  def _thingiverse_fetch_state
 26904  def _insert_notification_once
 26920  def _model_updates_collect
 26940  def _thingiverse_token_for
 26954  def _check_one_model_update
 27020  def _model_updates_run
 27051  def api_model_updates_check
 27065  def api_model_updates_list
 27092  def api_model_updates_dismiss
 27113  def _append_stock_aware_warnings
 27194  def _filament_info_for_file
 27259  def _shop_norm
 27264  def _shop_tokens
 27268  def _hex_to_color_group
 27300  def _build_spool_spec
 27329  def _eval_product
 27350  def _shop_http_get
 27361  def _shop_platform
 27375  def _shop_origin
 27381  def _shop_base
 27391  def _price_str
 27399  def _shop_search_shopify
 27432  def _html_text
 27437  def _prestashop_parse_html
 27459  def _page_availability
 27471  def _shop_search_prestashop
 27519  def _shop_search_woocommerce
 27544  def _check_shop
 27576  def load_filament_shops
 27589  def _search_spool_in_shops
 27718  def api_filament_shop_availability
 27732  def api_filament_low_stock
 27792  def _restock_threshold_g
 27800  def _restock_key
 27804  def _restock_collect_spools
 27849  def _restock_forecast_days
 27857  def _forecast_daily_use
 27896  def api_filament_restock
 27965  def api_filament_restock_flag
 27992  def api_filament_restock_snooze
 28019  def _bed_fit
 28037  def _append_bed_fit_warnings
 28091  def api_pre_print_check
 28184  def api_filament_compatibility
 28254  def _slot_matches_material
 28266  def api_filament_printable_files
 28316  def api_filament_printable_now
 28389  def api_list_tigertag_spools
 28437  def _spool_import_norm
 28443  def _spool_import_color_hex
 28468  def _spool_import_read_table
 28506  def _spool_import_to_float
 28519  def _spool_import_cell_text
 28529  def _spool_import_parse
 28596  def api_manual_spools_import_preview
 28618  def api_manual_spools_import
 28661  def _consume_filament_slot
 28684  def get_local_ip
 28734  def api_slicers_installed
 28748  def api_slicers_discover
 28782  def api_slicers_discover_decline
 28790  def pwa_manifest
 28825  def api_network_info
 28835  def api_ping
 28863  def get_remote_state
 28868  def _set_remote_state
 28873  def _get_cloudflared_path
 28906  def start_remote_access
 29009  def restart_remote_access
 29015  def _kill_orphan_cloudflared
 29038  def stop_remote_access
 29058  def api_qrcode
 29128  def api_remote_access
 29138  def api_remote_access_toggle
 29160  def _remote_start_kwargs
 29168  def _normalize_custom_remote_url
 29196  def api_remote_access_custom
 29218  def api_remote_access_disable_custom
 29235  def api_remote_access_configure
 29263  def api_remote_access_disable_fixed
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
| `modules/backup_restore.py` | 578 | Stellio — Sauvegarde : export, import, restauration, planification automatique (helpers) | `/api/backup/export`, `/api/backup/export-native`, `/api/backup/import` |
| `modules/collections_sets.py` | 302 | Stellio — collections de modèles (v1.1.3) | `/api/collections`, `/api/collections/<int:cid>`, `/api/collections/save`, `/api/collections/delete` … (+5) |
| `modules/compat.py` | 278 | Stellio — tests de compatibilité modèle ↔ imprimante (1.1.7). | `/api/compat/model`, `/api/compat/printers`, `/api/compat/printers/<int:pid>` |
| `modules/extras131.py` | 902 | Stellio 1.3.1 — étiquettes QR (bobines, bacs de pièces), commandes en ligne (WooCommerce / Shopify → projets), slicer sans interface. | `/api/fs/browse`, `/api/labels/spools`, `/api/labels/parts`, `/api/labels/data` … (+18) |
| `modules/failure_stats.py` | 165 | Stellio — statistiques des échecs d'impression : « pourquoi mes impressions ratent » (v1.1.3) | `/api/failure-stats` |
| `modules/federation.py` | 378 | Stellio — fédération minimale entre instances publiques (v1.2.4). | `/api/federation/feed`, `/api/federation/thumb/<tid>`, `/api/federation/settings`, `/api/federation/shareable` … (+3) |
| `modules/feedback.py` | 376 | Stellio — suggestions et signalements envoyés comme issues GitHub | `/api/feedback/submit`, `/api/feedback/media`, `/api/feedback/requests`, `/api/feedback/request/<int:number>` … (+2) |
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
| `modules/slicer_profiles.py` | 413 | Stellio — profils de slicer (import, affectation, détection automatique, synchronisation) | `/api/slicer-profiles`, `/api/slicer-profiles/import`, `/api/slicer-profiles/import-json`, `/api/slicer-profiles/<profile_id>/printer` … (+4) |
| `modules/sosprint_helpers.py` | 359 | Stellio — S.O.S Print : conversations, cas de référence, réglages | — |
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
| `interface/filament_tags.js` | 197 |
| `interface/index.html` | 5974 |
| `interface/loginlog.js` | 38 |
| `interface/management.js` | 371 |
| `interface/paged.js` | 217 |
| `interface/planning.js` | 248 |
| `interface/script.js` | 29797 |
| `interface/style.css` | 11261 |
| `interface/suite.js` | 1433 |
| `interface/sw.js` | 72 |
| `interface/trace.js` | 189 |
| `interface/v113.js` | 580 |

### Pages et fenêtres de `interface/index.html`

```
   662  page-dashboard
  1036  page-library
  1046  page-stats
  1147  page-projects
  1175  page-management
  1183  page-print-queue
  1204  page-gallery
  1226  page-timelapses
  1235  page-printed
  1258  page-history
  1330  page-filters
  1356  page-filters-size-min
  1357  page-filters-size-max
  1366  page-settings
  2940  page-repair
  3006  page-trace
  3015  page-plugin-view
  3019  page-plugins
  3026  page-suite
  3033  page-planning
  3068  modal-planning-settings
  3075  page-bigprint
  3191  page-converter
  3267  page-sosprint
  3527  page-acct-likes
  3537  page-acct-creations
  3547  page-printers
  3562  page-resin
  3565  page-spoolman
  3765  modal-select-type
  3787  modal-backup-options
  3838  modal-local-manual
  3864  modal-smb
  3909  modal-nfs
  3946  modal-slicer-import-assign
  3965  modal-slicer
  4021  modal-merge3mf
  4059  modal-nesting
  4118  modal-confirm
  4136  modal-3d-viewer
  4199  modal-partners
  4211  modal-feedback-code
  4243  modal-feedback-code-view
  4260  modal-feedback
  4338  modal-about
  4406  modal-trash
  4430  modal-journal
  4455  modal-shortcuts
  4495  modal-source-types
  4524  modal-rename-source
  4548  modal-filters
  4692  modal-tag-manager
  4742  modal-bulk-tag
  4772  modal-download
  4983  modal-add-remote-instance
  5018  modal-add-printer
  5288  modal-already-printed
  5321  modal-file-actions
  5442  modal-file-metadata
  5452  modal-print-photos
  5484  modal-photo-source
  5507  modal-share-file
  5544  modal-move-file
  5573  modal-delete-file
  5591  modal-rename-file
  5613  modal-split-plates
  5651  modal-duplicates
  5686  modal-qrcode-remote
  5739  modal-qrcode-apk
  5785  modal-whats-new
  5816  modal-bulk-rename
  5887  modal-repair-diff
  5952  modal-bp-picker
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
   969  _fbValidate
   979  _fbCodeTotal
   980  _fbCodeRender
  1008  _fbCodeClear
  1009  _fbCodeError
  1010  openFeedbackCodeEditor
  1027  saveFeedbackCode
  1042  viewFeedbackCode
  1050  copyFeedbackCode
  1065  _fbMediaKind
  1072  _fbMediaSize
  1073  _fbMediaAdd
  1087  _fbMediaRender
  1117  _fbMediaClear
  1118  _fbMediaWire
  1133  _fbMediaUploadAll
  1149  submitFeedback
  1221  openPrefilledIssue
  1230  loadFeedbackList
  1267  closeFeedbackDetail
  1273  openFeedbackDetail
  1307  closeFeedbackRequest
  1323  removeFeedbackRequest
  1339  checkFeedbackUpdatesOnStartup
  1357  checkModulesOnStartup
  1382  openBackupSettings
  1394  _loadDashboardBackups
  1442  dashboardBackupNow
  1457  _loadDashboardIssues
  1495  dashboardOpenIssue
  1504  _abT
  1510  _abFmtDate
  1515  _abFmtSize
  1520  autoBackupToggleFields
  1529  _abFillWeekdays
  1538  _abRenderFolder
  1547  _abRenderStatus
  1558  loadAutoBackupSettings
  1578  _abCollectInclude
  1584  saveAutoBackupSettings
  1617  autoBackupBrowseFolder
  1633  autoBackupResetFolder
  1641  runBackupNow
  1664  checkMissedBackupOnStartup
  1701  loadBackupList
  1747  restoreBackupFromList
  1773  deleteBackupFromList
  1795  startIntegrityCheck
  1837  pollIntegrityProgress
  1858  updateIntegrityUI
  1873  renderIntegrityResults
  1898  deleteFileFromIntegrity
  1922  repairFileFromIntegrity
  1962  isTypingContext
  1969  _getGridColumnCount
  1983  _updateKeyboardFocusVisual
  1995  setupKeyboardShortcuts
  2116  setupHoverDelegation
  2168  populateLanguageSelectors
  2199  window.handleThumbnailError
  2228  generateVisibleThumbnails
  2287  _applyTextSize
  2292  _applyColorblind
  2296  window.setTextSize
  2301  window.setColorblindMode
  2307  window.toggleHighContrast
  2312  window.toggleReduceMotion
  2317  _checkSettingsUndoAvailable
  2327  window.undoLastSettingsChange
  2344  window.requestThumbGeneration
  2411  refreshFileThumbnail
  2436  window.requestMetadataAnalysis
  2478  _showStockWarningToast
  2486  checkFavoritesRestock
  2498  _refreshFavoritesRestockBadge
  2512  loadFavorites
  2525  loadSeenFiles
  2536  _setFavoriteStarDom
  2547  _removeCardFromFavoritesView
  2553  _inFavoritesView
  2554  window.toggleFavorite
  2611  window.purgeDeletedFromLibrary
  2626  loadPrintQueueSet
  2639  updatePrintQueueCount
  2649  window.togglePrintQueue
  2681  loadPrintQueue
  2690  renderPrintQueue
  2728  setupPrintQueueDragDrop
  2750  persistPrintQueueOrder
  2774  updateFavoritesCount
  2782  toggleFavoritesFilter
  2829  window.toggleFavoritesFilterFromNav
  2862  decompressFile
  2885  extractArchiveEntry
  2912  showDecompressConfirmToast
  2927  window.dismissDecompressToast
  2936  window.confirmArchiveCleanup
  2968  _b64encodeUtf8
  2971  _b64decodeUtf8
  2975  prefillRememberedLogin
  2992  _isSessionConfirmed
  2995  _markSessionConfirmed
  2998  _clearSessionConfirmed
  3002  showAutoLoginConfirm
  3024  showDemoBanner
  3037  checkAuth
  3082  showPanel
  3089  showApp
  3167  checkWhatsNew
  3184  dismissWhatsNew
  3198  _syncAppHeight
  3213  loadDashboard
  3251  _loadOnboardingChecklist
  3282  window._runOnboardingAction
  3286  window.dismissOnboardingChecklist
  3295  _getStoredDashboardConfig
  3306  _normalizeDashboardConfig
  3312  _paintDashboardConfig
  3331  applyDashboardConfig
  3369  _getCurrentDashboardOrder
  3373  _getCurrentDashboardHidden
  3379  _saveDashboardConfig
  3398  _widgetLabel
  3403  _renderHiddenWidgetsPanel
  3422  window.hideDashboardWidget
  3427  window.showDashboardWidget
  3432  window.toggleDashboardEditMode
  3454  _setupDashboardDragAndDrop
  3494  _loadDashboardSos
  3527  _loadDashboardFavorites
  3560  _loadDashboardGcodes
  3590  window.openGcodeDetails
  3650  _loadDashboardProjects
  3677  _isProjectDone
  3681  _loadDashboardDoneProjects
  3717  _dashGalleryStop
  3721  _dashGalleryStart
  3733  _dashGalleryGo
  3744  window.dashboardGalleryStep
  3750  window.dashboardGalleryOpen
  3755  _loadDashboardGallery
  3798  _quoteDateLabel
  3804  _loadDashboardQuotes
  3851  _quoteLabels
  3879  _quoteDiscountCalc
  3887  _quoteApplyTotals
  3910  _quoteParseMoney
  3915  _quoteLongDate
  3919  _quoteFormOverlay
  3941  _quoteFetchPayload
  3947  _quoteBaseValues
  3960  window.openQuoteEditModal
  4029  window.openQuoteInvoiceModal
  4107  _quoteStatusLabel
  4108  _quoteTypeLabel
  4109  _isoOffset
  4113  _isoToLong
  4114  _isoToShort
  4117  _quoteClientsLoad
  4130  _quoteClientDetails
  4137  _quoteClientInfo
  4144  _quotePost
  4150  _quoteRefreshViews
  4154  window.setQuoteStatus
  4162  window.openQuoteRowMenu
  4190  window.openQuoteDepositModal
  4261  window.openQuoteCreditModal
  4313  window.openQuoteEmailModal
  4386  window.openClientsModal
  4402  _clientsRenderList
  4425  window._clientsImport
  4431  window._clientsRenderForm
  4487  window.openAccountingExportModal
  4518  _collectSmtpSettings
  4525  loadSmtpSettings
  4538  window.saveSmtpSettings
  4542  window.testSmtp
  4551  _ordersApi
  4557  _orderStatusLabel
  4560  window.openOrdersModal
  4575  _ordersRender
  4623  _orderMarginHtml
  4635  window._orderAdd
  4646  window._orderSet
  4651  window._orderTrack
  4723  window._orderDelete
  4730  loadWorkshopSettings
  4739  window.saveWorkshopSettings
  4749  _renderQuoteHistory
  4793  window.openQuoteHistoryModal
  4818  window.openQuotePdf
  4843  window.downloadStoredQuote
  4868  window.deleteStoredQuote
  4886  _loadDashboardTimelapses
  4925  _loadDashboardMqtt
  4964  window.openMqttEntitiesModal
  5020  _loadDashboardStats
  5045  _loadDashboardMaintenance
  5081  _loadDashboardQueue
  5109  _loadDashboardDownloads
  5142  _loadDashboardInstances
  5174  _loadDashboardAccounts
  5226  _loadDashboardUpdate
  5245  _filamentSwatchStyle
  5255  _renderDashboardUpdate
  5271  _loadDashboardSuggestions
  5327  goToFileInLibrary
  5342  loadNotifications
  5361  _updateNotifBadge
  5368  _notifText
  5384  _renderNotifList
  5415  _formatRelativeTime
  5423  window.toggleNotificationPanel
  5447  window.handleNotificationClick
  5460  window.openAllNotifications
  5466  window.markAllNotificationsRead
  5476  window.deleteNotificationItem
  5486  createNotification
  5501  startNotificationPolling
  5508  _getPresenceClientId
  5521  _currentPageName
  5525  _sendPresenceHeartbeat
  5546  _renderPresenceIndicator
  5562  startPresence
  5569  isFileViewedByOther
  5576  updateBrowserNotifStatus
  5594  window.requestBrowserNotifPermission
  5602  maybeFireBrowserNotifications
  5621  getTourSteps
  5698  window.startTour
  5706  _tourDemoThumb
  5711  _tourDemoData
  5727  _tourAddDemoCard
  5746  _tourRemoveDemo
  5753  _tourOpenDemoModal
  5773  _showTourStepAt
  5806  _isTourTargetVisible
  5812  _positionTourStep
  5854  window.nextTourStep
  5858  window.prevTourStep
  5862  window.skipTour
  5866  endTour
  5877  _markWhatsNewSeen
  5886  maybePromptAddSource
  5913  window.closeAddSourcePrompt
  5914  window.confirmAddSourcePrompt
  5919  maybeAutoStartTour
  5928  _staticCommands
  5942  _navCommands
  5958  _fileCommands
  5973  _tagCommands
  5994  _filamentCommands
  6008  _slicerProfileCommands
  6022  _loadCommandPaletteCaches
  6037  _filterAndScore
  6045  _rebuildCommandResults
  6092  _highlightSelectedCommand
  6099  _executeCommand
  6106  window.openCommandPalette
  6116  window.closeCommandPalette
  6139  _loadDashboardPrinters
  6187  _stopDashboardCameras
  6196  _renderDashboardCameras
  6244  _ensureModal
  6258  _closeCameraPopup
  6264  openCameraPopup
  6299  openCameraPicker
  6335  _loadDashboardHistory
  6364  _ensureLowStockThresholds
  6381  _isLowStockUI
  6388  loadLowStockSettings
  6401  window.saveLowStockSettings
  6430  _loadDashboardStock
  6480  _restockKeyOf
  6484  window.toggleRestockFlag
  6501  _loadDashboardRestock
  6553  _restockLabel
  6558  window.restockOrder
  6565  window.restockSnooze
  6585  _recentAdded
  6586  _recentRank
  6587  _recentFilesTop
  6588  _recentSignature
  6589  _recentTrackNewFiles
  6606  _loadDashboardRecentFiles
  6638  showToast
  6656  showProgressToast
  6684  postFormWithProgress
  6706  showUndoToast
  6752  showGenericUndoToast
  6848  checkSpoolmanAutoDiscovery
  6880  checkSlicerDefaultDiscovery
  6890  showSlicerDefaultPopup
  6966  checkAccountsStatusOnStartup
  7001  startAutoFileMonitor
  7040  escapeHtml
  7046  escapeJs
  7056  formatSize
  7062  openLinksModal
  7099  openModal
  7105  loadSourceSuggestions
  7152  closeModal
  7160  pickPhoto
  7197  loadFileMetadata
  7208  addSource
  7227  loadRemoteInstances
  7244  discoverRemoteInstances
  7276  addDiscoveredRemoteInstance
  7284  _renderRemoteInstances
  7308  copyLocalPeerKey
  7317  openAddRemoteInstanceModal
  7362  pingRemoteInstance
  7379  deleteRemoteInstance
  7391  sendFileToRemoteInstance
  7409  _openSendToInstancePicker
  7441  _doSendToRemoteInstance
  7445  _sendToRemoteInstanceNow
  7461  _openRemoteFolderPicker
  7551  loadSources
  7562  renderSources
  7573  window.openSourceTypes
  7587  window.toggleAllSourceTypes
  7592  window.saveSourceTypes
  7617  window.editSourceName
  7628  showConfirmModal
  7641  deleteSource
  7672  _kickFileAnalysis
  7683  loadFiles
  7758  pollScanProgress
  7831  updateScanBadge
  7849  showScanBadge
  7869  hideScanBadge
  7881  updateFooterCounts
  7906  _detailSortFn
  7926  _folderFilesSort
  7931  _headerSortValue
  7935  refreshFilePrintColumns
  7958  _detailDate
  7963  _detailDuration
  7980  buildDetailsHeader
  8009  applySorting
  8045  _applyThumbPausedUI
  8059  toggleThumbPause
  8070  startThumbProgressMonitor
  8142  _applySourceMap
  8152  _markNetworkSourcesDown
  8158  loadSourceStatus
  8180  _sourceStateHtml
  8184  _refreshSourceBadges
  8194  _loadDashboardSources
  8202  _renderDashboardSources
  8248  _fileInfoFetchMeta
  8268  _fileInfoLoadCostSettings
  8289  window.openFileInfoModal
  8596  renderFileCard
  8689  window.toggleSelectionMode
  8704  window.toggleFileSelection
  8726  window.selectAllFiles
  8732  updateSelectionCount
  8738  _stockConfirmMessage
  8742  _batchSpoolStep
  8812  _slicerBatchPost
  8826  window.sendSelectedToSlicer
  8853  window.deleteSelectedFiles
  8896  _pollRegeneratedThumbs
  8940  window.regenSelectedThumbnails
  8973  buildLibraryEmptyStateHTML
  9003  _libFolderCollapsed
  9004  _libFolderSave
  9024  renderFiles
  9084  buildFolderBlock
  9108  armMoreSentinel
  9135  renderChunk
  9179  startPendingThumbPolling
  9225  startThumbnailGeneration
  9231  processBatch
  9272  updateFileThumbnail
  9296  startThumbAutoRefresh
  9332  startThumbFailureMonitor
  9353  showThumbSummaryModal
  9406  loadTags
  9417  renderTagFilters
  9428  updateSidebarCounts
  9442  openTagModal
  9445  openTagManagerModal
  9504  createGlobalTag
  9535  applyTagsToFile
  9564  openBulkTagModal
  9581  openBulkRenameModal
  9600  _toggleBulkRenameFields
  9606  _computeBulkRenameName
  9634  window.updateBulkRenamePreview
  9656  window.applyBulkRename
  9702  applyTagsToSelection
  9732  window.deleteTag
  9760  window.editTag
  9785  updateThingiverseFooterStatus
  9792  _fillDownloadSources
  9808  loadDownloadSources
  9831  openDownloadModal
  9844  chooseDownloadFiles
  9886  handleDownload
  9914  startDownload
  9965  createDownloadToast
  9978  updateDownloadToast
  9995  removeDownloadToast
 10005  reorganizeDownloadToasts
 10016  cancelDownload
 10029  window.openCreateFolderModal
 10170  window.browseDownloadLocation
 10184  _filterByAdvancedFilters
 10202  applyFilters
 10222  toggleAstuceSubmenu
 10235  openFiltersModal
 10255  applyFiltersFromModal
 10293  resetFilters
 10335  renderSmartCollections
 10351  window.toggleSmartCollection
 10358  _loadSavedFilters
 10366  _persistSavedFilters
 10370  renderSavedFiltersList
 10387  window.saveCurrentFilterSet
 10409  window.applySavedFilterSet
 10432  window.deleteSavedFilterSet
 10438  renderFilterTagsModal
 10459  openFileWith
 10485  _fillPrinterSlicerSelect
 10498  _slicerLabelFor
 10503  _refreshSlicerPrinterHint
 10525  sendToSlicer
 10544  _loadSlicerQuickEstimate
 10585  _runPrePrintCheck
 10609  _loadProcessProfileSelect
 10647  _spoolDotHex
 10651  _spoolDotGradient
 10658  _spoolDotStyle
 10665  _slicerSpoolRefresh
 10691  _slicerSpoolRenderOptions
 10700  window.filterSlicerSpools
 10703  _loadSlicerSpoolBox
 10736  window.onSlicerSpoolChange
 10763  recenterViewerCamera
 10772  disposeViewer3D
 10832  _sourceUnavailableReason
 10850  showSourceUnavailablePopup
 10873  open3DViewer
 10890  sendViewerFileToSlicer
 10898  updatePlateNavUI
 10915  goToPlate
 10923  close3DViewer
 10948  makeAxisLabelSprite
 10970  buildAxisGizmo
 10994  _getViewerOrientationMatrix
 11006  setViewerOrientation
 11036  computeOverhangVertexColors
 11079  _scoreMeshOrientation
 11129  computeOrientationSuggestions
 11161  suggestBestOrientation
 11198  _explainOrientationSuggestion
 11224  _applySuggestedOrientation
 11235  toggleOverhangView
 11247  _viewerLiftRGB
 11254  _viewerLiftColorArray
 11265  _syncViewerColorAttr
 11273  _createViewerRenderer
 11293  load3DModel
 11470  loadSlicerSettings
 11510  _profileTypeMeta
 11518  loadSlicerProfiles
 11533  showSlicerAutoImportPopup
 11579  filterSlicerProfiles
 11584  filterSlicerProfilesByType
 11589  _populatePrinterSelects
 11615  _populateMaterialSelects
 11650  renderSlicerProfiles
 11723  reassignSlicerProfilePrinter
 11737  confirmSlicerProfileMatch
 11741  reassignSlicerProfileType
 11756  importSlicerProfiles
 11781  _confirmSlicerImportWithoutPrinters
 11794  window.openSlicerProfileFilePicker
 11802  window.openSlicerImportAssignModal
 11826  confirmSlicerImportAssign
 11876  autoDetectSlicerProfiles
 11905  importSlicerProfileJson
 11933  saveSlicerProfilesWatchDir
 11967  refreshSlicerProfiles
 11991  deleteSlicerProfile
 12010  _t3
 12018  requestProfileRecommendation
 12056  _fmtDurationSec
 12064  renderProfileSuggestions
 12103  _useSuggestedProfile
 12122  _refineSuggestionTime
 12157  renderProfileRecommendation
 12187  openNestingModal
 12200  runNesting
 12233  renderNestingPreview
 12269  requestBatchProfileRecommendation
 12308  sendNestedPlateToSlicer
 12315  _hexToRgb
 12319  _shadeColor
 12326  applyCustomAccent
 12333  clearCustomAccent
 12339  _getPaletteId
 12344  _getCustomColors
 12352  _saveCustomColors
 12358  applyCustomColors
 12363  _syncThemeColorMeta
 12369  applyPalette
 12376  _rgb2hsl
 12387  _hsl2hex
 12393  _paletteFromPixels
 12418  _buildPalette
 12436  _getMatchedPalette
 12443  _isMatchedActive
 12448  _applyMatchedPalette
 12455  _syncMatchedCard
 12466  _matchColorsToBackground
 12489  _cssColorToHex
 12499  _currentBgUrl
 12505  _getBgOpts
 12513  _bgFocusX
 12523  applyBackgroundImage
 12546  _downscaleImageToDataUrl
 12562  setBackgroundImageFromFile
 12576  resetBackgroundImage
 12580  removeBackgroundImage
 12585  refreshBackgroundControls
 12597  _wireBackgroundControls
 12622  buildThemeEditor
 12746  refreshThemeEditor
 12764  applyTheme
 12774  applyFabricant
 12777  initSettings
 12861  _accordIsPopup
 12864  _accordPopupKey
 12865  _accordClosePopup
 12875  _accordOpenPopup
 12888  toggleAccord
 12915  normalizeSpoolmanUrl
 12930  saveSpoolmanUrl
 12956  loadSpoolmanSettings
 12980  deleteSpoolmanUrl
 13004  loadOllamaSettings
 13032  applyAiEnabledUI
 13062  applyOrientationSuggestAiState
 13071  applyProfileRecommendAiState
 13083  applySosprintAiState
 13096  toggleAiEnabled
 13115  applyAutoScanUI
 13123  toggleAutoScanEnabled
 13142  saveAutoScanInterval
 13165  loadAutoScanSettings
 13179  loadThumbColorSetting
 13190  loadThumbPerfSetting
 13200  window.applyThumbPerf
 13213  _syncSplashTheme
 13231  _thumbIsManual
 13232  _syncThumbColorControls
 13240  window.setThumbManual
 13252  _followThumbColor
 13264  resetThumbColor
 13271  applyThumbColor
 13304  loadManualInventorySettings
 13316  toggleManualInventoryEnabled
 13342  applyLaunchAtStartupUI
 13351  toggleLaunchAtStartup
 13377  toggleLaunchMinimized
 13399  loadStartupSettings
 13429  formatCost
 13435  applyCurrencySymbols
 13441  _sourceLabelFor
 13448  renderSpoolsList
 13479  loadCostSpoolsFromInventory
 13513  updateSpoolPrice
 13520  setDefaultSpool
 13527  applyCommercialFlag
 13540  window.onCommercialToggle
 13550  onSettingsPrinterPowerSelectChange
 13560  loadPrintCostSettings
 13596  savePrintCostSettings
 13662  _renderQuoteLogoPreview
 13685  _fillQuoteSettingsForm
 13701  onQuoteLogoSelected
 13730  removeQuoteLogo
 13736  window.fillQuoteTermsDefault
 13738  saveQuoteSettings
 13779  toggleOllamaGuide
 13786  copyOllamaCmd
 13797  copyOllamaGuideCmd
 13803  ollamaErrorMessage
 13817  _aiProviderInfo
 13821  loadAiProviderSettings
 13832  refreshAiProviderUI
 13864  onAiProviderChange
 13894  saveAiProviderKey
 13915  deleteAiProviderKey
 13929  saveAiProviderModel
 13942  _aiCloudStatus
 13952  listAiProviderModels
 13972  testAiProvider
 13996  testOllamaConnection
 14046  recommendOllamaModel
 14112  saveOllamaSettings
 14128  ollamaAutoTag
 14189  ollamaAddSuggestedTag
 14234  mergeSosprintHypotheses
 14244  getSosprintFormValues
 14255  _sosprintSettingsMode
 14260  _sosprintProfileState
 14264  updateSosprintSettingsVisibility
 14278  getSosprintPrintSettings
 14303  loadSosprintProfiles
 14327  onSosprintProfileChange
 14343  onSosprintProfileStateChange
 14347  setSosprintPrintSettings
 14379  setSosprintPhoto
 14405  clearSosprintPhoto
 14477  runSosprintDiagnosis
 14622  renderSosprintSuspects
 14651  renderSosprintQuestionStep
 14679  resetSosprintInvestigation
 14689  resetSosprintResolveBox
 14815  loadSosprintHistory
 14864  resumeSosprintConversation
 14928  deleteSosprintConversation
 15132  getSpoolmanUrl
 15143  loadSpoolmanPage
 15211  loadSpoolmanServer
 15247  loadManualSpoolInventory
 15281  _manualSpoolFilterValue
 15289  _manualSpoolFilterState
 15298  _populateManualSpoolFilterOptions
 15318  _applyManualSpoolFiltersAndSort
 15342  _bindManualSpoolFilterListeners
 15368  renderManualSpoolGrid
 15376  _renderManualSpoolCards
 15470  openSpoolInventoryModal
 15553  saveSpoolInventoryEntry
 15588  openSpoolImportModal
 15621  previewSpoolImport
 15657  confirmSpoolImport
 15679  toggleArchiveManualSpool
 15692  deleteManualSpoolFromInventory
 15709  _tf
 15715  applyRoleUI
 15735  _extrasGetPrinters
 15744  _extrasPrinterOptions
 15749  _extrasNumInput
 15753  _initSpoolDetailExtras
 15769  _extrasFmtDate
 15773  _loadSpoolDrying
 15784  _dryPost
 15798  _renderSpoolDrying
 15871  _calibSummary
 15883  _loadSpoolCalib
 15896  _renderSpoolCalib
 15956  _loadSlicerCalibBox
 15985  _partCatLabel
 15990  openPartsModal
 16020  loadParts
 16068  _partsShowForm
 16103  _maintenancePartOptions
 16112  _maintenancePartOptionsHtml
 16118  _refreshMaintenancePartSelect
 16124  _handleMaintenanceResetPart
 16134  checkPartsLowAlerts
 16148  checkDryingDueAlerts
 16163  checkStellioExtrasAlerts
 16170  loadGuests
 16208  createGuest
 16226  _prePrintWarningHtml
 16251  _pushShowProviderFields
 16256  loadPushSettings
 16271  _collectPushSettings
 16281  savePushSettings
 16289  testPush
 16299  _collectMqttSettings
 16315  loadMqttSettings
 16335  refreshMqttStatus
 16347  saveMqttSettings
 16355  testMqtt
 16373  _reportFmtGrams
 16374  _reportFmtHours
 16375  _reportDelta
 16387  _reportTitle
 16391  _reportLoadFreq
 16394  _reportSaveFreq
 16396  _reportIso
 16397  _reportParseIso
 16399  _reportModel
 16425  _reportPeriodLabel
 16441  openMonthlyReport
 16491  _reportShift
 16503  loadReport
 16540  exportReportCsv
 16553  exportReport
 16591  _loadSpoolReport
 16627  loadModelUpdates
 16647  _renderModelUpdates
 16699  autoCheckModelUpdates
 16715  _detailFromSpoolman
 16740  _detailFromManual
 16759  _detailFromTigerTag
 16781  _typicalTempsFor
 16786  showSpoolDetailPopup
 16896  renderSpoolmanGrid
 16949  updateAccountBadge
 16965  showAccountKeyConfigured
 16971  showAccountKeyInput
 16992  saveAccountKey
 17017  nexprintBrowserLogin
 17063  platformBrowserLogin
 17113  makerWorldStep1
 17143  makerWorldStep2
 17165  makerWorldReset
 17175  makerWorldShowLogin
 17183  makerWorldOnConnected
 17200  makerWorldDisconnect
 17216  tigerTagAutoDetectStudio
 17242  tigerTagPasswordLogin
 17271  loadTigerTagStudioDir
 17280  saveTigerTagStudioDir
 17311  tigerTagOnConnected
 17323  tigerTagShowLogin
 17331  tigerTagDisconnect
 17348  loadTigerTagSpools
 17367  startTigerTagAutoRefresh
 17382  _materialRank
 17397  _materialSections
 17419  _observeMaterialGrid
 17430  _fitMaterialBodies
 17464  _spoolGroupKey
 17468  _spoolGroupBadge
 17476  _openSpoolGroupPopup
 17502  _deleteSpoolFromGroup
 17518  renderTigerTagGrid
 17569  loadAccountBadges
 17616  setupNavDragAndDrop
 17653  getNavOrderFromList
 17656  applyNavOrderToSidebar
 17664  applyNavOrderToList
 17672  onNavOrderChanged
 17686  loadNavOrder
 17709  setupEventListeners
 17769  loadSecurityQuestionFor
 17850  showRecoveryCodeModal
 17910  updateHeaderVisibilityForPage
 17947  resetGlobalSearch
 18012  openMobileSidebar
 18017  closeMobileSidebar
 18022  toggleMobileSidebar
 18052  setPluginUpdatesBadge
 18064  refreshPluginUpdatesBadge
 18081  applyLibraryView
 18141  _uploadDroppedFiles
 18178  window.__stellioHandleDroppedPaths
 18332  handleFilePicker
 18367  rebuildFilteredFiles
 18398  _photoErr
 18409  _photoResize
 18417  _photoRefreshIndex
 18439  window._photoIndexCtl
 18444  window.openPhotoSearch
 18505  cancelSemanticSearch
 18527  isSemanticQuery
 18535  setSearchMode
 18560  runSemanticSearch
 18637  handleSearchInput
 18686  clearSearchInput
 18698  getRecentSearches
 18706  saveRecentSearch
 18715  removeRecentSearch
 18720  clearRecentSearches
 18724  renderRecentSearchesDropdown
 18762  setupRecentSearches
 18791  openMobileSearch
 18796  closeMobileSearch
 18804  toggleNavItem
 18895  _openInPcSlicer
 18917  _confirmSendToSlicer
 19078  window.selectFolderFiles
 19095  updateFolderSelectionBar
 19116  window.sendFolderSelectionToSlicer
 19126  window.clearFolderSelection
 19137  window.testFolderFiles
 19138  window.testBatchSend
 19139  window.testBatchPreview
 19157  loadRepairFiles
 19178  _repairCountLabel
 19182  updateRepairHero
 19199  renderRepairFiles
 19217  scanUnanalyzedFiles
 19267  updateRepairBadge
 19275  showRepairDiff
 19320  window.repairFile
 19365  window.repairAndRegenThumb
 19414  loadConverterFiles
 19429  getConverterFilteredList
 19444  renderConverterFiles
 19476  window.toggleConverterFileSelection
 19484  updateConverterActionState
 19506  window.convertSingleFile
 19889  checkPrinterCompatibility
 19925  displayCompatibilityIndicator
 19975  window.addPrinter
 20069  window.loadBambuddyPrinters
 20090  window.editPrinter
 20157  window.loadStats
 20276  _getRatingReasonLabels
 20288  _renderHistoryCostBadge
 20302  toggleCostEditor
 20325  saveHistoryCost
 20361  _renderHistoryRatingBlock
 20384  _resetHistoryRating
 20399  toggleFailureReasonPicker
 20413  _onFailureReasonChange
 20426  confirmFailureRating
 20436  rateHistoryEntry
 20458  _populateHistoryPlatformFilter
 20471  window.applyHistoryFilters
 20475  window.resetHistoryFilters
 20487  _historyFilterParams
 20500  _historyWeekLabel
 20511  _renderHistoryPager
 20524  window.historyGoToWeek
 20530  window.loadHistory
 20645  _refreshHistoryDay
 20654  _historyTraceChip
 20662  _historyTraceButton
 20670  window.toggleHistoryDay
 20678  _checkHistoryFileExists
 20688  window.viewHistoryFile
 20696  window.reprintHistoryFile
 20705  loadDownloadHistory
 20751  _blinkFileCard
 20771  _resolveLibraryPath
 20781  window.goToFileInLibrary
 20848  window.clearDownloadHistory
 20860  window.deleteHistoryEntry
 20874  window.clearAllHistory
 20891  loadPrinters
 20902  formatDuration
 20912  renderPrinters
 20966  _setupPrinterCardCameras
 20984  _startPrinterCardCamera
 21001  _stopPrinterCardCamera
 21014  _isResin
 21015  _printerOfflineLogoHtml
 21021  _setPrinterCardOffline
 21042  stopAllPrinterCardCameras
 21048  _costElecLabel
 21050  getPrinterIcon
 21058  _renderSpoolChips
 21085  _miniWidgetSuppressed
 21089  _applyMiniWidgetVisibility
 21101  _updateMiniPrinterWidget
 21128  window.dismissMiniPrinterWidget
 21134  window._openMiniWidgetTarget
 21144  _normalizePrintJobName
 21154  _findLibraryFileForPrintJob
 21169  _printJobThumbError
 21175  _updatePrinterCardJob
 21206  initAccountCardsCollapsible
 21235  refreshAllPrinters
 21322  _checkMaintenanceBadge
 21345  openMaintenanceModal
 21494  renderMaintenanceBrandRecommendations
 21517  onMaintenanceBrandChange
 21533  quickAddRecommendedTask
 21550  loadMaintenanceTasks
 21578  renderMaintenanceTasks
 21621  toggleEditMaintenanceTask
 21645  saveMaintenanceTaskEdit
 21669  addMaintenanceTask
 21693  resetMaintenanceTask
 21707  deleteMaintenanceTask
 21721  addManualHours
 21743  startMaintenanceDueChecker
 21749  checkMaintenanceDueGlobal
 21766  showMaintenanceAlertPopup
 21790  checkLowStockOnStartup
 21802  showLowStockToast
 21838  showLowStockListPopup
 21872  _openShopUrl
 21876  showLowStockShopPopup
 22014  openPrinterMonitor
 22038  initMonitorUI
 22100  fetchAndUpdateMonitor
 22107  updateMonitorUI
 22182  _formatPrinterFinishedAt
 22195  loadPrinterCamera
 22229  closePrinterMonitor
 22243  renderTempRow
 22252  refreshPrinterStatus
 22257  deletePrinter
 22275  window.openAddPrinterModal
 22292  _printerTypeLabel
 22297  window.discoverPrinters
 22337  window.applyDiscoveredPrinter
 22363  window.togglePrinterFields
 22412  window.manualCheckUpdate
 22738  window.showQuitConfirmation
 22785  loadAppVersion
 22811  onDiagnosticAccordToggle
 22826  refreshDebugSessionStatus
 22840  enableDebugSessionAndRestart
 22868  startDiagnosticConsolePoll
 22878  stopDiagnosticConsolePoll
 22884  pollDiagnosticConsole
 22919  _journalFolder
 22925  openJournalModal
 22931  loadJournal
 22962  undoJournalEntry
 22974  _loadDashboardHealth
 22995  openHealthAlertsPopup
 23029  _trashKindLabel
 23033  _trashLeft
 23039  _trashSub
 23048  _fetchTrashItems
 23057  _updateTrashBadge
 23063  refreshTrashBadge
 23069  showTrashedToast
 23084  _loadDashboardTrash
 23104  _trashRefreshViews
 23113  restoreTrashItem
 23129  window.restoreTrashBatch
 23131  purgeTrashItem
 23144  emptyTrash
 23157  saveTrashRetention
 23165  openTrashModal
 23171  loadTrashModal
 23200  _loadDashboardChangelog
 23221  _healthDuration
 23226  _healthRows
 23248  refreshDiagnosticHealth
 23269  copyDiagnosticHealth
 23287  cancelIntegrityCheck
 23293  cancelThumbQueue
 23305  clearDiagnosticConsole
 23311  exportDiagnosticLogs
 25227  _applyCostSpoolSelection
 25239  _applyCostPrinterSelection
 26132  _isHiddenPlatePath
 26136  projectFileThumb
 26147  window.openProjectFile3D
 26162  window.openProjectFileInSlicer
 26168  refreshProjectsViews
 26177  _pickerShowError
 26183  _pickerClearError
 26195  renderProjectsGrid
 26231  window.setProjectsFilter
 26238  loadProjects
 26258  renderProjectCard
 26292  window.openProjectFormModal
 26336  window.saveProjectForm
 26374  window.deleteProjectConfirm
 26388  window.openProjectDetailModal
 26412  _gcodeItemHtml
 26442  window.openProjectGcodeInSlicer
 26455  window.downloadProjectGcode
 26481  _projectGcodeSectionHtml
 26494  window.uploadProjectGcodes
 26515  window.openFileGcodesModal
 26537  _renderFileGcodes
 26555  window.uploadFileGcodes
 26576  window.deleteFileGcode
 26586  window.saveProjectGcodeNotes
 26594  window.deleteProjectGcode
 26603  refreshProjectDetail
 26657  _scheduleProjectDetailRefresh
 26686  window.updateProjectFileQty
 26706  window.setProjectFileNeeded
 26721  window.removeProjectFile
 26735  window.openProjectFilePicker
 26742  window.openAddToProjectModal
 26821  window.openProjectFormForFile
 26828  window.confirmAddFileToProjects
 26848  window.confirmAddFilesToProject
 26869  window.openSelectionProjectModal
 26902  window.selectionOpenNewProject
 26909  window.selectionOpenExistingProjectList
 26938  window.confirmSendSelectionToProjects
 26960  _detectMobileBrowserContext
 26975  _renderPwaBrowserHint
 27007  window.openRemoteQRModal
 27013  window.openApkQRModal
 27035  window.copyApkDownloadUrl
 27046  window.setQrFormat
 27058  _loadQrCode
 27091  window.toggleRemoteAccessEnabled
 27118  window.loadRemoteAccess
 27197  window.saveFixedRemoteAccess
 27229  window.disableFixedRemoteAccess
 27250  window.saveCustomRemoteAccess
 27283  window.disableCustomRemoteAccess
 27304  window.copyRemoteUrl
 27447  suggestBedSize
 27457  applyBedSizeSuggestion
 27484  _reportRoundRect
 27488  _reportFit
 27494  _reportLoadImage
 27502  _renderPrintReportCanvas
 27594  window.openPrintReport
 27654  _workshopStatusInfo
 27661  _workshopTileHtml
 27688  _workshopRefresh
 27710  _workshopTick
 27714  _workshopKeepAwake
 27717  window.openWorkshopMode
 27774  window.onPrinterMeterKindChange
 27787  _collectMeterConfig
 27800  _fillMeterFields
 27813  window.testPrinterMeter
 27844  _refreshMeters
 27861  _startMeterPolling
 27866  window.openEnergyModal
 27886  _renderEnergy
 27919  window.deleteEnergySession
 27928  _fmtBytes
 27929  window.openTimelapseModal
 27949  _renderTimelapseList
 27984  window.saveTimelapseInterval
 27992  window.deleteTimelapse
 28000  loadTimelapsesPage
 28029  window.openStatusLinksModal
 28098  _acctCollapsedState
 28099  _acctSaveCollapsed
 28100  _acctResetOpen
 28102  refreshAcctModelsNav
 28129  _acctDate
 28135  _acctCard
 28163  loadAcctModels
 28209  _acctDestPopup
 28286  _acctDownloadUrls
 28348  runAcctDiagnostic
 28372  loadPrintablesAccount
 28384  savePrintablesAccount
 28397  disconnectPrintables
 28407  exportSpoolTag
 28420  _ofdLoadStatus
 28444  _ofdSearch
 28470  _ofdAdd
 28485  _ofdRefresh
 28497  _ofdImportFile
 28512  _optPick
 28531  _optImport
 28546  _ofdTab
 28557  openFilamentCatalogModal
 28733  _fetchPrintedFiles
 28739  _printedBaseName
 28740  _printedBadges
 28747  _printedWhen
 28752  removePrintedFile
 28768  loadPrintedPage
 28775  renderPrintedPage
 28819  _loadDashboardPrinted
 28910  runMerge3mf
 28986  _refreshLicenseBadge
 29000  _initLicenseBadge
 29076  _getUsageProfile
 29077  applyUsageProfile
 29261  window.StellioServerSlice
 29407  window.StellioExt
 29759  _collapseAllSections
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
   882  plateEditor
  1210  serverEdition
  1212  build
  1215  addReset
  1230  show
  1245  onShow
  1254  onShowPlugins
  1263  open
  1279  pvTheme
  1284  pvPost
  1285  pvApi
  1333  busyRunning
  1363  openPluginView
  1378  paintPluginNav
  1384  refreshPluginNav
  1393  wirePluginNav
  1405  applyHostFeatures
  1430  registerTab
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
   188  start
```

## 7. Langues

| Langue | Clés |
|---|---|
| `de.json` | 4242 |
| `en.json` | 4242 |
| `es.json` | 4242 |
| `fr.json` | 4242 |
| `it.json` | 4242 |
| `ja.json` | 4242 |
| `pt.json` | 4242 |
| `zh.json` | 4242 |

## 8. Autres dossiers

| Dossier | Contenu | Fichiers |
|---|---|---|
| `tests/` | tests Pytest (API, navigateur avec Playwright) et vérifications du relais en Node (`*.mjs`) | 121 |
| `tools/` | outils de maintenance (génération de cartes, signature de plugins, notes de version, démarrage à blanc) | 446 |
| `sdk/` | SDK Python et JavaScript de l'API publique | 15 |
| `browser-extension/` | extension « Envoyer vers Stellio » (Chrome, Edge, Firefox) | 9 |
| `relay/` | relais Cloudflare Worker des signalements (issues GitHub) et nettoyage des pièces jointes | 5 |
| `apk-src/` | application Android compagnon (Java) | 22 |
| `packaging/` | lanceur et fichiers de construction des installateurs | 3 |
| `docs/` | documentation (architecture, sécurité, API, plugins, confidentialité, traductions du README) | 266 |
| `.github/` | workflows de construction, de signature et de publication | 11 |

Tests : 111 fichiers `tests/test_*.py`. Instantané des routes : `docs/routes.json` (`python tests/route_contract.py --update` après un ajout de route).
