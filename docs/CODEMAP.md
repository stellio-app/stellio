# CODEMAP — Stellio v1.3.4

Carte de navigation du code, **générée** par `tools/gen_codemap.py` (numéros de ligne exacts pour cette version). Ne pas la modifier à la main : relancer le script. L'ancienne carte rédigée à la main (jusqu'à la 1.0.7, numéros de ligne périmés) est conservée dans `docs/CODEMAP-historique.md`.

## 1. Vue d'ensemble

| Élément | Fichier | Lignes |
|---|---|---|
| Serveur Flask (routes, base SQLite, services) | `main.py` | 29934 |
| Interface (une seule page) | `interface/index.html` | 5919 |
| Logique de l'interface | `interface/script.js` | 29461 |
| Styles | `interface/style.css` | 11170 |

- Version : `CURRENT_VERSION = "1.3.4"` (`main.py` l.21548).
- Pas de framework front : les pages sont des `<div class="page" id="page-*">` affichées/masquées, les fenêtres ont l'id `modal-*`.
- Toutes les chaînes de l'interface passent par l'i18n (`languages/*.json`, `data-i18n` / `I18N.t`).

## 2. `main.py` — routes

| Ligne | Méthodes | Chemin | Fonction |
|---|---|---|---|
| 9296 | POST | `/api/files/analyze` | `api_analyze_file` |
| 9388 | GET | `/` | `index` |
| 9388 | GET | `/index.html` | `index` |
| 9393 | GET | `/script.js` | `ui_script` |
| 9398 | GET | `/paged.js` | `ui_paged_script` |
| 9403 | GET | `/v113.js` | `ui_v113_script` |
| 9409 | GET | `/planning.js` | `ui_planning_script` |
| 9416 | GET | `/suite.js` | `suite_js` |
| 9421 | GET | `/assistant.js` | `ui_assistant_script` |
| 9426 | GET | `/api_tokens.js` | `ui_api_tokens_script` |
| 9431 | GET | `/loginlog.js` | `ui_loginlog_script` |
| 9436 | GET | `/trace.js` | `ui_trace_script` |
| 9440 | GET | `/management.js` | `ui_management_script` |
| 9444 | GET | `/filament_tags.js` | `ui_filament_tags_script` |
| 9449 | GET | `/style.css` | `ui_style` |
| 9454 | GET | `/sw.js` | `ui_service_worker` |
| 9514 | GET | `/api/auth/first-launch` | `api_first_launch` |
| 9570 | POST | `/api/auth/register` | `api_register` |
| 9618 | POST | `/api/auth/login` | `api_login` |
| 9663 | POST | `/api/auth/logout` | `api_logout` |
| 9670 | GET | `/api/auth/me` | `api_me` |
| 9677 | GET | `/api/auth/guests` | `api_guests_list` |
| 9692 | POST | `/api/auth/guests` | `api_guests_create` |
| 9716 | PUT | `/api/auth/guests/<int:guest_id>` | `api_guests_update` |
| 9737 | DELETE | `/api/auth/guests/<int:guest_id>` | `api_guests_delete` |
| 9753 | GET | `/api/auth/security-question` | `api_get_security_question` |
| 9771 | POST | `/api/auth/recovery-code/regenerate` | `api_regenerate_recovery_code` |
| 9791 | POST | `/api/auth/reset-with-recovery` | `api_reset_with_recovery` |
| 9838 | GET | `/api/app-config` | `api_app_config` |
| 9848 | GET | `/api/sources` | `api_get_sources` |
| 9927 | GET | `/api/sources/status` | `api_sources_status` |
| 9981 | GET | `/api/sources/suggestions` | `api_source_suggestions` |
| 10033 | POST | `/api/sources` | `api_add_source` |
| 10075 | POST | `/api/sources/drop` | `api_add_sources_from_drop` |
| 10146 | POST | `/api/files/upload-drop` | `api_upload_dropped_files` |
| 10226 | PUT | `/api/sources/<int:source_id>` | `api_update_source` |
| 10279 | DELETE | `/api/sources/<int:source_id>` | `api_delete_source` |
| 10353 | GET | `/api/accounts` | `api_get_accounts` |
| 10371 | GET | `/api/accounts/<platform>` | `api_get_account` |
| 10394 | GET | `/api/accounts/<platform>/key` | `api_get_account_key` |
| 10418 | POST | `/api/accounts/thingiverse/validate` | `validate_thingiverse_account` |
| 10505 | POST | `/api/accounts` | `api_save_account` |
| 10683 | POST | `/api/accounts/nexprint/browser-login` | `api_nexprint_browser_login` |
| 10766 | GET | `/api/accounts/nexprint/browser-login/status` | `api_nexprint_browser_login_status` |
| 10938 | POST | `/api/accounts/<platform>/browser-login` | `api_platform_browser_login` |
| 11045 | GET | `/api/accounts/<platform>/browser-login/status` | `api_platform_browser_login_status` |
| 11054 | POST | `/api/accounts/printables` | `api_save_printables_account` |
| 11078 | DELETE | `/api/accounts/<platform>` | `api_delete_account` |
| 11152 | GET | `/api/file/mesh` | `api_file_mesh` |
| 11291 | GET | `/api/file/plate-count` | `api_file_plate_count` |
| 11528 | POST | `/api/files/split-plates` | `api_split_plates` |
| 11607 | GET | `/api/files/split-plates/<job_id>` | `api_split_plates_status` |
| 11618 | POST | `/api/files/split-plates/<job_id>/cancel` | `api_split_plates_cancel` |
| 11776 | POST | `/api/ui/activity` | `api_ui_activity` |
| 11785 | GET | `/api/thumb` | `api_get_thumb` |
| 11960 | GET | `/api/thumb/failures` | `api_thumb_failures` |
| 11972 | POST | `/api/thumb/check` | `api_check_thumb` |
| 12115 | GET | `/api/journal` | `api_journal_list` |
| 12145 | POST | `/api/journal/undo` | `api_journal_undo` |
| 12188 | POST | `/api/thumb/cancel` | `api_thumb_cancel` |
| 12214 | GET | `/api/thumb/progress` | `api_thumb_progress` |
| 12253 | POST | `/api/thumb/pause` | `api_thumb_pause` |
| 12264 | GET | `/api/thumb/summary` | `api_thumb_summary` |
| 12274 | POST | `/api/thumb/generate-now` | `api_generate_thumb_now` |
| 12313 | POST | `/api/thumb/regen-batch` | `api_regen_thumb_batch` |
| 12354 | POST | `/api/analysis/run` | `api_analysis_run` |
| 12362 | POST | `/api/files/analyze-now` | `api_analyze_now` |
| 12374 | GET | `/api/tags` | `api_get_tags` |
| 12386 | POST | `/api/tags` | `api_create_tag` |
| 12410 | PUT | `/api/tags/<int:tag_id>` | `api_update_tag` |
| 12435 | DELETE | `/api/tags/<int:tag_id>` | `api_delete_tag` |
| 12453 | POST | `/api/tags/restore` | `api_restore_tag` |
| 12478 | POST | `/api/files/tags` | `api_assign_tags` |
| 12506 | POST | `/api/files/tags/bulk-add` | `api_assign_tags_bulk_add` |
| 13253 | GET | `/api/files/print-columns` | `api_file_print_columns` |
| 13374 | GET | `/api/files/summary` | `api_files_summary` |
| 13403 | POST | `/api/files/lookup` | `api_files_lookup` |
| 13435 | GET | `/api/files` | `api_get_files` |
| 13638 | GET | `/api/files/changes` | `api_check_changes` |
| 13678 | POST | `/api/files/invalidate-cache` | `api_invalidate_cache_route` |
| 13684 | GET | `/api/scan/status` | `api_scan_status` |
| 13690 | GET | `/api/scan/delta` | `scan_delta` |
| 13711 | POST | `/api/files/share` | `api_create_share_link` |
| 13747 | GET | `/api/slicer-fetch/<token>/<path:fname>` | `slicer_fetch_file` |
| 13779 | GET | `/share/<token>` | `download_shared_file` |
| 13826 | GET | `/api/peer/handshake` | `api_peer_handshake` |
| 13836 | POST | `/api/peer/receive-file` | `api_peer_receive_file` |
| 14069 | POST | `/api/files/open-with` | `api_open_file_with` |
| 14108 | GET | `/api/files/exists` | `api_file_exists` |
| 14166 | POST | `/api/files/restore-batch` | `api_restore_trash_batch` |
| 14247 | POST | `/api/files/rename` | `api_rename_file` |
| 14316 | GET | `/api/files/duplicates` | `api_find_duplicates` |
| 14430 | GET | `/api/files/duplicates/similar` | `api_find_similar_duplicates` |
| 14527 | GET | `/api/stats` | `api_get_stats` |
| 14669 | GET | `/api/print-history` | `api_get_print_history` |
| 14774 | DELETE | `/api/print-history/<int:entry_id>` | `api_delete_print_history` |
| 14792 | DELETE | `/api/print-history/clear` | `api_clear_print_history` |
| 14832 | POST | `/api/print-history/manual` | `api_manual_print_history` |
| 14932 | GET | `/api/printed-files` | `api_printed_files` |
| 14956 | DELETE | `/api/print-history/by-file` | `api_print_history_delete_by_file` |
| 15021 | POST | `/api/print-history/sent` | `api_print_history_mark_sent` |
| 15050 | GET | `/api/print-history/by-file` | `api_print_history_by_file` |
| 15082 | POST | `/api/print-history/<int:entry_id>/rate` | `api_rate_print_history` |
| 15123 | POST | `/api/print-history/<int:entry_id>/cost` | `api_set_print_history_cost` |
| 15167 | GET | `/api/print-photos` | `api_get_print_photos` |
| 15197 | POST | `/api/print-photos` | `api_add_print_photo` |
| 15249 | GET | `/api/print-photos/<int:photo_id>/image` | `api_get_print_photo_image` |
| 15268 | PATCH | `/api/print-photos/<int:photo_id>` | `api_update_print_photo` |
| 15286 | DELETE | `/api/print-photos/<int:photo_id>` | `api_delete_print_photo` |
| 15307 | POST | `/api/browse-folder` | `api_browse_folder` |
| 15329 | POST | `/api/files/move` | `api_move_file` |
| 15423 | POST | `/api/files/decompress` | `api_decompress_archive` |
| 15488 | POST | `/api/archive/extract-entry` | `api_archive_extract_entry` |
| 15527 | POST | `/api/files/cleanup-archive` | `api_cleanup_archive` |
| 16481 | POST | `/api/slicer/pre-slice-estimate` | `api_request_slice_estimate` |
| 16526 | GET | `/api/slicer/pre-slice-estimate` | `api_get_slice_estimate` |
| 16773 | GET | `/api/slicer/process-profiles` | `api_slicer_process_profiles` |
| 16806 | POST | `/api/slicer/send` | `api_send_to_slicer` |
| 17004 | POST | `/api/slicer/send-batch` | `api_slicer_send_batch` |
| 17111 | POST | `/api/picker/folder` | `api_pick_folder` |
| 17131 | POST | `/api/picker/file` | `api_pick_file` |
| 17156 | POST | `/api/test-connection` | `api_test_connection` |
| 17252 | POST | `/api/download/create-folder` | `api_create_download_folder` |
| 17414 | GET | `/api/download/progress/<int:download_id>` | `api_download_progress` |
| 17429 | POST | `/api/download/cancel/<int:download_id>` | `api_download_cancel` |
| 17969 | POST | `/api/accounts/makerworld/login` | `makerworld_login_step1` |
| 18002 | POST | `/api/accounts/makerworld/verify` | `makerworld_login_step2` |
| 18031 | DELETE | `/api/accounts/makerworld/disconnect` | `makerworld_disconnect` |
| 18565 | POST | `/api/download/preview` | `api_download_preview` |
| 18610 | POST | `/api/download` | `api_download_file` |
| 19362 | GET | `/api/download-history` | `api_get_download_history` |
| 19379 | DELETE | `/api/download-history/clear` | `api_clear_download_history` |
| 19395 | GET | `/api/file/data` | `api_get_file_data` |
| 19451 | GET | `/api/model-notes` | `api_model_notes_get` |
| 19466 | PUT | `/api/model-notes` | `api_model_notes_put` |
| 19491 | GET | `/api/favorites` | `api_get_favorites` |
| 19511 | POST | `/api/favorites` | `api_toggle_favorite` |
| 19549 | GET | `/api/print-queue` | `api_get_print_queue` |
| 19567 | POST | `/api/print-queue` | `api_add_to_print_queue` |
| 19602 | DELETE | `/api/print-queue` | `api_remove_from_print_queue` |
| 19625 | POST | `/api/print-queue/reorder` | `api_reorder_print_queue` |
| 19649 | POST | `/api/presence/heartbeat` | `api_presence_heartbeat` |
| 19675 | GET | `/api/presence/active` | `api_presence_active` |
| 19703 | GET | `/api/notifications` | `api_get_notifications` |
| 19931 | POST | `/api/notifications` | `api_create_notification` |
| 19973 | POST | `/api/notifications/<int:notif_id>/read` | `api_mark_notification_read` |
| 20039 | GET | `/api/notifications/all` | `api_notifications_all` |
| 20072 | POST | `/api/notifications/clear-read` | `api_notifications_clear_read` |
| 20084 | POST | `/api/notifications/read-all` | `api_mark_all_notifications_read` |
| 20103 | DELETE | `/api/notifications/<int:notif_id>` | `api_delete_notification` |
| 20132 | GET | `/api/projects` | `api_get_projects` |
| 20174 | POST | `/api/projects` | `api_create_project` |
| 20207 | GET | `/api/projects/<int:project_id>` | `api_get_project` |
| 20253 | PUT | `/api/projects/<int:project_id>` | `api_update_project` |
| 20284 | DELETE | `/api/projects/<int:project_id>` | `api_delete_project` |
| 20320 | POST | `/api/projects/restore` | `api_restore_project` |
| 20353 | POST | `/api/projects/<int:project_id>/files` | `api_add_project_files` |
| 20387 | PUT | `/api/projects/<int:project_id>/files` | `api_update_project_file` |
| 20972 | GET | `/api/feedback/config` | `api_feedback_config` |
| 20981 | GET | `/api/system/modules` | `api_system_modules` |
| 21267 | GET | `/api/diagnostic/health` | `api_diagnostic_health` |
| 21279 | GET | `/api/logs/export` | `api_export_logs` |
| 21291 | POST | `/api/logs/export-native` | `api_export_logs_native` |
| 21324 | GET | `/api/logs/tail` | `api_logs_tail` |
| 21364 | GET | `/api/debug/session` | `api_debug_session_status` |
| 21370 | POST | `/api/debug/enable` | `api_debug_session_enable` |
| 21383 | GET | `/api/settings` | `api_get_settings` |
| 21418 | POST | `/api/settings/undo` | `api_undo_settings` |
| 21432 | POST | `/api/settings` | `api_save_settings` |
| 21572 | GET | `/api/suggestions` | `api_get_suggestions` |
| 21633 | GET | `/api/onboarding/status` | `api_onboarding_status` |
| 21667 | POST | `/api/onboarding/dismiss` | `api_onboarding_dismiss` |
| 21680 | GET | `/api/changelog/latest` | `api_changelog_latest` |
| 21706 | GET | `/api/changelog/recent` | `api_changelog_recent` |
| 21727 | POST | `/api/changelog/seen` | `api_changelog_seen` |
| 22250 | GET | `/api/update/check` | `api_check_update` |
| 22274 | GET | `/api/update/version` | `api_get_version` |
| 22283 | POST | `/api/update/download` | `api_download_update` |
| 22308 | POST | `/api/update/install` | `api_install_update` |
| 22324 | GET | `/api/printers` | `api_get_printers` |
| 22364 | POST | `/api/printers` | `api_add_printer` |
| 22426 | GET | `/api/printers/discover` | `api_discover_printers` |
| 22489 | GET | `/api/printers/<int:pid>/job-thumb` | `api_printer_job_thumb` |
| 22517 | GET | `/api/printers/<int:pid>/status` | `api_printer_status` |
| 22572 | POST | `/api/printers/<int:pid>/upload` | `api_printer_upload` |
| 22603 | PUT | `/api/printers/<int:pid>/brand` | `api_printer_set_brand` |
| 22627 | PUT | `/api/printers/<int:pid>/power` | `api_printer_set_power` |
| 22656 | GET | `/api/printers/<int:pid>/camera/stream` | `api_printer_camera_stream` |
| 22701 | PUT | `/api/printers/<int:pid>` | `api_edit_printer` |
| 22788 | DELETE | `/api/printers/<int:pid>` | `api_delete_printer` |
| 22910 | POST | `/api/bambuddy/printers` | `api_bambuddy_printers` |
| 22943 | GET | `/api/printers/<int:pid>/camera/bambuddy` | `api_printer_camera_bambuddy` |
| 23332 | GET | `/api/printers/<int:pid>/camera` | `api_printer_camera` |
| 23400 | GET | `/api/printers/<int:pid>/maintenance` | `api_printer_maintenance_list` |
| 23457 | POST | `/api/printers/<int:pid>/maintenance` | `api_printer_maintenance_create` |
| 23496 | POST | `/api/printers/maintenance/<int:task_id>/reset` | `api_printer_maintenance_reset` |
| 23536 | PUT | `/api/printers/maintenance/<int:task_id>` | `api_printer_maintenance_update` |
| 23575 | DELETE | `/api/printers/maintenance/<int:task_id>` | `api_printer_maintenance_delete` |
| 23593 | POST | `/api/printers/<int:pid>/hours/add` | `api_printer_add_hours` |
| 23619 | GET | `/api/printers/maintenance/due` | `api_printer_maintenance_due` |
| 23779 | POST | `/api/app/quit` | `api_quit_app` |
| 23798 | POST | `/api/app/save-cache` | `api_save_cache` |
| 23887 | POST | `/api/ollama/sos-print/questions` | `api_ollama_sos_print_questions` |
| 23986 | POST | `/api/ollama/sos-print/next-question` | `api_ollama_sos_print_next_question` |
| 24181 | POST | `/api/ollama/sos-print` | `api_ollama_sos_print` |
| 24443 | GET | `/api/sos-print/conversations` | `api_sos_print_conversations_list` |
| 24466 | GET | `/api/sos-print/conversations/<int:conv_id>` | `api_sos_print_conversation_get` |
| 24475 | DELETE | `/api/sos-print/conversations/<int:conv_id>` | `api_sos_print_conversation_delete` |
| 24503 | GET | `/api/sos-print/conversations/photo/<path:filename>` | `api_sos_print_conversation_photo` |
| 24525 | POST | `/api/sos-print/conversations/<int:conv_id>/photo` | `api_sos_print_conversation_add_photo` |
| 24550 | POST | `/api/sos-print/conversations/<int:conv_id>/resolve` | `api_sos_print_conversation_resolve` |
| 24582 | POST | `/api/sos-print/conversations/<int:conv_id>/reopen` | `api_sos_print_conversation_reopen` |
| 24592 | POST | `/api/ollama/semantic-search` | `api_ollama_semantic_search` |
| 24920 | POST | `/api/ollama/recommend-profile` | `api_ollama_recommend_profile` |
| 25171 | POST | `/api/nesting/arrange` | `api_nesting_arrange` |
| 25274 | POST | `/api/ollama/recommend-profile-batch` | `api_ollama_recommend_profile_batch` |
| 25449 | GET | `/api/ai/restock-check` | `api_ai_restock_check` |
| 25637 | GET | `/api/eco/estimate` | `api_eco_estimate` |
| 25803 | POST | `/api/accounts/tigertag/login` | `tigertag_password_login` |
| 26012 | POST | `/api/accounts/tigertag/auto-detect-studio` | `tigertag_auto_detect_studio` |
| 26094 | GET | `/api/filament/spools` | `api_filament_spools` |
| 26228 | GET | `/api/links` | `api_links` |
| 26371 | GET | `/api/filament/buy-links` | `api_filament_buy_links` |
| 26509 | GET | `/api/reports/monthly` | `api_report_monthly` |
| 26528 | GET | `/api/reports/period` | `api_report_period` |
| 26636 | POST | `/api/reports/export` | `api_report_export` |
| 26649 | POST | `/api/reports/export-native` | `api_report_export_native` |
| 26683 | GET | `/api/filament/spool-report` | `api_spool_report` |
| 27003 | POST | `/api/model-updates/check` | `api_model_updates_check` |
| 27017 | GET | `/api/model-updates` | `api_model_updates_list` |
| 27044 | POST | `/api/model-updates/<int:item_id>/dismiss` | `api_model_updates_dismiss` |
| 27670 | GET | `/api/filament/shop-availability` | `api_filament_shop_availability` |
| 27684 | GET | `/api/filament/low-stock` | `api_filament_low_stock` |
| 27848 | GET | `/api/filament/restock` | `api_filament_restock` |
| 27917 | POST | `/api/filament/restock/flag` | `api_filament_restock_flag` |
| 27944 | POST | `/api/filament/restock/snooze` | `api_filament_restock_snooze` |
| 28043 | POST | `/api/files/pre-print-check` | `api_pre_print_check` |
| 28136 | GET | `/api/filament/compatibility` | `api_filament_compatibility` |
| 28218 | GET | `/api/filament/printable-files` | `api_filament_printable_files` |
| 28268 | GET | `/api/filament/printable-now` | `api_filament_printable_now` |
| 28341 | GET | `/api/filament/tigertag` | `api_list_tigertag_spools` |
| 28548 | POST | `/api/filament/manual/import/preview` | `api_manual_spools_import_preview` |
| 28570 | POST | `/api/filament/manual/import` | `api_manual_spools_import` |
| 28686 | GET | `/api/slicers/installed` | `api_slicers_installed` |
| 28700 | GET | `/api/slicers/discover` | `api_slicers_discover` |
| 28734 | POST | `/api/slicers/discover/decline` | `api_slicers_discover_decline` |
| 28742 | GET | `/manifest.json` | `pwa_manifest` |
| 28777 | GET | `/api/network-info` | `api_network_info` |
| 28787 | GET | `/api/ping` | `api_ping` |
| 29010 | GET | `/api/qrcode` | `api_qrcode` |
| 29080 | GET | `/api/remote-access` | `api_remote_access` |
| 29090 | POST | `/api/remote-access/toggle` | `api_remote_access_toggle` |
| 29148 | POST | `/api/remote-access/custom` | `api_remote_access_custom` |
| 29170 | POST | `/api/remote-access/disable-custom` | `api_remote_access_disable_custom` |
| 29187 | POST | `/api/remote-access/configure` | `api_remote_access_configure` |
| 29215 | POST | `/api/remote-access/disable-fixed` | `api_remote_access_disable_fixed` |

## 3. `main.py` — fonctions et classes de premier niveau

```
    40  def _portable_data_dir
    54  def _early_extra_libs_dir
    75  def _early_splash_wanted
    87  def _early_splash_version
    97  def _early_splash_texts
   127  def _early_splash_theme
   143  def _early_splash_run
   219  class _EarlySplash
   241  def _early_splash_status
   309  def _find_owning_packages
   321  def _deep_check_module
   335  def _auto_install_missing_modules
   436  def _frozen_install_wheel
   482  def _frozen_http_json
   490  def _frozen_http_bytes
   509  def _frozen_supported_tags
   525  def _frozen_pick_wheel
   550  def _frozen_dist_importable
   562  def _frozen_extract_wheel
   589  def _frozen_install_pure_sdist
   633  def _frozen_resolve_dist
   706  def _frozen_repair_one
   733  def _ensure_optional_module
   753  def _early_app_version
   764  def _frozen_repair_modules
   839  def _module_check_key
   867  def _module_check_stamp_valid
   887  def _module_check_stamp_write
   902  def _run_startup_module_check
   948  class _LazyImport
  1042  def _user_is_active
  1054  def _queue_thumb_task
  1070  def _release_thumb_inflight
  1075  def _is_ignored_recently
  1084  def _load_repair_ignored
  1093  def _save_repair_ignored
  1102  def mark_repair_attempted
  1111  def _release_persistent_renderer
  1121  def _effective_cpu_count
  1147  def _smb_host_of
  1151  def _smb_host_is_paused
  1155  def _smb_host_mark_down
  1168  def _machine_is_modest
  1179  def _rss_cap_bytes
  1189  def _process_rss
  1200  def _trim_memory
  1224  def _trim_memory_if_needed
  1233  def _low_memory
  1259  def _thumb_allowed_workers
  1304  def _thumb_session_note_start
  1317  def _thumb_session_note_result
  1325  def _thumb_session_maybe_finish
  1341  def get_thumb_timeout
  1354  def _wv_dialog
  1360  def _wv_save_dialog
  1377  def _webview2_runtime_version
  1448  def _find_chromium_app_browser
  1463  def _open_app_window_fallback
  1484  def _tell_window_fallback
  1507  def _start_tray_icon
  1657  def _lower_thread_priority
  1679  def _prevent_system_sleep
  1719  def _server_bind_host
  1724  def get_base_path
  1727  def get_data_path
  1742  def _detect_server_edition
  1759  def _port_is_free
  1771  def _port_held_by_stellio
  1781  def _resolve_server_port
  1806  def _local_port
  1862  def _trash_retention_seconds
  1871  def _trash_save_manifest
  1884  def _trash_load_registry
  1902  def _purge_expired_trash
  1924  def journal_log
  1947  def _journal_convert_results
  1954  def _move_file_to_trash
  1998  def setup_logging
  2065  def _check_required_modules
  2131  def _modules_report_get
  2141  def _modules_report_background
  2156  def formatSize
  2167  def _setup_rar_tool
  2197  def _setup_ffmpeg_tool
  2246  def load_settings
  2256  def save_settings
  2267  def _get_startup_launch_command
  2278  def _get_startup_launch_args
  2289  def _macos_launch_agent_path
  2292  def _linux_autostart_desktop_path
  2295  def _read_startup_registry_command
  2309  def is_startup_enabled
  2317  def is_startup_minimized
  2331  def set_startup_enabled
  2415  def save_cache_on_exit
  2447  def _cleanup_expired_shares
  2459  def _cleanup_slicer_fetch_links
  2466  def _smb_kwargs_for_path
  2490  def encrypt_password
  2501  def _decrypt_v2
  2509  def decrypt_password
  2557  def _is_encrypted_format
  2560  def _is_legacy_encrypted
  2563  def decrypt_account_secret
  2571  def _safe_int
  2579  def migrate_account_passwords_to_random_iv
  2620  def upgrade_legacy_secrets_to_gcm
  2664  def migrate_printer_api_keys
  2686  def get_db
  2695  def _tags_for_paths
  2711  def init_db
  3098  def migrate_print_history
  3142  def migrate_printer_maintenance
  3175  def migrate_stellio_extras
  3292  def migrate_print_photos
  3306  def migrate_manual_filament_spools
  3338  def migrate_users_recovery_code
  3361  def stamp_schema_version
  3427  def _build_bambu_result_from_state
  3495  class BambuPersistentConnection
  3583  def _ensure_bambu_connection
  3603  def _stop_bambu_connection
  3610  def _generate_bambu_mjpeg_stream
  3675  def _generate_bambu_auto_stream
  3686  def _generate_bambu_rtsp_mjpeg_stream
  3740  def _elegoo_sdcp_discover
  3761  def _elegoo_cc2_serial_from_http
  3776  def _elegoo_cc2_deep_merge
  3784  def _elegoo_cc2_register_ok
  3791  def _elegoo_cc2_discover
  3810  def _hosted
  3820  def _safe_quote_pdf_filename
  3829  def _ensure_quote_columns
  3836  def _migrate_legacy_quote_logo
  3842  def _discover_usb_if_loaded
  3847  def _discover_bambu_ssdp
  3894  def _sdcp_is_resin
  3904  def _discover_photon
  3947  def _discover_elegoo_broadcast
  4020  def _discover_flashforge
  4059  def _get_all_lan_prefixes
  4078  def _scan_lan_for_printers
  4165  def _build_elegoo_sdcp_result
  4189  class ElegooSDCPConnection
  4326  def _ensure_elegoo_sdcp_connection
  4346  def _stop_elegoo_sdcp_connection
  4353  def _build_creality_result
  4388  class CrealityConnection
  4473  def _ensure_creality_connection
  4488  def _stop_creality_connection
  4495  def _build_flashforge_result
  4518  class FlashForgePersistentConnection
  4593  def _ensure_flashforge_connection
  4613  def _stop_flashforge_connection
  4630  def _klipper_gcode_meta
  4656  def _klipper_gcode_bounds
  4663  def _build_elegoo_cc2_result
  4691  class ElegooCC2Connection
  4834  def _ensure_elegoo_cc2_connection
  4859  def _fetch_klipper_spoolman_active_spool
  4895  def _stop_elegoo_cc2_connection
  4909  def _clean_external_url
  4925  def _printers_ext_reload
  4952  def _local_printer_reachable
  4967  def _pbase
  4978  def _pbase_is_external
  4982  def _extra_printer_port
  4990  class PrinterManager
  5476  def parse_printer_config
  5495  def is_first_launch
  5503  def hash_pw
  5508  def _scrypt_hex
  5511  def hash_pw_strong
  5515  def verify_pw_strong
  5536  def _is_legacy_hash
  5545  def generate_recovery_code
  5552  def normalize_answer
  5555  def hash_answer
  5558  def verify_answer
  5561  def login_required
  5579  def _block_source_files
  5603  def _request_is_https
  5613  class _AutoSecureSessionInterface
  5626  def _desktop_url
  5633  def _own_ip_addresses
  5658  def _browser_blocked_response
  5677  def _is_extension_origin
  5682  def _extension_cors_preflight
  5695  def _extension_cors_headers
  5703  def _desktop_only_guard
  5725  def _desktop_only_cookie
  5732  def _csrf_protect
  5776  def _is_viewer
  5779  def _viewer_sanitize
  5788  def _viewer_guard
  5828  def _gzip_big_json
  5856  def _gzip_static_files
  5896  def _set_security_headers
  5926  def _handle_payload_too_large
  5930  def _handle_internal_error
  5940  def _step_to_trimesh
  5969  def _amf_to_trimesh
  6044  def _stl_huge_limit
  6059  class ModelTooLargeError
  6063  def _stl_is_huge
  6073  def _stl_binary_count
  6090  def _stl_looks_ascii
  6095  def _stl_is_ascii
  6108  def _stl_ascii_chunks
  6152  def _stl_iter_chunks
  6171  def stl_stream_stats
  6192  def stl_cluster_decimate
  6230  def _check_mesh_fits_in_memory
  6245  def load_model_mesh
  6284  class UnsafeArchiveError
  6287  def _assert_safe_member_path
  6301  def _assert_archive_limits
  6307  def safe_extract_zip
  6314  def safe_extract_tar
  6329  def safe_extract_rar
  6339  def safe_extract_7z
  6353  def is_virtual_archive_path
  6356  def split_virtual_archive_path
  6360  def read_archive_entry_bytes
  6381  def get_cache_key
  6385  def load_file_cache
  6412  def _read_cache_json_safe
  6433  def _atomic_replace
  6451  def save_file_cache
  6479  def note_deleted_paths
  6491  def drop_recently_deleted
  6511  def invalidate_cache
  6519  def _migrate_file_cache_schema
  6591  def _backfill_multiplate_tags
  6653  def _norm_source_path
  6657  def _cache_add_downloaded_file
  6721  def _invalidate_cache_after_download
  6733  def mark_download_complete_and_refresh_thumbnail
  6751  def process_generation_queue
  6950  def _get_transformed_scene_geometries
  6970  def _concatenate_filtering_outliers
  7008  def _parse_3mf_plate_object_ids
  7040  def get_3mf_plate_count
  7049  def _plate_count_memoized
  7062  def _hex_to_rgb
  7073  def _decode_paint_state
  7107  def _read_3mf_color_context
  7154  def _read_3mf_material_groups
  7172  def _export_colored_stl
  7196  def _fast_parse_mesh_block
  7259  def _resolve_3mf_plate_mesh
  7589  def load_3mf_mesh
  7731  def _build_multiplate_overview_mesh
  7796  def create_fallback_thumbnail
  7834  def _draw_fallback_cube
  7849  def _thumb_base_rgb
  7860  def _clean_preview_background
  7894  def _prusa_mono_filament_rgb
  7914  def _extract_3mf_embedded_preview
  7964  def _extract_3mf_plate_montage
  8031  def _consume_thumb_timeout
  8040  def _live_thumb_ghosts
  8047  def _render_cancelled
  8052  def _wait_for_thumb_ghosts
  8076  def _thumb_sig
  8084  def _thumb_json_load
  8093  def _thumb_json_save
  8103  def _thumb_crash_init
  8123  def _thumb_crashed_before
  8132  def _thumb_inflight_mark
  8147  def _thumb_worker_cmd
  8153  def _thumb_crash_record
  8161  def _render_thumb_isolated
  8210  def generate_thumbnail_pyrender
  8289  def _thumb_tmp_path
  8299  def _thumb_tmp_dir
  8310  def _sweep_thumb_tmp
  8333  def _thumb_tmp_space_ok
  8342  def _generate_thumbnail_pyrender_impl
  8624  def _raster_zbuffer
  8695  def _generate_thumbnail_raster
  8802  def _mesh_open_edge_count
  8829  def mesh_really_needs_repair
  8848  def _analysis_hash
  8852  def _analysis_stat
  8860  def analysis_db_get
  8881  def analysis_db_put
  8901  def analyze_3d_file_stored
  8914  def analysis_background_worker
  8977  def thumb_render_migration_worker
  9088  def _record_integrity_hint
  9104  def _take_integrity_hint
  9113  def _analyze_huge_stl
  9134  def analyze_3d_file
  9203  def _flush_analysis_pending
  9227  def _queue_analysis_for_cache
  9248  def get_cached_3d_analysis
  9296  def api_analyze_file
  9380  def _ui_file
  9388  def index
  9393  def ui_script
  9398  def ui_paged_script
  9403  def ui_v113_script
  9409  def ui_planning_script
  9416  def suite_js
  9421  def ui_assistant_script
  9426  def ui_api_tokens_script
  9431  def ui_loginlog_script
  9436  def ui_trace_script
  9440  def ui_management_script
  9444  def ui_filament_tags_script
  9449  def ui_style
  9454  def ui_service_worker
  9465  def _macos_ui_lang
  9477  def _system_ui_lang
  9514  def api_first_launch
  9525  def _check_rate_limit
  9539  def _record_failed_attempt
  9544  def _client_ip
  9547  def _check_ip_rate_limit
  9560  def _record_ip_failure
  9564  def _clear_attempts
  9570  def api_register
  9618  def api_login
  9663  def api_logout
  9670  def api_me
  9677  def api_guests_list
  9692  def api_guests_create
  9716  def api_guests_update
  9737  def api_guests_delete
  9753  def api_get_security_question
  9771  def api_regenerate_recovery_code
  9791  def api_reset_with_recovery
  9838  def api_app_config
  9848  def api_get_sources
  9864  def _network_up
  9888  def _smb_host_reachable
  9900  def _check_one_source_available
  9927  def api_sources_status
  9962  def _count_3d_files
  9981  def api_source_suggestions
 10033  def api_add_source
 10075  def api_add_sources_from_drop
 10146  def api_upload_dropped_files
 10226  def api_update_source
 10279  def api_delete_source
 10353  def api_get_accounts
 10371  def api_get_account
 10394  def api_get_account_key
 10418  def validate_thingiverse_account
 10505  def api_save_account
 10576  def _nexprint_save_token
 10591  def _nexprint_save_credentials
 10607  def _nexprint_load_credentials
 10625  def _nexprint_autofill_js
 10665  def _nexprint_cookie_from_window
 10683  def api_nexprint_browser_login
 10766  def api_nexprint_browser_login_status
 10794  def _host_matches
 10799  def _clean_cookie_header
 10806  def _bl_save_token
 10821  def _bl_save_credentials
 10836  def _bl_load_credentials
 10853  def _bl_autofill_js
 10906  def _bl_scan_jwt
 10916  def _bl_cookies_from_window
 10938  def api_platform_browser_login
 11045  def api_platform_browser_login_status
 11054  def api_save_printables_account
 11078  def api_delete_account
 11093  def _viewer_cache_file
 11106  def _viewer_cache_store
 11138  def _viewer_build_3mf
 11152  def api_file_mesh
 11291  def api_file_plate_count
 11326  def _unique_file_path
 11336  def _rewrite_3mf_model_settings
 11377  def _rewrite_3mf_build_items
 11397  def _rewrite_3mf_xml_parts
 11424  def _split_3mf_plate_to_3mf
 11465  def _split_3mf_plate_to_stl
 11477  class _JobCancelled
 11484  def _purge_split_jobs
 11492  def _run_split_plates
 11528  def api_split_plates
 11607  def api_split_plates_status
 11618  def api_split_plates_cancel
 11632  def _is_hidden_plate_path
 11636  def _thumb_base_path
 11641  def _has_thumb_on_disk
 11646  def _write_thumb_from_3mf_preview
 11666  def _hide_dir_on_windows
 11675  def _rescan_sources_in_background
 11696  def _expand_multiplate_3mf_for_project
 11755  def _expand_project_file_items
 11776  def api_ui_activity
 11785  def api_get_thumb
 11814  def update_cache_thumb_status
 11834  def _schedule_trailing_thumb_flush
 11846  def _run_trailing_thumb_flush
 11856  def flush_pending_thumb_updates
 11893  def pregenerate_thumbnails_on_startup
 11960  def api_thumb_failures
 11972  def api_check_thumb
 12015  def reconcile_thumbnails_with_disk
 12100  def _journal_entry_can_undo
 12115  def api_journal_list
 12145  def api_journal_undo
 12188  def api_thumb_cancel
 12214  def api_thumb_progress
 12253  def api_thumb_pause
 12264  def api_thumb_summary
 12274  def api_generate_thumb_now
 12313  def api_regen_thumb_batch
 12354  def api_analysis_run
 12362  def api_analyze_now
 12374  def api_get_tags
 12386  def api_create_tag
 12410  def api_update_tag
 12435  def api_delete_tag
 12453  def api_restore_tag
 12478  def api_assign_tags
 12506  def api_assign_tags_bulk_add
 12536  def extract_archive_to_disk
 12608  def scan_local_folder
 12669  def scan_smb_folder_recursive
 12757  def _get_or_create_tag
 12771  def _auto_tag_new_files
 12823  def _source_allowed_exts
 12840  def _filter_files_for_source
 12847  def _drop_disabled_type_files
 12869  def _do_background_scan
 13088  def _auto_scan_scheduler
 13122  def _md5_path
 13132  def _cache_listing_shared
 13158  def _read_cache_for_listing
 13172  def _fold
 13177  def _dir_of
 13189  def _listing_sort_spec
 13195  def _listing_sorted
 13209  def _file_print_columns
 13253  def api_file_print_columns
 13267  def _enrich_listing_page
 13315  def _listing_visible
 13320  def _is_bigprint_entry
 13327  def _listing_bp_paths
 13338  def _files_page_fast
 13374  def api_files_summary
 13403  def api_files_lookup
 13435  def api_get_files
 13638  def api_check_changes
 13678  def api_invalidate_cache_route
 13684  def api_scan_status
 13690  def scan_delta
 13711  def api_create_share_link
 13747  def slicer_fetch_file
 13779  def download_shared_file
 13796  def _get_or_create_local_peer_key
 13803  def _get_primary_user_id
 13811  def require_peer_key
 13826  def api_peer_handshake
 13836  def api_peer_receive_file
 13911  class _bulk_source_scope
 13924  def _get_all_source_paths
 13945  def _is_path_within_sources
 13995  def _get_source_root_paths
 14008  def _cleanup_empty_parent_dirs
 14030  def _show_open_with_dialog_windows
 14069  def api_open_file_with
 14108  def api_file_exists
 14166  def api_restore_trash_batch
 14174  def api_restore_trash_batch_core
 14247  def api_rename_file
 14316  def api_find_duplicates
 14363  def _analysis_db_get_many
 14388  def _similar_signature
 14392  def _group_similar
 14411  def _geometric_signatures_match
 14430  def api_find_similar_duplicates
 14527  def api_get_stats
 14669  def api_get_print_history
 14774  def api_delete_print_history
 14792  def api_clear_print_history
 14807  def _sync_print_success_links
 14832  def api_manual_print_history
 14932  def api_printed_files
 14956  def api_print_history_delete_by_file
 14998  def _multiplate_sent_from_parts
 15021  def api_print_history_mark_sent
 15050  def api_print_history_by_file
 15082  def api_rate_print_history
 15123  def api_set_print_history_cost
 15167  def api_get_print_photos
 15197  def api_add_print_photo
 15249  def api_get_print_photo_image
 15268  def api_update_print_photo
 15286  def api_delete_print_photo
 15307  def api_browse_folder
 15329  def api_move_file
 15423  def api_decompress_archive
 15488  def api_archive_extract_entry
 15527  def api_cleanup_archive
 15542  def get_slice_temp_dir
 15556  def _export_reoriented_mesh
 15588  def _slicer_reads_cad_natively
 15596  def _prepare_model_for_slicer
 15628  def _popen_kwargs_silent
 15634  def _slicer_search_roots
 15647  def _find_exe_by_glob
 15658  def _find_exe_in_registry
 15677  def _locate_slicer
 15683  def _macos_search_roots
 15688  def _macos_bundle_executable
 15717  def _find_app_bundle
 15730  def _locate_slicer_macos
 15916  def locate_slicer_by_id
 15942  def _detect_cura
 15980  def detect_installed_slicers
 16016  def get_cached_installed_slicers
 16023  def _parse_duration_to_seconds
 16038  def _seconds_to_result
 16055  def _extract_gcode_from_gcode3mf
 16085  def _filament_length_m_to_weight_g
 16090  def _extract_weight_time_from_gcode_text
 16127  def parse_bambu_orca_gcode3mf
 16134  def parse_slic3r_derived_gcode
 16150  def parse_cura_gcode
 16161  def parse_generic_output
 16171  def _json_profile_type
 16179  def run_silent_slice
 16311  def _slice_cache_set
 16317  def process_slice_estimate_queue
 16422  def detect_platform_from_path
 16434  def find_slicer_by_name
 16446  def _clean_scale_pct
 16454  def _slice_estimate_key
 16462  def _attached_gcode_estimate
 16481  def api_request_slice_estimate
 16517  def _get_cached_slice_estimate_seconds
 16526  def api_get_slice_estimate
 16564  def _resolve_slicer_family
 16582  def _profile_fits_family
 16591  def _normalize_hex_colour
 16598  def _assigned_spool_for_files
 16615  def _filament_profiles_with_colour
 16663  def _resolve_slicer_profile_paths
 16728  def _is_resin_printer_row
 16733  def _installed_resin_slicer_value
 16746  def _slicer_for_printer
 16773  def api_slicer_process_profiles
 16806  def api_send_to_slicer
 17004  def api_slicer_send_batch
 17111  def api_pick_folder
 17131  def api_pick_file
 17156  def api_test_connection
 17221  def _find_covering_source
 17252  def api_create_download_folder
 17414  def api_download_progress
 17429  def api_download_cancel
 17447  def printables_get_model_files
 17485  def printables_get_download_link
 17535  class NexprintError
 17541  def _nexprint_clean_token
 17551  def _nexprint_json
 17575  def _nexprint_auth_strategies
 17585  def nexprint_get_model_files
 17739  def makerworld_get_model_files
 17950  def _makerworld_save_token
 17969  def makerworld_login_step1
 18002  def makerworld_login_step2
 18031  def makerworld_disconnect
 18049  class ModelPageError
 18055  def _is_public_http_url
 18071  def model_page_get_files
 18134  def _cookie_header_to_dict
 18143  def crealitycloud_get_model_files
 18215  def snapmaker_get_model_files
 18286  def _download_model_page_platform
 18392  def _makerworld_token_for_user
 18404  def _makerworld_url_parts
 18419  def _dl_tag
 18427  def _dl_select
 18432  def _dl_target_dir
 18454  def _dl_existing_names
 18462  def _dl_file_name
 18466  def _dl_choices
 18490  def _thingiverse_list_files
 18510  def _dl_account_secret
 18522  def _dl_listing
 18555  def _normalize_download_url
 18565  def api_download_preview
 18610  def api_download_file
 19311  def _ensure_download_folder_registered
 19346  def save_download_history
 19362  def api_get_download_history
 19379  def api_clear_download_history
 19395  def api_get_file_data
 19428  def _follow_model_notes
 19451  def api_model_notes_get
 19466  def api_model_notes_put
 19491  def api_get_favorites
 19511  def api_toggle_favorite
 19549  def api_get_print_queue
 19567  def api_add_to_print_queue
 19602  def api_remove_from_print_queue
 19625  def api_reorder_print_queue
 19649  def api_presence_heartbeat
 19675  def api_presence_active
 19695  def _notif_kind
 19703  def api_get_notifications
 19731  def _register_toast_identity
 19749  def _send_windows_toast
 19774  def _toast_worker
 19784  def _send_native_notification
 19800  def _send_native_notification_now
 19829  def _server_t
 19844  def _webhook_emit
 19865  def _webhook_active
 19876  def _push_notify_async
 19883  def _push_wanted
 19897  def _normalize_dedup_key
 19902  def _dedupe_notifications_once
 19931  def api_create_notification
 19973  def api_mark_notification_read
 19993  def _notif_category
 20015  def _notif_source
 20039  def api_notifications_all
 20072  def api_notifications_clear_read
 20084  def api_mark_all_notifications_read
 20103  def api_delete_notification
 20120  def _project_effective_status
 20132  def api_get_projects
 20174  def api_create_project
 20207  def api_get_project
 20253  def api_update_project
 20284  def api_delete_project
 20320  def api_restore_project
 20353  def api_add_project_files
 20387  def api_update_project_file
 20460  def _acct_redact
 20469  def _acct_log
 20475  def _acct_json_shape
 20483  def _acct_probe
 20515  def _acct_extract_list
 20533  def _acct_deep_items
 20555  def _acct_ts
 20560  def _acct_first
 20568  def _acct_norm_thingiverse
 20586  def _acct_norm_makerworld
 20613  def _acct_norm_generic
 20664  def _acct_token_for
 20685  def _acct_run_candidates
 20723  def _acct_cands
 20771  def _load_mesh_for_conversion
 20869  def _feedback_repo
 20873  def _feedback_relay
 20879  def _feedback_load
 20891  def _feedback_save
 20898  def _feedback_status
 20911  def _feedback_public
 20924  def _gh_headers
 20932  def _feedback_refresh
 20966  def _feedback_find
 20972  def api_feedback_config
 20981  def api_system_modules
 21009  def _redact_secrets
 21023  def _get_ram_info
 21049  def _printers_tech_summary
 21072  def _collect_diagnostic_info
 21156  def build_diagnostic_zip_bytes
 21172  def _log_tail_counts
 21195  def _collect_health_info
 21267  def api_diagnostic_health
 21279  def api_export_logs
 21291  def api_export_logs_native
 21324  def api_logs_tail
 21364  def api_debug_session_status
 21370  def api_debug_session_enable
 21383  def api_get_settings
 21418  def api_undo_settings
 21432  def api_save_settings
 21552  def load_changelog
 21572  def api_get_suggestions
 21633  def api_onboarding_status
 21667  def api_onboarding_dismiss
 21680  def api_changelog_latest
 21706  def api_changelog_recent
 21727  def api_changelog_seen
 21741  def _fetch_expected_sha256
 21772  def _extract_release_notes_for_lang
 21792  def get_current_app_language
 21800  def get_current_version
 21806  def _release_age_minutes
 21815  def check_for_updates
 21906  def _find_real_content_dir
 21918  def install_update
 22181  def download_update
 22235  def _check_for_updates_cached
 22250  def api_check_update
 22274  def api_get_version
 22283  def api_download_update
 22308  def api_install_update
 22324  def api_get_printers
 22345  def _extract_bed_config
 22364  def api_add_printer
 22426  def api_discover_printers
 22469  def _klipper_fetch_job_thumbnail
 22489  def api_printer_job_thumb
 22517  def api_printer_status
 22572  def api_printer_upload
 22603  def api_printer_set_brand
 22627  def api_printer_set_power
 22656  def api_printer_camera_stream
 22701  def api_edit_printer
 22788  def api_delete_printer
 22811  def _bambuddy_base
 22825  def _bambuddy_get
 22832  def _bambuddy_clean_config
 22849  def _bambuddy_printer_id
 22856  def _bambuddy_status
 22910  def api_bambuddy_printers
 22943  def api_printer_camera_bambuddy
 22975  def _resolve_printer_camera
 23115  def _ensure_v086_tables
 23158  def _printer_status_cached
 23176  def _extract_jpeg
 23185  def _grab_mjpeg_frame
 23208  def _timelapse_grab_frame
 23278  def _compute_quality_drift
 23332  def api_printer_camera
 23349  def _fetch_moonraker_total_print_hours
 23363  def _serialize_maintenance_task
 23400  def api_printer_maintenance_list
 23457  def api_printer_maintenance_create
 23496  def api_printer_maintenance_reset
 23536  def api_printer_maintenance_update
 23575  def api_printer_maintenance_delete
 23593  def api_printer_add_hours
 23619  def api_printer_maintenance_due
 23668  def _ensure_workshop_tables
 23711  def _least_loaded_printer
 23725  def _num
 23750  def _cleanup_before_exit
 23779  def api_quit_app
 23798  def api_save_cache
 23844  def _visual_ollama_opts
 23849  def _visual_local_check
 23854  def _material_ref_block
 23859  def _autofill_actual_print_time
 23887  def api_ollama_sos_print_questions
 23986  def api_ollama_sos_print_next_question
 24151  def _prepare_sosprint_photo_b64
 24163  def _save_sosprint_conversation_photo
 24181  def api_ollama_sos_print
 24405  def _sosprint_serialize_conversation
 24443  def api_sos_print_conversations_list
 24466  def api_sos_print_conversation_get
 24475  def api_sos_print_conversation_delete
 24503  def api_sos_print_conversation_photo
 24525  def api_sos_print_conversation_add_photo
 24550  def api_sos_print_conversation_resolve
 24582  def api_sos_print_conversation_reopen
 24592  def api_ollama_semantic_search
 24712  def _analyze_mesh_for_recommendation
 24746  def _get_profile_success_stats
 24788  def _build_slim_profiles_with_history
 24800  def _resolve_recommended_profile_id
 24810  def _profile_matches_printer
 24816  def _filter_profiles_by_selection
 24828  def _find_selected_filament_profile
 24839  def _build_filament_context_note
 24857  def _format_duration_fr
 24863  def _estimate_print_seconds
 24901  def _build_process_filament_note
 24920  def api_ollama_recommend_profile
 25041  def _pack_footprints_shelf
 25076  def _pack_footprints
 25104  def _get_polygon_footprint
 25113  def _pack_polygons
 25171  def api_nesting_arrange
 25274  def api_ollama_recommend_profile_batch
 25364  def _get_spoolman_slots
 25369  def _slot_usable_g
 25378  def _slot_needs_spool_change
 25384  def _get_spool_remaining_g
 25408  def _check_restock_for_files
 25449  def api_ai_restock_check
 25461  def _get_required_weight_for_file
 25497  def _compute_estimated_cost
 25574  def _get_material_for_file
 25595  def _compute_eco_estimate
 25637  def api_eco_estimate
 25648  def _get_bambu_ams_slots
 25687  def _get_manual_filament_slots
 25747  def _tigertag_lookup_email
 25789  def _tigertag_login_throttled
 25803  def tigertag_password_login
 25869  def _tigertag_server_extra_roots
 25893  def _tigertag_studio_platform_bases
 25903  def _tigertag_studio_candidate_roots
 25931  def _tigertag_studio_scan_tokens
 26012  def tigertag_auto_detect_studio
 26094  def api_filament_spools
 26153  def _shop_site_key
 26165  def _load_ofd_shops
 26179  def _merge_ofd_shops
 26203  def load_useful_links
 26207  def _load_useful_links_base
 26228  def api_links
 26247  def _low_stock_thresholds
 26261  def _is_low_stock
 26270  def _spool_search_query
 26281  def _brand_key
 26286  def _shop_brand_aliases
 26303  def _shop_matches_brand
 26321  def _brand_shop_query
 26336  def _spool_buy_info
 26371  def api_filament_buy_links
 26412  def _prev_month
 26420  def _report_period_bounds
 26438  def _monthly_report_data
 26446  def _report_data_range
 26509  def api_report_monthly
 26528  def api_report_period
 26554  def build_report_pdf_bytes
 26636  def api_report_export
 26649  def api_report_export_native
 26683  def api_spool_report
 26740  def _model_ref_from_url
 26755  def _parse_remote_dt
 26772  def _fingerprint
 26777  def _printables_fetch_state
 26811  def _makerworld_fetch_state
 26836  def _thingiverse_fetch_state
 26856  def _insert_notification_once
 26872  def _model_updates_collect
 26892  def _thingiverse_token_for
 26906  def _check_one_model_update
 26972  def _model_updates_run
 27003  def api_model_updates_check
 27017  def api_model_updates_list
 27044  def api_model_updates_dismiss
 27065  def _append_stock_aware_warnings
 27146  def _filament_info_for_file
 27211  def _shop_norm
 27216  def _shop_tokens
 27220  def _hex_to_color_group
 27252  def _build_spool_spec
 27281  def _eval_product
 27302  def _shop_http_get
 27313  def _shop_platform
 27327  def _shop_origin
 27333  def _shop_base
 27343  def _price_str
 27351  def _shop_search_shopify
 27384  def _html_text
 27389  def _prestashop_parse_html
 27411  def _page_availability
 27423  def _shop_search_prestashop
 27471  def _shop_search_woocommerce
 27496  def _check_shop
 27528  def load_filament_shops
 27541  def _search_spool_in_shops
 27670  def api_filament_shop_availability
 27684  def api_filament_low_stock
 27744  def _restock_threshold_g
 27752  def _restock_key
 27756  def _restock_collect_spools
 27801  def _restock_forecast_days
 27809  def _forecast_daily_use
 27848  def api_filament_restock
 27917  def api_filament_restock_flag
 27944  def api_filament_restock_snooze
 27971  def _bed_fit
 27989  def _append_bed_fit_warnings
 28043  def api_pre_print_check
 28136  def api_filament_compatibility
 28206  def _slot_matches_material
 28218  def api_filament_printable_files
 28268  def api_filament_printable_now
 28341  def api_list_tigertag_spools
 28389  def _spool_import_norm
 28395  def _spool_import_color_hex
 28420  def _spool_import_read_table
 28458  def _spool_import_to_float
 28471  def _spool_import_cell_text
 28481  def _spool_import_parse
 28548  def api_manual_spools_import_preview
 28570  def api_manual_spools_import
 28613  def _consume_filament_slot
 28636  def get_local_ip
 28686  def api_slicers_installed
 28700  def api_slicers_discover
 28734  def api_slicers_discover_decline
 28742  def pwa_manifest
 28777  def api_network_info
 28787  def api_ping
 28815  def get_remote_state
 28820  def _set_remote_state
 28825  def _get_cloudflared_path
 28858  def start_remote_access
 28961  def restart_remote_access
 28967  def _kill_orphan_cloudflared
 28990  def stop_remote_access
 29010  def api_qrcode
 29080  def api_remote_access
 29090  def api_remote_access_toggle
 29112  def _remote_start_kwargs
 29120  def _normalize_custom_remote_url
 29148  def api_remote_access_custom
 29170  def api_remote_access_disable_custom
 29187  def api_remote_access_configure
 29215  def api_remote_access_disable_fixed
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
| `interface/index.html` | 5919 |
| `interface/loginlog.js` | 38 |
| `interface/management.js` | 371 |
| `interface/paged.js` | 217 |
| `interface/planning.js` | 248 |
| `interface/script.js` | 29461 |
| `interface/style.css` | 11170 |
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
  4211  modal-feedback
  4283  modal-about
  4351  modal-trash
  4375  modal-journal
  4400  modal-shortcuts
  4440  modal-source-types
  4469  modal-rename-source
  4493  modal-filters
  4637  modal-tag-manager
  4687  modal-bulk-tag
  4717  modal-download
  4928  modal-add-remote-instance
  4963  modal-add-printer
  5233  modal-already-printed
  5266  modal-file-actions
  5387  modal-file-metadata
  5397  modal-print-photos
  5429  modal-photo-source
  5452  modal-share-file
  5489  modal-move-file
  5518  modal-delete-file
  5536  modal-rename-file
  5558  modal-split-plates
  5596  modal-duplicates
  5631  modal-qrcode-remote
  5684  modal-qrcode-apk
  5730  modal-whats-new
  5761  modal-bulk-rename
  5832  modal-repair-diff
  5897  modal-bp-picker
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
 10594  _slicerSpoolRenderOptions
 10603  window.filterSlicerSpools
 10606  _loadSlicerSpoolBox
 10639  window.onSlicerSpoolChange
 10666  recenterViewerCamera
 10675  disposeViewer3D
 10735  _sourceUnavailableReason
 10753  showSourceUnavailablePopup
 10776  open3DViewer
 10793  sendViewerFileToSlicer
 10801  updatePlateNavUI
 10818  goToPlate
 10826  close3DViewer
 10851  makeAxisLabelSprite
 10873  buildAxisGizmo
 10897  _getViewerOrientationMatrix
 10909  setViewerOrientation
 10939  computeOverhangVertexColors
 10982  _scoreMeshOrientation
 11032  computeOrientationSuggestions
 11064  suggestBestOrientation
 11101  _explainOrientationSuggestion
 11127  _applySuggestedOrientation
 11138  toggleOverhangView
 11150  _viewerLiftRGB
 11157  _viewerLiftColorArray
 11168  _syncViewerColorAttr
 11176  _createViewerRenderer
 11196  load3DModel
 11373  loadSlicerSettings
 11413  _profileTypeMeta
 11421  loadSlicerProfiles
 11436  showSlicerAutoImportPopup
 11482  filterSlicerProfiles
 11487  filterSlicerProfilesByType
 11492  _populatePrinterSelects
 11518  _populateMaterialSelects
 11553  renderSlicerProfiles
 11626  reassignSlicerProfilePrinter
 11640  confirmSlicerProfileMatch
 11644  reassignSlicerProfileType
 11659  importSlicerProfiles
 11684  _confirmSlicerImportWithoutPrinters
 11697  window.openSlicerProfileFilePicker
 11705  window.openSlicerImportAssignModal
 11729  confirmSlicerImportAssign
 11779  autoDetectSlicerProfiles
 11808  importSlicerProfileJson
 11836  saveSlicerProfilesWatchDir
 11870  refreshSlicerProfiles
 11894  deleteSlicerProfile
 11913  _t3
 11921  requestProfileRecommendation
 11959  _fmtDurationSec
 11967  renderProfileSuggestions
 12006  _useSuggestedProfile
 12025  _refineSuggestionTime
 12060  renderProfileRecommendation
 12090  openNestingModal
 12103  runNesting
 12136  renderNestingPreview
 12172  requestBatchProfileRecommendation
 12211  sendNestedPlateToSlicer
 12218  _hexToRgb
 12222  _shadeColor
 12229  applyCustomAccent
 12236  clearCustomAccent
 12242  _getPaletteId
 12247  _getCustomColors
 12255  _saveCustomColors
 12261  applyCustomColors
 12266  _syncThemeColorMeta
 12272  applyPalette
 12279  _rgb2hsl
 12290  _hsl2hex
 12296  _paletteFromPixels
 12321  _buildPalette
 12339  _getMatchedPalette
 12346  _isMatchedActive
 12351  _applyMatchedPalette
 12358  _syncMatchedCard
 12369  _matchColorsToBackground
 12392  _cssColorToHex
 12402  _currentBgUrl
 12408  _getBgOpts
 12416  _bgFocusX
 12426  applyBackgroundImage
 12449  _downscaleImageToDataUrl
 12465  setBackgroundImageFromFile
 12479  resetBackgroundImage
 12483  removeBackgroundImage
 12488  refreshBackgroundControls
 12500  _wireBackgroundControls
 12525  buildThemeEditor
 12649  refreshThemeEditor
 12667  applyTheme
 12677  applyFabricant
 12680  initSettings
 12764  _accordIsPopup
 12767  _accordPopupKey
 12768  _accordClosePopup
 12778  _accordOpenPopup
 12791  toggleAccord
 12818  normalizeSpoolmanUrl
 12833  saveSpoolmanUrl
 12859  loadSpoolmanSettings
 12883  deleteSpoolmanUrl
 12907  loadOllamaSettings
 12935  applyAiEnabledUI
 12965  applyOrientationSuggestAiState
 12974  applyProfileRecommendAiState
 12986  applySosprintAiState
 12999  toggleAiEnabled
 13018  applyAutoScanUI
 13026  toggleAutoScanEnabled
 13045  saveAutoScanInterval
 13068  loadAutoScanSettings
 13082  loadThumbColorSetting
 13093  loadThumbPerfSetting
 13103  window.applyThumbPerf
 13116  _syncSplashTheme
 13134  _thumbIsManual
 13135  _syncThumbColorControls
 13143  window.setThumbManual
 13155  _followThumbColor
 13167  resetThumbColor
 13174  applyThumbColor
 13207  loadManualInventorySettings
 13219  toggleManualInventoryEnabled
 13245  applyLaunchAtStartupUI
 13254  toggleLaunchAtStartup
 13280  toggleLaunchMinimized
 13302  loadStartupSettings
 13332  formatCost
 13338  applyCurrencySymbols
 13344  _sourceLabelFor
 13351  renderSpoolsList
 13382  loadCostSpoolsFromInventory
 13416  updateSpoolPrice
 13423  setDefaultSpool
 13430  applyCommercialFlag
 13443  window.onCommercialToggle
 13453  onSettingsPrinterPowerSelectChange
 13463  loadPrintCostSettings
 13499  savePrintCostSettings
 13565  _renderQuoteLogoPreview
 13588  _fillQuoteSettingsForm
 13604  onQuoteLogoSelected
 13633  removeQuoteLogo
 13639  window.fillQuoteTermsDefault
 13641  saveQuoteSettings
 13682  toggleOllamaGuide
 13689  copyOllamaCmd
 13700  copyOllamaGuideCmd
 13706  ollamaErrorMessage
 13720  _aiProviderInfo
 13724  loadAiProviderSettings
 13735  refreshAiProviderUI
 13767  onAiProviderChange
 13797  saveAiProviderKey
 13818  deleteAiProviderKey
 13832  saveAiProviderModel
 13845  _aiCloudStatus
 13855  listAiProviderModels
 13875  testAiProvider
 13899  testOllamaConnection
 13949  recommendOllamaModel
 14015  saveOllamaSettings
 14031  ollamaAutoTag
 14092  ollamaAddSuggestedTag
 14137  mergeSosprintHypotheses
 14147  getSosprintFormValues
 14158  _sosprintSettingsMode
 14163  _sosprintProfileState
 14167  updateSosprintSettingsVisibility
 14181  getSosprintPrintSettings
 14206  loadSosprintProfiles
 14230  onSosprintProfileChange
 14246  onSosprintProfileStateChange
 14250  setSosprintPrintSettings
 14282  setSosprintPhoto
 14308  clearSosprintPhoto
 14380  runSosprintDiagnosis
 14525  renderSosprintSuspects
 14554  renderSosprintQuestionStep
 14582  resetSosprintInvestigation
 14592  resetSosprintResolveBox
 14718  loadSosprintHistory
 14767  resumeSosprintConversation
 14831  deleteSosprintConversation
 15035  getSpoolmanUrl
 15046  loadSpoolmanPage
 15114  loadSpoolmanServer
 15150  loadManualSpoolInventory
 15184  _manualSpoolFilterValue
 15192  _manualSpoolFilterState
 15201  _populateManualSpoolFilterOptions
 15221  _applyManualSpoolFiltersAndSort
 15245  _bindManualSpoolFilterListeners
 15271  renderManualSpoolGrid
 15279  _renderManualSpoolCards
 15357  openSpoolInventoryModal
 15440  saveSpoolInventoryEntry
 15475  openSpoolImportModal
 15508  previewSpoolImport
 15544  confirmSpoolImport
 15566  toggleArchiveManualSpool
 15579  deleteManualSpoolFromInventory
 15594  _tf
 15600  applyRoleUI
 15620  _extrasGetPrinters
 15629  _extrasPrinterOptions
 15634  _extrasNumInput
 15638  _initSpoolDetailExtras
 15654  _extrasFmtDate
 15658  _loadSpoolDrying
 15669  _dryPost
 15683  _renderSpoolDrying
 15756  _calibSummary
 15768  _loadSpoolCalib
 15781  _renderSpoolCalib
 15841  _loadSlicerCalibBox
 15870  _partCatLabel
 15875  openPartsModal
 15905  loadParts
 15953  _partsShowForm
 15988  _maintenancePartOptions
 15997  _maintenancePartOptionsHtml
 16003  _refreshMaintenancePartSelect
 16009  _handleMaintenanceResetPart
 16019  checkPartsLowAlerts
 16033  checkDryingDueAlerts
 16048  checkStellioExtrasAlerts
 16055  loadGuests
 16093  createGuest
 16111  _prePrintWarningHtml
 16136  _pushShowProviderFields
 16141  loadPushSettings
 16156  _collectPushSettings
 16166  savePushSettings
 16174  testPush
 16184  _collectMqttSettings
 16200  loadMqttSettings
 16220  refreshMqttStatus
 16232  saveMqttSettings
 16240  testMqtt
 16258  _reportFmtGrams
 16259  _reportFmtHours
 16260  _reportDelta
 16272  _reportTitle
 16276  _reportLoadFreq
 16279  _reportSaveFreq
 16281  _reportIso
 16282  _reportParseIso
 16284  _reportModel
 16310  _reportPeriodLabel
 16326  openMonthlyReport
 16376  _reportShift
 16388  loadReport
 16425  exportReportCsv
 16438  exportReport
 16476  _loadSpoolReport
 16512  loadModelUpdates
 16532  _renderModelUpdates
 16584  autoCheckModelUpdates
 16600  _detailFromSpoolman
 16625  _detailFromManual
 16644  _detailFromTigerTag
 16666  _typicalTempsFor
 16671  showSpoolDetailPopup
 16781  renderSpoolmanGrid
 16834  updateAccountBadge
 16850  showAccountKeyConfigured
 16856  showAccountKeyInput
 16877  saveAccountKey
 16902  nexprintBrowserLogin
 16948  platformBrowserLogin
 16998  makerWorldStep1
 17028  makerWorldStep2
 17050  makerWorldReset
 17060  makerWorldShowLogin
 17068  makerWorldOnConnected
 17085  makerWorldDisconnect
 17101  tigerTagAutoDetectStudio
 17127  tigerTagPasswordLogin
 17156  loadTigerTagStudioDir
 17165  saveTigerTagStudioDir
 17196  tigerTagOnConnected
 17208  tigerTagShowLogin
 17216  tigerTagDisconnect
 17233  loadTigerTagSpools
 17252  startTigerTagAutoRefresh
 17265  renderTigerTagGrid
 17312  loadAccountBadges
 17359  setupNavDragAndDrop
 17396  getNavOrderFromList
 17399  applyNavOrderToSidebar
 17407  applyNavOrderToList
 17415  onNavOrderChanged
 17429  loadNavOrder
 17452  setupEventListeners
 17512  loadSecurityQuestionFor
 17593  showRecoveryCodeModal
 17653  updateHeaderVisibilityForPage
 17690  resetGlobalSearch
 17755  openMobileSidebar
 17760  closeMobileSidebar
 17765  toggleMobileSidebar
 17795  setPluginUpdatesBadge
 17807  refreshPluginUpdatesBadge
 17824  applyLibraryView
 17884  _uploadDroppedFiles
 17921  window.__stellioHandleDroppedPaths
 18075  handleFilePicker
 18110  rebuildFilteredFiles
 18141  _photoErr
 18152  _photoResize
 18160  _photoRefreshIndex
 18182  window._photoIndexCtl
 18187  window.openPhotoSearch
 18248  cancelSemanticSearch
 18270  isSemanticQuery
 18278  setSearchMode
 18303  runSemanticSearch
 18380  handleSearchInput
 18429  clearSearchInput
 18441  getRecentSearches
 18449  saveRecentSearch
 18458  removeRecentSearch
 18463  clearRecentSearches
 18467  renderRecentSearchesDropdown
 18505  setupRecentSearches
 18534  openMobileSearch
 18539  closeMobileSearch
 18547  toggleNavItem
 18638  _openInPcSlicer
 18660  _confirmSendToSlicer
 18821  window.selectFolderFiles
 18838  updateFolderSelectionBar
 18859  window.sendFolderSelectionToSlicer
 18869  window.clearFolderSelection
 18880  window.testFolderFiles
 18881  window.testBatchSend
 18882  window.testBatchPreview
 18900  loadRepairFiles
 18921  _repairCountLabel
 18925  updateRepairHero
 18942  renderRepairFiles
 18960  scanUnanalyzedFiles
 19010  updateRepairBadge
 19018  showRepairDiff
 19063  window.repairFile
 19108  window.repairAndRegenThumb
 19157  loadConverterFiles
 19172  getConverterFilteredList
 19187  renderConverterFiles
 19219  window.toggleConverterFileSelection
 19227  updateConverterActionState
 19249  window.convertSingleFile
 19632  checkPrinterCompatibility
 19668  displayCompatibilityIndicator
 19718  window.addPrinter
 19812  window.loadBambuddyPrinters
 19833  window.editPrinter
 19900  window.loadStats
 20019  _getRatingReasonLabels
 20031  _renderHistoryCostBadge
 20045  toggleCostEditor
 20068  saveHistoryCost
 20104  _renderHistoryRatingBlock
 20127  _resetHistoryRating
 20142  toggleFailureReasonPicker
 20156  _onFailureReasonChange
 20169  confirmFailureRating
 20179  rateHistoryEntry
 20201  _populateHistoryPlatformFilter
 20214  window.applyHistoryFilters
 20218  window.resetHistoryFilters
 20230  _historyFilterParams
 20243  _historyWeekLabel
 20254  _renderHistoryPager
 20267  window.historyGoToWeek
 20273  window.loadHistory
 20388  _refreshHistoryDay
 20397  _historyTraceChip
 20405  _historyTraceButton
 20413  window.toggleHistoryDay
 20421  _checkHistoryFileExists
 20431  window.viewHistoryFile
 20439  window.reprintHistoryFile
 20448  loadDownloadHistory
 20494  window.goToFileInLibrary
 20554  window.clearDownloadHistory
 20566  window.deleteHistoryEntry
 20580  window.clearAllHistory
 20597  loadPrinters
 20608  formatDuration
 20618  renderPrinters
 20672  _setupPrinterCardCameras
 20690  _startPrinterCardCamera
 20707  _stopPrinterCardCamera
 20720  _isResin
 20721  _printerOfflineLogoHtml
 20727  _setPrinterCardOffline
 20748  stopAllPrinterCardCameras
 20754  _costElecLabel
 20756  getPrinterIcon
 20764  _renderSpoolChips
 20791  _miniWidgetSuppressed
 20795  _applyMiniWidgetVisibility
 20807  _updateMiniPrinterWidget
 20834  window.dismissMiniPrinterWidget
 20840  window._openMiniWidgetTarget
 20850  _normalizePrintJobName
 20860  _findLibraryFileForPrintJob
 20875  _printJobThumbError
 20881  _updatePrinterCardJob
 20912  initAccountCardsCollapsible
 20941  refreshAllPrinters
 21028  _checkMaintenanceBadge
 21051  openMaintenanceModal
 21200  renderMaintenanceBrandRecommendations
 21223  onMaintenanceBrandChange
 21239  quickAddRecommendedTask
 21256  loadMaintenanceTasks
 21284  renderMaintenanceTasks
 21327  toggleEditMaintenanceTask
 21351  saveMaintenanceTaskEdit
 21375  addMaintenanceTask
 21399  resetMaintenanceTask
 21413  deleteMaintenanceTask
 21427  addManualHours
 21449  startMaintenanceDueChecker
 21455  checkMaintenanceDueGlobal
 21472  showMaintenanceAlertPopup
 21496  checkLowStockOnStartup
 21508  showLowStockToast
 21544  showLowStockListPopup
 21578  _openShopUrl
 21582  showLowStockShopPopup
 21720  openPrinterMonitor
 21744  initMonitorUI
 21806  fetchAndUpdateMonitor
 21813  updateMonitorUI
 21888  _formatPrinterFinishedAt
 21901  loadPrinterCamera
 21935  closePrinterMonitor
 21949  renderTempRow
 21958  refreshPrinterStatus
 21963  deletePrinter
 21981  window.openAddPrinterModal
 21998  _printerTypeLabel
 22003  window.discoverPrinters
 22043  window.applyDiscoveredPrinter
 22069  window.togglePrinterFields
 22118  window.manualCheckUpdate
 22444  window.showQuitConfirmation
 22491  loadAppVersion
 22517  onDiagnosticAccordToggle
 22532  refreshDebugSessionStatus
 22546  enableDebugSessionAndRestart
 22574  startDiagnosticConsolePoll
 22584  stopDiagnosticConsolePoll
 22590  pollDiagnosticConsole
 22625  _journalFolder
 22631  openJournalModal
 22637  loadJournal
 22668  undoJournalEntry
 22680  _loadDashboardHealth
 22701  openHealthAlertsPopup
 22735  _trashKindLabel
 22739  _trashLeft
 22745  _trashSub
 22754  _fetchTrashItems
 22763  _updateTrashBadge
 22769  refreshTrashBadge
 22775  showTrashedToast
 22790  _loadDashboardTrash
 22810  _trashRefreshViews
 22819  restoreTrashItem
 22835  window.restoreTrashBatch
 22837  purgeTrashItem
 22850  emptyTrash
 22863  saveTrashRetention
 22871  openTrashModal
 22877  loadTrashModal
 22906  _loadDashboardChangelog
 22927  _healthDuration
 22932  _healthRows
 22954  refreshDiagnosticHealth
 22975  copyDiagnosticHealth
 22993  cancelIntegrityCheck
 22999  cancelThumbQueue
 23011  clearDiagnosticConsole
 23017  exportDiagnosticLogs
 24933  _applyCostSpoolSelection
 24945  _applyCostPrinterSelection
 25838  _isHiddenPlatePath
 25842  projectFileThumb
 25853  window.openProjectFile3D
 25868  window.openProjectFileInSlicer
 25874  refreshProjectsViews
 25883  _pickerShowError
 25889  _pickerClearError
 25901  renderProjectsGrid
 25937  window.setProjectsFilter
 25944  loadProjects
 25964  renderProjectCard
 25998  window.openProjectFormModal
 26042  window.saveProjectForm
 26080  window.deleteProjectConfirm
 26094  window.openProjectDetailModal
 26118  _gcodeItemHtml
 26148  window.openProjectGcodeInSlicer
 26161  window.downloadProjectGcode
 26187  _projectGcodeSectionHtml
 26200  window.uploadProjectGcodes
 26221  window.openFileGcodesModal
 26243  _renderFileGcodes
 26261  window.uploadFileGcodes
 26282  window.deleteFileGcode
 26292  window.saveProjectGcodeNotes
 26300  window.deleteProjectGcode
 26309  refreshProjectDetail
 26363  _scheduleProjectDetailRefresh
 26392  window.updateProjectFileQty
 26412  window.setProjectFileNeeded
 26427  window.removeProjectFile
 26441  window.openProjectFilePicker
 26448  window.openAddToProjectModal
 26527  window.openProjectFormForFile
 26534  window.confirmAddFileToProjects
 26554  window.confirmAddFilesToProject
 26575  window.openSelectionProjectModal
 26608  window.selectionOpenNewProject
 26615  window.selectionOpenExistingProjectList
 26644  window.confirmSendSelectionToProjects
 26666  _detectMobileBrowserContext
 26681  _renderPwaBrowserHint
 26713  window.openRemoteQRModal
 26719  window.openApkQRModal
 26741  window.copyApkDownloadUrl
 26752  window.setQrFormat
 26764  _loadQrCode
 26797  window.toggleRemoteAccessEnabled
 26824  window.loadRemoteAccess
 26903  window.saveFixedRemoteAccess
 26935  window.disableFixedRemoteAccess
 26956  window.saveCustomRemoteAccess
 26989  window.disableCustomRemoteAccess
 27010  window.copyRemoteUrl
 27153  suggestBedSize
 27163  applyBedSizeSuggestion
 27190  _reportRoundRect
 27194  _reportFit
 27200  _reportLoadImage
 27208  _renderPrintReportCanvas
 27300  window.openPrintReport
 27360  _workshopStatusInfo
 27367  _workshopTileHtml
 27394  _workshopRefresh
 27416  _workshopTick
 27420  _workshopKeepAwake
 27423  window.openWorkshopMode
 27480  window.onPrinterMeterKindChange
 27493  _collectMeterConfig
 27506  _fillMeterFields
 27519  window.testPrinterMeter
 27550  _refreshMeters
 27567  _startMeterPolling
 27572  window.openEnergyModal
 27592  _renderEnergy
 27625  window.deleteEnergySession
 27634  _fmtBytes
 27635  window.openTimelapseModal
 27655  _renderTimelapseList
 27690  window.saveTimelapseInterval
 27698  window.deleteTimelapse
 27706  loadTimelapsesPage
 27735  window.openStatusLinksModal
 27804  _acctCollapsedState
 27805  _acctSaveCollapsed
 27806  _acctResetOpen
 27808  refreshAcctModelsNav
 27835  _acctDate
 27841  _acctCard
 27869  loadAcctModels
 27915  _acctDestPopup
 27992  _acctDownloadUrls
 28052  runAcctDiagnostic
 28076  loadPrintablesAccount
 28088  savePrintablesAccount
 28101  disconnectPrintables
 28111  exportSpoolTag
 28124  _ofdLoadStatus
 28148  _ofdSearch
 28174  _ofdAdd
 28189  _ofdRefresh
 28201  _ofdImportFile
 28216  _optPick
 28235  _optImport
 28250  _ofdTab
 28261  openFilamentCatalogModal
 28437  _fetchPrintedFiles
 28443  _printedBaseName
 28444  _printedBadges
 28451  _printedWhen
 28456  removePrintedFile
 28472  loadPrintedPage
 28479  renderPrintedPage
 28523  _loadDashboardPrinted
 28614  runMerge3mf
 28690  _refreshLicenseBadge
 28704  _initLicenseBadge
 28780  _getUsageProfile
 28781  applyUsageProfile
 28965  window.StellioServerSlice
 29111  window.StellioExt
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
| `de.json` | 4216 |
| `en.json` | 4216 |
| `es.json` | 4216 |
| `fr.json` | 4216 |
| `it.json` | 4216 |
| `ja.json` | 4216 |
| `pt.json` | 4216 |
| `zh.json` | 4216 |

## 8. Autres dossiers

| Dossier | Contenu | Fichiers |
|---|---|---|
| `tests/` | tests Pytest (API, navigateur avec Playwright) et vérifications du relais en Node (`*.mjs`) | 113 |
| `tools/` | outils de maintenance (génération de cartes, signature de plugins, notes de version, démarrage à blanc) | 446 |
| `sdk/` | SDK Python et JavaScript de l'API publique | 15 |
| `browser-extension/` | extension « Envoyer vers Stellio » (Chrome, Edge, Firefox) | 9 |
| `relay/` | relais Cloudflare Worker des signalements (issues GitHub) et nettoyage des pièces jointes | 5 |
| `apk-src/` | application Android compagnon (Java) | 22 |
| `packaging/` | lanceur et fichiers de construction des installateurs | 3 |
| `docs/` | documentation (architecture, sécurité, API, plugins, confidentialité, traductions du README) | 266 |
| `.github/` | workflows de construction, de signature et de publication | 11 |

Tests : 104 fichiers `tests/test_*.py`. Instantané des routes : `docs/routes.json` (`python tests/route_contract.py --update` après un ajout de route).
