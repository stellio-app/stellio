# CODEMAP — Stellio v1.3.7

Carte de navigation du code, **générée** par `tools/gen_codemap.py` (numéros de ligne exacts pour cette version). Ne pas la modifier à la main : relancer le script. L'ancienne carte rédigée à la main (jusqu'à la 1.0.7, numéros de ligne périmés) est conservée dans `docs/CODEMAP-historique.md`.

## 1. Vue d'ensemble

| Élément | Fichier | Lignes |
|---|---|---|
| Serveur Flask (routes, base SQLite, services) | `main.py` | 30277 |
| Interface (une seule page) | `interface/index.html` | 5978 |
| Logique de l'interface | `interface/script.js` | 29917 |
| Styles | `interface/style.css` | 11285 |

- Version : `CURRENT_VERSION = "1.3.7"` (`main.py` l.21674).
- Pas de framework front : les pages sont des `<div class="page" id="page-*">` affichées/masquées, les fenêtres ont l'id `modal-*`.
- Toutes les chaînes de l'interface passent par l'i18n (`languages/*.json`, `data-i18n` / `I18N.t`).

## 2. `main.py` — routes

| Ligne | Méthodes | Chemin | Fonction |
|---|---|---|---|
| 9412 | POST | `/api/files/analyze` | `api_analyze_file` |
| 9504 | GET | `/` | `index` |
| 9504 | GET | `/index.html` | `index` |
| 9509 | GET | `/script.js` | `ui_script` |
| 9514 | GET | `/paged.js` | `ui_paged_script` |
| 9519 | GET | `/v113.js` | `ui_v113_script` |
| 9525 | GET | `/planning.js` | `ui_planning_script` |
| 9532 | GET | `/suite.js` | `suite_js` |
| 9537 | GET | `/assistant.js` | `ui_assistant_script` |
| 9542 | GET | `/api_tokens.js` | `ui_api_tokens_script` |
| 9547 | GET | `/loginlog.js` | `ui_loginlog_script` |
| 9552 | GET | `/trace.js` | `ui_trace_script` |
| 9556 | GET | `/management.js` | `ui_management_script` |
| 9560 | GET | `/filament_tags.js` | `ui_filament_tags_script` |
| 9565 | GET | `/style.css` | `ui_style` |
| 9570 | GET | `/sw.js` | `ui_service_worker` |
| 9630 | GET | `/api/auth/first-launch` | `api_first_launch` |
| 9686 | POST | `/api/auth/register` | `api_register` |
| 9734 | POST | `/api/auth/login` | `api_login` |
| 9779 | POST | `/api/auth/logout` | `api_logout` |
| 9786 | GET | `/api/auth/me` | `api_me` |
| 9793 | GET | `/api/auth/guests` | `api_guests_list` |
| 9808 | POST | `/api/auth/guests` | `api_guests_create` |
| 9832 | PUT | `/api/auth/guests/<int:guest_id>` | `api_guests_update` |
| 9853 | DELETE | `/api/auth/guests/<int:guest_id>` | `api_guests_delete` |
| 9869 | GET | `/api/auth/security-question` | `api_get_security_question` |
| 9887 | POST | `/api/auth/recovery-code/regenerate` | `api_regenerate_recovery_code` |
| 9907 | POST | `/api/auth/reset-with-recovery` | `api_reset_with_recovery` |
| 9954 | GET | `/api/app-config` | `api_app_config` |
| 9964 | GET | `/api/sources` | `api_get_sources` |
| 10043 | GET | `/api/sources/status` | `api_sources_status` |
| 10097 | GET | `/api/sources/suggestions` | `api_source_suggestions` |
| 10149 | POST | `/api/sources` | `api_add_source` |
| 10191 | POST | `/api/sources/drop` | `api_add_sources_from_drop` |
| 10262 | POST | `/api/files/upload-drop` | `api_upload_dropped_files` |
| 10342 | PUT | `/api/sources/<int:source_id>` | `api_update_source` |
| 10395 | DELETE | `/api/sources/<int:source_id>` | `api_delete_source` |
| 10469 | GET | `/api/accounts` | `api_get_accounts` |
| 10487 | GET | `/api/accounts/<platform>` | `api_get_account` |
| 10510 | GET | `/api/accounts/<platform>/key` | `api_get_account_key` |
| 10534 | POST | `/api/accounts/thingiverse/validate` | `validate_thingiverse_account` |
| 10621 | POST | `/api/accounts` | `api_save_account` |
| 10799 | POST | `/api/accounts/nexprint/browser-login` | `api_nexprint_browser_login` |
| 10882 | GET | `/api/accounts/nexprint/browser-login/status` | `api_nexprint_browser_login_status` |
| 11054 | POST | `/api/accounts/<platform>/browser-login` | `api_platform_browser_login` |
| 11161 | GET | `/api/accounts/<platform>/browser-login/status` | `api_platform_browser_login_status` |
| 11170 | POST | `/api/accounts/printables` | `api_save_printables_account` |
| 11194 | DELETE | `/api/accounts/<platform>` | `api_delete_account` |
| 11268 | GET | `/api/file/mesh` | `api_file_mesh` |
| 11407 | GET | `/api/file/plate-count` | `api_file_plate_count` |
| 11644 | POST | `/api/files/split-plates` | `api_split_plates` |
| 11723 | GET | `/api/files/split-plates/<job_id>` | `api_split_plates_status` |
| 11734 | POST | `/api/files/split-plates/<job_id>/cancel` | `api_split_plates_cancel` |
| 11892 | POST | `/api/ui/activity` | `api_ui_activity` |
| 11901 | GET | `/api/thumb` | `api_get_thumb` |
| 12076 | GET | `/api/thumb/failures` | `api_thumb_failures` |
| 12088 | POST | `/api/thumb/check` | `api_check_thumb` |
| 12231 | GET | `/api/journal` | `api_journal_list` |
| 12261 | POST | `/api/journal/undo` | `api_journal_undo` |
| 12304 | POST | `/api/thumb/cancel` | `api_thumb_cancel` |
| 12330 | GET | `/api/thumb/progress` | `api_thumb_progress` |
| 12369 | POST | `/api/thumb/pause` | `api_thumb_pause` |
| 12380 | GET | `/api/thumb/summary` | `api_thumb_summary` |
| 12390 | POST | `/api/thumb/generate-now` | `api_generate_thumb_now` |
| 12429 | POST | `/api/thumb/regen-batch` | `api_regen_thumb_batch` |
| 12470 | POST | `/api/analysis/run` | `api_analysis_run` |
| 12478 | POST | `/api/files/analyze-now` | `api_analyze_now` |
| 12490 | GET | `/api/tags` | `api_get_tags` |
| 12502 | POST | `/api/tags` | `api_create_tag` |
| 12526 | PUT | `/api/tags/<int:tag_id>` | `api_update_tag` |
| 12551 | DELETE | `/api/tags/<int:tag_id>` | `api_delete_tag` |
| 12569 | POST | `/api/tags/restore` | `api_restore_tag` |
| 12594 | POST | `/api/files/tags` | `api_assign_tags` |
| 12622 | POST | `/api/files/tags/bulk-add` | `api_assign_tags_bulk_add` |
| 13373 | GET | `/api/files/print-columns` | `api_file_print_columns` |
| 13494 | GET | `/api/files/summary` | `api_files_summary` |
| 13523 | POST | `/api/files/lookup` | `api_files_lookup` |
| 13555 | GET | `/api/files` | `api_get_files` |
| 13758 | GET | `/api/files/changes` | `api_check_changes` |
| 13798 | POST | `/api/files/invalidate-cache` | `api_invalidate_cache_route` |
| 13804 | GET | `/api/scan/status` | `api_scan_status` |
| 13810 | GET | `/api/scan/delta` | `scan_delta` |
| 13831 | POST | `/api/files/share` | `api_create_share_link` |
| 13867 | GET | `/api/slicer-fetch/<token>/<path:fname>` | `slicer_fetch_file` |
| 13899 | GET | `/share/<token>` | `download_shared_file` |
| 13946 | GET | `/api/peer/handshake` | `api_peer_handshake` |
| 13956 | POST | `/api/peer/receive-file` | `api_peer_receive_file` |
| 14189 | POST | `/api/files/open-with` | `api_open_file_with` |
| 14228 | GET | `/api/files/exists` | `api_file_exists` |
| 14286 | POST | `/api/files/restore-batch` | `api_restore_trash_batch` |
| 14367 | POST | `/api/files/rename` | `api_rename_file` |
| 14436 | GET | `/api/files/duplicates` | `api_find_duplicates` |
| 14550 | GET | `/api/files/duplicates/similar` | `api_find_similar_duplicates` |
| 14647 | GET | `/api/stats` | `api_get_stats` |
| 14789 | GET | `/api/print-history` | `api_get_print_history` |
| 14894 | DELETE | `/api/print-history/<int:entry_id>` | `api_delete_print_history` |
| 14912 | DELETE | `/api/print-history/clear` | `api_clear_print_history` |
| 14952 | POST | `/api/print-history/manual` | `api_manual_print_history` |
| 15052 | GET | `/api/printed-files` | `api_printed_files` |
| 15076 | DELETE | `/api/print-history/by-file` | `api_print_history_delete_by_file` |
| 15141 | POST | `/api/print-history/sent` | `api_print_history_mark_sent` |
| 15170 | GET | `/api/print-history/by-file` | `api_print_history_by_file` |
| 15202 | POST | `/api/print-history/<int:entry_id>/rate` | `api_rate_print_history` |
| 15243 | POST | `/api/print-history/<int:entry_id>/cost` | `api_set_print_history_cost` |
| 15287 | GET | `/api/print-photos` | `api_get_print_photos` |
| 15317 | POST | `/api/print-photos` | `api_add_print_photo` |
| 15369 | GET | `/api/print-photos/<int:photo_id>/image` | `api_get_print_photo_image` |
| 15388 | PATCH | `/api/print-photos/<int:photo_id>` | `api_update_print_photo` |
| 15406 | DELETE | `/api/print-photos/<int:photo_id>` | `api_delete_print_photo` |
| 15427 | POST | `/api/browse-folder` | `api_browse_folder` |
| 15449 | POST | `/api/files/move` | `api_move_file` |
| 15543 | POST | `/api/files/decompress` | `api_decompress_archive` |
| 15608 | POST | `/api/archive/extract-entry` | `api_archive_extract_entry` |
| 15647 | POST | `/api/files/cleanup-archive` | `api_cleanup_archive` |
| 16601 | POST | `/api/slicer/pre-slice-estimate` | `api_request_slice_estimate` |
| 16646 | GET | `/api/slicer/pre-slice-estimate` | `api_get_slice_estimate` |
| 16893 | GET | `/api/slicer/process-profiles` | `api_slicer_process_profiles` |
| 16926 | POST | `/api/slicer/send` | `api_send_to_slicer` |
| 17124 | POST | `/api/slicer/send-batch` | `api_slicer_send_batch` |
| 17231 | POST | `/api/picker/folder` | `api_pick_folder` |
| 17251 | POST | `/api/picker/file` | `api_pick_file` |
| 17276 | POST | `/api/test-connection` | `api_test_connection` |
| 17372 | POST | `/api/download/create-folder` | `api_create_download_folder` |
| 17534 | GET | `/api/download/progress/<int:download_id>` | `api_download_progress` |
| 17549 | POST | `/api/download/cancel/<int:download_id>` | `api_download_cancel` |
| 18089 | POST | `/api/accounts/makerworld/login` | `makerworld_login_step1` |
| 18122 | POST | `/api/accounts/makerworld/verify` | `makerworld_login_step2` |
| 18151 | DELETE | `/api/accounts/makerworld/disconnect` | `makerworld_disconnect` |
| 18685 | POST | `/api/download/preview` | `api_download_preview` |
| 18730 | POST | `/api/download` | `api_download_file` |
| 19482 | GET | `/api/download-history` | `api_get_download_history` |
| 19501 | DELETE | `/api/download-history/clear` | `api_clear_download_history` |
| 19517 | GET | `/api/file/data` | `api_get_file_data` |
| 19573 | GET | `/api/model-notes` | `api_model_notes_get` |
| 19588 | PUT | `/api/model-notes` | `api_model_notes_put` |
| 19613 | GET | `/api/favorites` | `api_get_favorites` |
| 19633 | POST | `/api/favorites` | `api_toggle_favorite` |
| 19671 | GET | `/api/print-queue` | `api_get_print_queue` |
| 19689 | POST | `/api/print-queue` | `api_add_to_print_queue` |
| 19724 | DELETE | `/api/print-queue` | `api_remove_from_print_queue` |
| 19747 | POST | `/api/print-queue/reorder` | `api_reorder_print_queue` |
| 19771 | POST | `/api/presence/heartbeat` | `api_presence_heartbeat` |
| 19797 | GET | `/api/presence/active` | `api_presence_active` |
| 19825 | GET | `/api/notifications` | `api_get_notifications` |
| 20053 | POST | `/api/notifications` | `api_create_notification` |
| 20095 | POST | `/api/notifications/<int:notif_id>/read` | `api_mark_notification_read` |
| 20161 | GET | `/api/notifications/all` | `api_notifications_all` |
| 20194 | POST | `/api/notifications/clear-read` | `api_notifications_clear_read` |
| 20206 | POST | `/api/notifications/read-all` | `api_mark_all_notifications_read` |
| 20225 | DELETE | `/api/notifications/<int:notif_id>` | `api_delete_notification` |
| 20254 | GET | `/api/projects` | `api_get_projects` |
| 20296 | POST | `/api/projects` | `api_create_project` |
| 20329 | GET | `/api/projects/<int:project_id>` | `api_get_project` |
| 20375 | PUT | `/api/projects/<int:project_id>` | `api_update_project` |
| 20406 | DELETE | `/api/projects/<int:project_id>` | `api_delete_project` |
| 20442 | POST | `/api/projects/restore` | `api_restore_project` |
| 20475 | POST | `/api/projects/<int:project_id>/files` | `api_add_project_files` |
| 20509 | PUT | `/api/projects/<int:project_id>/files` | `api_update_project_file` |
| 21095 | GET | `/api/feedback/config` | `api_feedback_config` |
| 21106 | GET | `/api/system/modules` | `api_system_modules` |
| 21393 | GET | `/api/diagnostic/health` | `api_diagnostic_health` |
| 21405 | GET | `/api/logs/export` | `api_export_logs` |
| 21417 | POST | `/api/logs/export-native` | `api_export_logs_native` |
| 21450 | GET | `/api/logs/tail` | `api_logs_tail` |
| 21490 | GET | `/api/debug/session` | `api_debug_session_status` |
| 21496 | POST | `/api/debug/enable` | `api_debug_session_enable` |
| 21509 | GET | `/api/settings` | `api_get_settings` |
| 21544 | POST | `/api/settings/undo` | `api_undo_settings` |
| 21558 | POST | `/api/settings` | `api_save_settings` |
| 21698 | GET | `/api/suggestions` | `api_get_suggestions` |
| 21759 | GET | `/api/onboarding/status` | `api_onboarding_status` |
| 21793 | POST | `/api/onboarding/dismiss` | `api_onboarding_dismiss` |
| 21806 | GET | `/api/changelog/latest` | `api_changelog_latest` |
| 21832 | GET | `/api/changelog/recent` | `api_changelog_recent` |
| 21853 | POST | `/api/changelog/seen` | `api_changelog_seen` |
| 22529 | GET | `/api/update/check` | `api_check_update` |
| 22553 | GET | `/api/update/version` | `api_get_version` |
| 22562 | POST | `/api/update/download` | `api_download_update` |
| 22587 | POST | `/api/update/install` | `api_install_update` |
| 22603 | GET | `/api/update/last-failure` | `api_update_last_failure` |
| 22612 | POST | `/api/update/last-failure/dismiss` | `api_update_last_failure_dismiss` |
| 22619 | GET | `/api/printers` | `api_get_printers` |
| 22659 | POST | `/api/printers` | `api_add_printer` |
| 22721 | GET | `/api/printers/discover` | `api_discover_printers` |
| 22784 | GET | `/api/printers/<int:pid>/job-thumb` | `api_printer_job_thumb` |
| 22812 | GET | `/api/printers/<int:pid>/status` | `api_printer_status` |
| 22867 | POST | `/api/printers/<int:pid>/upload` | `api_printer_upload` |
| 22898 | PUT | `/api/printers/<int:pid>/brand` | `api_printer_set_brand` |
| 22922 | PUT | `/api/printers/<int:pid>/power` | `api_printer_set_power` |
| 22951 | GET | `/api/printers/<int:pid>/camera/stream` | `api_printer_camera_stream` |
| 22996 | PUT | `/api/printers/<int:pid>` | `api_edit_printer` |
| 23083 | DELETE | `/api/printers/<int:pid>` | `api_delete_printer` |
| 23205 | POST | `/api/bambuddy/printers` | `api_bambuddy_printers` |
| 23238 | GET | `/api/printers/<int:pid>/camera/bambuddy` | `api_printer_camera_bambuddy` |
| 23641 | GET | `/api/printers/<int:pid>/camera` | `api_printer_camera` |
| 23709 | GET | `/api/printers/<int:pid>/maintenance` | `api_printer_maintenance_list` |
| 23766 | POST | `/api/printers/<int:pid>/maintenance` | `api_printer_maintenance_create` |
| 23805 | POST | `/api/printers/maintenance/<int:task_id>/reset` | `api_printer_maintenance_reset` |
| 23845 | PUT | `/api/printers/maintenance/<int:task_id>` | `api_printer_maintenance_update` |
| 23884 | DELETE | `/api/printers/maintenance/<int:task_id>` | `api_printer_maintenance_delete` |
| 23902 | POST | `/api/printers/<int:pid>/hours/add` | `api_printer_add_hours` |
| 23928 | GET | `/api/printers/maintenance/due` | `api_printer_maintenance_due` |
| 24113 | POST | `/api/app/quit` | `api_quit_app` |
| 24135 | POST | `/api/app/save-cache` | `api_save_cache` |
| 24224 | POST | `/api/ollama/sos-print/questions` | `api_ollama_sos_print_questions` |
| 24323 | POST | `/api/ollama/sos-print/next-question` | `api_ollama_sos_print_next_question` |
| 24518 | POST | `/api/ollama/sos-print` | `api_ollama_sos_print` |
| 24780 | GET | `/api/sos-print/conversations` | `api_sos_print_conversations_list` |
| 24803 | GET | `/api/sos-print/conversations/<int:conv_id>` | `api_sos_print_conversation_get` |
| 24812 | DELETE | `/api/sos-print/conversations/<int:conv_id>` | `api_sos_print_conversation_delete` |
| 24840 | GET | `/api/sos-print/conversations/photo/<path:filename>` | `api_sos_print_conversation_photo` |
| 24862 | POST | `/api/sos-print/conversations/<int:conv_id>/photo` | `api_sos_print_conversation_add_photo` |
| 24887 | POST | `/api/sos-print/conversations/<int:conv_id>/resolve` | `api_sos_print_conversation_resolve` |
| 24919 | POST | `/api/sos-print/conversations/<int:conv_id>/reopen` | `api_sos_print_conversation_reopen` |
| 24929 | POST | `/api/ollama/semantic-search` | `api_ollama_semantic_search` |
| 25257 | POST | `/api/ollama/recommend-profile` | `api_ollama_recommend_profile` |
| 25508 | POST | `/api/nesting/arrange` | `api_nesting_arrange` |
| 25611 | POST | `/api/ollama/recommend-profile-batch` | `api_ollama_recommend_profile_batch` |
| 25786 | GET | `/api/ai/restock-check` | `api_ai_restock_check` |
| 25974 | GET | `/api/eco/estimate` | `api_eco_estimate` |
| 26140 | POST | `/api/accounts/tigertag/login` | `tigertag_password_login` |
| 26349 | POST | `/api/accounts/tigertag/auto-detect-studio` | `tigertag_auto_detect_studio` |
| 26431 | GET | `/api/filament/spools` | `api_filament_spools` |
| 26565 | GET | `/api/links` | `api_links` |
| 26708 | GET | `/api/filament/buy-links` | `api_filament_buy_links` |
| 26846 | GET | `/api/reports/monthly` | `api_report_monthly` |
| 26865 | GET | `/api/reports/period` | `api_report_period` |
| 26973 | POST | `/api/reports/export` | `api_report_export` |
| 26986 | POST | `/api/reports/export-native` | `api_report_export_native` |
| 27020 | GET | `/api/filament/spool-report` | `api_spool_report` |
| 27340 | POST | `/api/model-updates/check` | `api_model_updates_check` |
| 27354 | GET | `/api/model-updates` | `api_model_updates_list` |
| 27381 | POST | `/api/model-updates/<int:item_id>/dismiss` | `api_model_updates_dismiss` |
| 28007 | GET | `/api/filament/shop-availability` | `api_filament_shop_availability` |
| 28021 | GET | `/api/filament/low-stock` | `api_filament_low_stock` |
| 28185 | GET | `/api/filament/restock` | `api_filament_restock` |
| 28254 | POST | `/api/filament/restock/flag` | `api_filament_restock_flag` |
| 28281 | POST | `/api/filament/restock/snooze` | `api_filament_restock_snooze` |
| 28380 | POST | `/api/files/pre-print-check` | `api_pre_print_check` |
| 28473 | GET | `/api/filament/compatibility` | `api_filament_compatibility` |
| 28555 | GET | `/api/filament/printable-files` | `api_filament_printable_files` |
| 28605 | GET | `/api/filament/printable-now` | `api_filament_printable_now` |
| 28678 | GET | `/api/filament/tigertag` | `api_list_tigertag_spools` |
| 28885 | POST | `/api/filament/manual/import/preview` | `api_manual_spools_import_preview` |
| 28907 | POST | `/api/filament/manual/import` | `api_manual_spools_import` |
| 29023 | GET | `/api/slicers/installed` | `api_slicers_installed` |
| 29037 | GET | `/api/slicers/discover` | `api_slicers_discover` |
| 29071 | POST | `/api/slicers/discover/decline` | `api_slicers_discover_decline` |
| 29079 | GET | `/manifest.json` | `pwa_manifest` |
| 29114 | GET | `/api/network-info` | `api_network_info` |
| 29124 | GET | `/api/ping` | `api_ping` |
| 29347 | GET | `/api/qrcode` | `api_qrcode` |
| 29417 | GET | `/api/remote-access` | `api_remote_access` |
| 29427 | POST | `/api/remote-access/toggle` | `api_remote_access_toggle` |
| 29485 | POST | `/api/remote-access/custom` | `api_remote_access_custom` |
| 29507 | POST | `/api/remote-access/disable-custom` | `api_remote_access_disable_custom` |
| 29524 | POST | `/api/remote-access/configure` | `api_remote_access_configure` |
| 29552 | POST | `/api/remote-access/disable-fixed` | `api_remote_access_disable_fixed` |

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
  2127  def _update_guard_restart
  2157  def _check_required_modules
  2223  def _modules_report_get
  2233  def _modules_report_background
  2248  def formatSize
  2259  def _setup_rar_tool
  2289  def _setup_ffmpeg_tool
  2338  def load_settings
  2348  def save_settings
  2359  def _get_startup_launch_command
  2370  def _get_startup_launch_args
  2381  def _macos_launch_agent_path
  2384  def _linux_autostart_desktop_path
  2387  def _read_startup_registry_command
  2401  def is_startup_enabled
  2409  def is_startup_minimized
  2423  def set_startup_enabled
  2507  def save_cache_on_exit
  2539  def _cleanup_expired_shares
  2551  def _cleanup_slicer_fetch_links
  2558  def _smb_kwargs_for_path
  2582  def encrypt_password
  2593  def _decrypt_v2
  2601  def decrypt_password
  2649  def _is_encrypted_format
  2652  def _is_legacy_encrypted
  2655  def decrypt_account_secret
  2663  def _safe_int
  2671  def migrate_account_passwords_to_random_iv
  2712  def upgrade_legacy_secrets_to_gcm
  2756  def migrate_printer_api_keys
  2778  def get_db
  2787  def _tags_for_paths
  2803  def init_db
  3190  def migrate_print_history
  3234  def migrate_printer_maintenance
  3267  def migrate_stellio_extras
  3384  def migrate_print_photos
  3398  def migrate_manual_filament_spools
  3430  def migrate_users_recovery_code
  3453  def stamp_schema_version
  3519  def _build_bambu_result_from_state
  3587  class BambuPersistentConnection
  3675  def _ensure_bambu_connection
  3695  def _stop_bambu_connection
  3702  def _generate_bambu_mjpeg_stream
  3767  def _generate_bambu_auto_stream
  3778  def _generate_bambu_rtsp_mjpeg_stream
  3832  def _elegoo_sdcp_discover
  3853  def _elegoo_cc2_serial_from_http
  3868  def _elegoo_cc2_deep_merge
  3876  def _elegoo_cc2_register_ok
  3883  def _elegoo_cc2_discover
  3902  def _hosted
  3912  def _safe_quote_pdf_filename
  3921  def _ensure_quote_columns
  3928  def _migrate_legacy_quote_logo
  3934  def _discover_usb_if_loaded
  3939  def _discover_bambu_ssdp
  3986  def _sdcp_is_resin
  3996  def _discover_photon
  4039  def _discover_elegoo_broadcast
  4112  def _discover_flashforge
  4151  def _get_all_lan_prefixes
  4170  def _scan_lan_for_printers
  4257  def _build_elegoo_sdcp_result
  4281  class ElegooSDCPConnection
  4418  def _ensure_elegoo_sdcp_connection
  4438  def _stop_elegoo_sdcp_connection
  4445  def _build_creality_result
  4480  class CrealityConnection
  4565  def _ensure_creality_connection
  4580  def _stop_creality_connection
  4587  def _build_flashforge_result
  4610  class FlashForgePersistentConnection
  4685  def _ensure_flashforge_connection
  4705  def _stop_flashforge_connection
  4722  def _klipper_gcode_meta
  4748  def _klipper_gcode_bounds
  4755  def _build_elegoo_cc2_result
  4783  class ElegooCC2Connection
  4926  def _ensure_elegoo_cc2_connection
  4951  def _fetch_klipper_spoolman_active_spool
  4987  def _stop_elegoo_cc2_connection
  5001  def _clean_external_url
  5017  def _printers_ext_reload
  5044  def _local_printer_reachable
  5059  def _pbase
  5070  def _pbase_is_external
  5074  def _extra_printer_port
  5082  class PrinterManager
  5568  def parse_printer_config
  5587  def is_first_launch
  5595  def hash_pw
  5600  def _scrypt_hex
  5603  def hash_pw_strong
  5607  def verify_pw_strong
  5628  def _is_legacy_hash
  5637  def generate_recovery_code
  5644  def normalize_answer
  5647  def hash_answer
  5650  def verify_answer
  5653  def login_required
  5671  def _block_source_files
  5695  def _request_is_https
  5705  class _AutoSecureSessionInterface
  5718  def _desktop_url
  5725  def _own_ip_addresses
  5750  def _browser_blocked_response
  5769  def _is_extension_origin
  5774  def _extension_cors_preflight
  5787  def _extension_cors_headers
  5795  def _desktop_only_guard
  5817  def _desktop_only_cookie
  5824  def _csrf_protect
  5868  def _is_viewer
  5871  def _viewer_sanitize
  5880  def _viewer_guard
  5920  def _gzip_big_json
  5948  def _gzip_static_files
  5988  def _set_security_headers
  6018  def _handle_payload_too_large
  6022  def _handle_internal_error
  6032  def _step_to_trimesh
  6061  def _amf_to_trimesh
  6136  def _stl_huge_limit
  6151  class ModelTooLargeError
  6155  def _stl_is_huge
  6165  def _stl_binary_count
  6182  def _stl_looks_ascii
  6187  def _stl_is_ascii
  6200  def _stl_ascii_chunks
  6244  def _stl_iter_chunks
  6263  def stl_stream_stats
  6284  def stl_cluster_decimate
  6322  def _check_mesh_fits_in_memory
  6337  def load_model_mesh
  6376  class UnsafeArchiveError
  6379  def _assert_safe_member_path
  6393  def _assert_archive_limits
  6399  def safe_extract_zip
  6406  def safe_extract_tar
  6421  def safe_extract_rar
  6431  def safe_extract_7z
  6445  def is_virtual_archive_path
  6448  def split_virtual_archive_path
  6452  def read_archive_entry_bytes
  6473  def get_cache_key
  6477  def load_file_cache
  6504  def _read_cache_json_safe
  6525  def _atomic_replace
  6543  def save_file_cache
  6571  def note_deleted_paths
  6583  def drop_recently_deleted
  6603  def invalidate_cache
  6611  def _migrate_file_cache_schema
  6683  def _backfill_multiplate_tags
  6745  def _norm_source_path
  6749  def _cache_add_downloaded_file
  6813  def _invalidate_cache_after_download
  6825  def mark_download_complete_and_refresh_thumbnail
  6843  def process_generation_queue
  7047  def _get_transformed_scene_geometries
  7067  def _concatenate_filtering_outliers
  7105  def _parse_3mf_plate_object_ids
  7137  def get_3mf_plate_count
  7146  def _plate_count_memoized
  7159  def _hex_to_rgb
  7170  def _decode_paint_state
  7204  def _read_3mf_color_context
  7251  def _read_3mf_material_groups
  7269  def _export_colored_stl
  7293  def _fast_parse_mesh_block
  7356  def _resolve_3mf_plate_mesh
  7693  def load_3mf_mesh
  7835  def _build_multiplate_overview_mesh
  7900  def create_fallback_thumbnail
  7938  def _draw_fallback_cube
  7953  def _thumb_base_rgb
  7964  def _clean_preview_background
  7998  def _prusa_mono_filament_rgb
  8018  def _extract_3mf_embedded_preview
  8068  def _extract_3mf_plate_montage
  8135  def _consume_thumb_timeout
  8144  def _live_thumb_ghosts
  8151  def _render_cancelled
  8156  def _wait_for_thumb_ghosts
  8180  def _thumb_sig
  8188  def _thumb_json_load
  8197  def _thumb_json_save
  8207  def _thumb_crash_init
  8227  def _thumb_crashed_before
  8236  def _thumb_inflight_mark
  8251  def _thumb_isolate_all_default
  8263  def _thumb_worker_cmd
  8269  def _thumb_crash_record
  8277  def _render_thumb_isolated
  8326  def generate_thumbnail_pyrender
  8405  def _thumb_tmp_path
  8415  def _thumb_tmp_dir
  8426  def _sweep_thumb_tmp
  8449  def _thumb_tmp_space_ok
  8458  def _generate_thumbnail_pyrender_impl
  8740  def _raster_zbuffer
  8811  def _generate_thumbnail_raster
  8918  def _mesh_open_edge_count
  8945  def mesh_really_needs_repair
  8964  def _analysis_hash
  8968  def _analysis_stat
  8976  def analysis_db_get
  8997  def analysis_db_put
  9017  def analyze_3d_file_stored
  9030  def analysis_background_worker
  9093  def thumb_render_migration_worker
  9204  def _record_integrity_hint
  9220  def _take_integrity_hint
  9229  def _analyze_huge_stl
  9250  def analyze_3d_file
  9319  def _flush_analysis_pending
  9343  def _queue_analysis_for_cache
  9364  def get_cached_3d_analysis
  9412  def api_analyze_file
  9496  def _ui_file
  9504  def index
  9509  def ui_script
  9514  def ui_paged_script
  9519  def ui_v113_script
  9525  def ui_planning_script
  9532  def suite_js
  9537  def ui_assistant_script
  9542  def ui_api_tokens_script
  9547  def ui_loginlog_script
  9552  def ui_trace_script
  9556  def ui_management_script
  9560  def ui_filament_tags_script
  9565  def ui_style
  9570  def ui_service_worker
  9581  def _macos_ui_lang
  9593  def _system_ui_lang
  9630  def api_first_launch
  9641  def _check_rate_limit
  9655  def _record_failed_attempt
  9660  def _client_ip
  9663  def _check_ip_rate_limit
  9676  def _record_ip_failure
  9680  def _clear_attempts
  9686  def api_register
  9734  def api_login
  9779  def api_logout
  9786  def api_me
  9793  def api_guests_list
  9808  def api_guests_create
  9832  def api_guests_update
  9853  def api_guests_delete
  9869  def api_get_security_question
  9887  def api_regenerate_recovery_code
  9907  def api_reset_with_recovery
  9954  def api_app_config
  9964  def api_get_sources
  9980  def _network_up
 10004  def _smb_host_reachable
 10016  def _check_one_source_available
 10043  def api_sources_status
 10078  def _count_3d_files
 10097  def api_source_suggestions
 10149  def api_add_source
 10191  def api_add_sources_from_drop
 10262  def api_upload_dropped_files
 10342  def api_update_source
 10395  def api_delete_source
 10469  def api_get_accounts
 10487  def api_get_account
 10510  def api_get_account_key
 10534  def validate_thingiverse_account
 10621  def api_save_account
 10692  def _nexprint_save_token
 10707  def _nexprint_save_credentials
 10723  def _nexprint_load_credentials
 10741  def _nexprint_autofill_js
 10781  def _nexprint_cookie_from_window
 10799  def api_nexprint_browser_login
 10882  def api_nexprint_browser_login_status
 10910  def _host_matches
 10915  def _clean_cookie_header
 10922  def _bl_save_token
 10937  def _bl_save_credentials
 10952  def _bl_load_credentials
 10969  def _bl_autofill_js
 11022  def _bl_scan_jwt
 11032  def _bl_cookies_from_window
 11054  def api_platform_browser_login
 11161  def api_platform_browser_login_status
 11170  def api_save_printables_account
 11194  def api_delete_account
 11209  def _viewer_cache_file
 11222  def _viewer_cache_store
 11254  def _viewer_build_3mf
 11268  def api_file_mesh
 11407  def api_file_plate_count
 11442  def _unique_file_path
 11452  def _rewrite_3mf_model_settings
 11493  def _rewrite_3mf_build_items
 11513  def _rewrite_3mf_xml_parts
 11540  def _split_3mf_plate_to_3mf
 11581  def _split_3mf_plate_to_stl
 11593  class _JobCancelled
 11600  def _purge_split_jobs
 11608  def _run_split_plates
 11644  def api_split_plates
 11723  def api_split_plates_status
 11734  def api_split_plates_cancel
 11748  def _is_hidden_plate_path
 11752  def _thumb_base_path
 11757  def _has_thumb_on_disk
 11762  def _write_thumb_from_3mf_preview
 11782  def _hide_dir_on_windows
 11791  def _rescan_sources_in_background
 11812  def _expand_multiplate_3mf_for_project
 11871  def _expand_project_file_items
 11892  def api_ui_activity
 11901  def api_get_thumb
 11930  def update_cache_thumb_status
 11950  def _schedule_trailing_thumb_flush
 11962  def _run_trailing_thumb_flush
 11972  def flush_pending_thumb_updates
 12009  def pregenerate_thumbnails_on_startup
 12076  def api_thumb_failures
 12088  def api_check_thumb
 12131  def reconcile_thumbnails_with_disk
 12216  def _journal_entry_can_undo
 12231  def api_journal_list
 12261  def api_journal_undo
 12304  def api_thumb_cancel
 12330  def api_thumb_progress
 12369  def api_thumb_pause
 12380  def api_thumb_summary
 12390  def api_generate_thumb_now
 12429  def api_regen_thumb_batch
 12470  def api_analysis_run
 12478  def api_analyze_now
 12490  def api_get_tags
 12502  def api_create_tag
 12526  def api_update_tag
 12551  def api_delete_tag
 12569  def api_restore_tag
 12594  def api_assign_tags
 12622  def api_assign_tags_bulk_add
 12652  def extract_archive_to_disk
 12724  def scan_local_folder
 12787  def scan_smb_folder_recursive
 12875  def _get_or_create_tag
 12889  def _auto_tag_new_files
 12941  def _source_allowed_exts
 12958  def _filter_files_for_source
 12965  def _drop_disabled_type_files
 12987  def _do_background_scan
 13208  def _auto_scan_scheduler
 13242  def _md5_path
 13252  def _cache_listing_shared
 13278  def _read_cache_for_listing
 13292  def _fold
 13297  def _dir_of
 13309  def _listing_sort_spec
 13315  def _listing_sorted
 13329  def _file_print_columns
 13373  def api_file_print_columns
 13387  def _enrich_listing_page
 13435  def _listing_visible
 13440  def _is_bigprint_entry
 13447  def _listing_bp_paths
 13458  def _files_page_fast
 13494  def api_files_summary
 13523  def api_files_lookup
 13555  def api_get_files
 13758  def api_check_changes
 13798  def api_invalidate_cache_route
 13804  def api_scan_status
 13810  def scan_delta
 13831  def api_create_share_link
 13867  def slicer_fetch_file
 13899  def download_shared_file
 13916  def _get_or_create_local_peer_key
 13923  def _get_primary_user_id
 13931  def require_peer_key
 13946  def api_peer_handshake
 13956  def api_peer_receive_file
 14031  class _bulk_source_scope
 14044  def _get_all_source_paths
 14065  def _is_path_within_sources
 14115  def _get_source_root_paths
 14128  def _cleanup_empty_parent_dirs
 14150  def _show_open_with_dialog_windows
 14189  def api_open_file_with
 14228  def api_file_exists
 14286  def api_restore_trash_batch
 14294  def api_restore_trash_batch_core
 14367  def api_rename_file
 14436  def api_find_duplicates
 14483  def _analysis_db_get_many
 14508  def _similar_signature
 14512  def _group_similar
 14531  def _geometric_signatures_match
 14550  def api_find_similar_duplicates
 14647  def api_get_stats
 14789  def api_get_print_history
 14894  def api_delete_print_history
 14912  def api_clear_print_history
 14927  def _sync_print_success_links
 14952  def api_manual_print_history
 15052  def api_printed_files
 15076  def api_print_history_delete_by_file
 15118  def _multiplate_sent_from_parts
 15141  def api_print_history_mark_sent
 15170  def api_print_history_by_file
 15202  def api_rate_print_history
 15243  def api_set_print_history_cost
 15287  def api_get_print_photos
 15317  def api_add_print_photo
 15369  def api_get_print_photo_image
 15388  def api_update_print_photo
 15406  def api_delete_print_photo
 15427  def api_browse_folder
 15449  def api_move_file
 15543  def api_decompress_archive
 15608  def api_archive_extract_entry
 15647  def api_cleanup_archive
 15662  def get_slice_temp_dir
 15676  def _export_reoriented_mesh
 15708  def _slicer_reads_cad_natively
 15716  def _prepare_model_for_slicer
 15748  def _popen_kwargs_silent
 15754  def _slicer_search_roots
 15767  def _find_exe_by_glob
 15778  def _find_exe_in_registry
 15797  def _locate_slicer
 15803  def _macos_search_roots
 15808  def _macos_bundle_executable
 15837  def _find_app_bundle
 15850  def _locate_slicer_macos
 16036  def locate_slicer_by_id
 16062  def _detect_cura
 16100  def detect_installed_slicers
 16136  def get_cached_installed_slicers
 16143  def _parse_duration_to_seconds
 16158  def _seconds_to_result
 16175  def _extract_gcode_from_gcode3mf
 16205  def _filament_length_m_to_weight_g
 16210  def _extract_weight_time_from_gcode_text
 16247  def parse_bambu_orca_gcode3mf
 16254  def parse_slic3r_derived_gcode
 16270  def parse_cura_gcode
 16281  def parse_generic_output
 16291  def _json_profile_type
 16299  def run_silent_slice
 16431  def _slice_cache_set
 16437  def process_slice_estimate_queue
 16542  def detect_platform_from_path
 16554  def find_slicer_by_name
 16566  def _clean_scale_pct
 16574  def _slice_estimate_key
 16582  def _attached_gcode_estimate
 16601  def api_request_slice_estimate
 16637  def _get_cached_slice_estimate_seconds
 16646  def api_get_slice_estimate
 16684  def _resolve_slicer_family
 16702  def _profile_fits_family
 16711  def _normalize_hex_colour
 16718  def _assigned_spool_for_files
 16735  def _filament_profiles_with_colour
 16783  def _resolve_slicer_profile_paths
 16848  def _is_resin_printer_row
 16853  def _installed_resin_slicer_value
 16866  def _slicer_for_printer
 16893  def api_slicer_process_profiles
 16926  def api_send_to_slicer
 17124  def api_slicer_send_batch
 17231  def api_pick_folder
 17251  def api_pick_file
 17276  def api_test_connection
 17341  def _find_covering_source
 17372  def api_create_download_folder
 17534  def api_download_progress
 17549  def api_download_cancel
 17567  def printables_get_model_files
 17605  def printables_get_download_link
 17655  class NexprintError
 17661  def _nexprint_clean_token
 17671  def _nexprint_json
 17695  def _nexprint_auth_strategies
 17705  def nexprint_get_model_files
 17859  def makerworld_get_model_files
 18070  def _makerworld_save_token
 18089  def makerworld_login_step1
 18122  def makerworld_login_step2
 18151  def makerworld_disconnect
 18169  class ModelPageError
 18175  def _is_public_http_url
 18191  def model_page_get_files
 18254  def _cookie_header_to_dict
 18263  def crealitycloud_get_model_files
 18335  def snapmaker_get_model_files
 18406  def _download_model_page_platform
 18512  def _makerworld_token_for_user
 18524  def _makerworld_url_parts
 18539  def _dl_tag
 18547  def _dl_select
 18552  def _dl_target_dir
 18574  def _dl_existing_names
 18582  def _dl_file_name
 18586  def _dl_choices
 18610  def _thingiverse_list_files
 18630  def _dl_account_secret
 18642  def _dl_listing
 18675  def _normalize_download_url
 18685  def api_download_preview
 18730  def api_download_file
 19431  def _ensure_download_folder_registered
 19466  def save_download_history
 19482  def api_get_download_history
 19501  def api_clear_download_history
 19517  def api_get_file_data
 19550  def _follow_model_notes
 19573  def api_model_notes_get
 19588  def api_model_notes_put
 19613  def api_get_favorites
 19633  def api_toggle_favorite
 19671  def api_get_print_queue
 19689  def api_add_to_print_queue
 19724  def api_remove_from_print_queue
 19747  def api_reorder_print_queue
 19771  def api_presence_heartbeat
 19797  def api_presence_active
 19817  def _notif_kind
 19825  def api_get_notifications
 19853  def _register_toast_identity
 19871  def _send_windows_toast
 19896  def _toast_worker
 19906  def _send_native_notification
 19922  def _send_native_notification_now
 19951  def _server_t
 19966  def _webhook_emit
 19987  def _webhook_active
 19998  def _push_notify_async
 20005  def _push_wanted
 20019  def _normalize_dedup_key
 20024  def _dedupe_notifications_once
 20053  def api_create_notification
 20095  def api_mark_notification_read
 20115  def _notif_category
 20137  def _notif_source
 20161  def api_notifications_all
 20194  def api_notifications_clear_read
 20206  def api_mark_all_notifications_read
 20225  def api_delete_notification
 20242  def _project_effective_status
 20254  def api_get_projects
 20296  def api_create_project
 20329  def api_get_project
 20375  def api_update_project
 20406  def api_delete_project
 20442  def api_restore_project
 20475  def api_add_project_files
 20509  def api_update_project_file
 20582  def _acct_redact
 20591  def _acct_log
 20597  def _acct_json_shape
 20605  def _acct_probe
 20637  def _acct_extract_list
 20655  def _acct_deep_items
 20677  def _acct_ts
 20682  def _acct_first
 20690  def _acct_norm_thingiverse
 20708  def _acct_norm_makerworld
 20735  def _acct_norm_generic
 20786  def _acct_token_for
 20807  def _acct_run_candidates
 20845  def _acct_cands
 20893  def _load_mesh_for_conversion
 20991  def _feedback_repo
 20995  def _feedback_relay
 21001  def _feedback_load
 21013  def _feedback_save
 21020  def _feedback_status
 21033  def _feedback_public
 21047  def _gh_headers
 21055  def _feedback_refresh
 21089  def _feedback_find
 21095  def api_feedback_config
 21106  def api_system_modules
 21135  def _redact_secrets
 21149  def _get_ram_info
 21175  def _printers_tech_summary
 21198  def _collect_diagnostic_info
 21282  def build_diagnostic_zip_bytes
 21298  def _log_tail_counts
 21321  def _collect_health_info
 21393  def api_diagnostic_health
 21405  def api_export_logs
 21417  def api_export_logs_native
 21450  def api_logs_tail
 21490  def api_debug_session_status
 21496  def api_debug_session_enable
 21509  def api_get_settings
 21544  def api_undo_settings
 21558  def api_save_settings
 21678  def load_changelog
 21698  def api_get_suggestions
 21759  def api_onboarding_status
 21793  def api_onboarding_dismiss
 21806  def api_changelog_latest
 21832  def api_changelog_recent
 21853  def api_changelog_seen
 21867  def _fetch_expected_sha256
 21898  def _extract_release_notes_for_lang
 21918  def get_current_app_language
 21926  def get_current_version
 21932  def _release_age_minutes
 21941  def check_for_updates
 22032  def _find_real_content_dir
 22044  def _ps_quote
 22048  def _build_windows_relay_batch
 22110  def _unix_guard_prepare
 22122  def _sh_quote
 22126  def _unix_guard_check_block
 22156  def _version_from_name
 22161  def install_update
 22460  def download_update
 22514  def _check_for_updates_cached
 22529  def api_check_update
 22553  def api_get_version
 22562  def api_download_update
 22587  def api_install_update
 22603  def api_update_last_failure
 22612  def api_update_last_failure_dismiss
 22619  def api_get_printers
 22640  def _extract_bed_config
 22659  def api_add_printer
 22721  def api_discover_printers
 22764  def _klipper_fetch_job_thumbnail
 22784  def api_printer_job_thumb
 22812  def api_printer_status
 22867  def api_printer_upload
 22898  def api_printer_set_brand
 22922  def api_printer_set_power
 22951  def api_printer_camera_stream
 22996  def api_edit_printer
 23083  def api_delete_printer
 23106  def _bambuddy_base
 23120  def _bambuddy_get
 23127  def _bambuddy_clean_config
 23144  def _bambuddy_printer_id
 23151  def _bambuddy_status
 23205  def api_bambuddy_printers
 23238  def api_printer_camera_bambuddy
 23270  def _resolve_printer_camera
 23424  def _ensure_v086_tables
 23467  def _printer_status_cached
 23485  def _extract_jpeg
 23494  def _grab_mjpeg_frame
 23517  def _timelapse_grab_frame
 23587  def _compute_quality_drift
 23641  def api_printer_camera
 23658  def _fetch_moonraker_total_print_hours
 23672  def _serialize_maintenance_task
 23709  def api_printer_maintenance_list
 23766  def api_printer_maintenance_create
 23805  def api_printer_maintenance_reset
 23845  def api_printer_maintenance_update
 23884  def api_printer_maintenance_delete
 23902  def api_printer_add_hours
 23928  def api_printer_maintenance_due
 23977  def _ensure_workshop_tables
 24020  def _least_loaded_printer
 24034  def _num
 24059  def _cleanup_before_exit
 24087  def _desktop_relaunch_command
 24096  def _spawn_delayed_relaunch
 24113  def api_quit_app
 24135  def api_save_cache
 24181  def _visual_ollama_opts
 24186  def _visual_local_check
 24191  def _material_ref_block
 24196  def _autofill_actual_print_time
 24224  def api_ollama_sos_print_questions
 24323  def api_ollama_sos_print_next_question
 24488  def _prepare_sosprint_photo_b64
 24500  def _save_sosprint_conversation_photo
 24518  def api_ollama_sos_print
 24742  def _sosprint_serialize_conversation
 24780  def api_sos_print_conversations_list
 24803  def api_sos_print_conversation_get
 24812  def api_sos_print_conversation_delete
 24840  def api_sos_print_conversation_photo
 24862  def api_sos_print_conversation_add_photo
 24887  def api_sos_print_conversation_resolve
 24919  def api_sos_print_conversation_reopen
 24929  def api_ollama_semantic_search
 25049  def _analyze_mesh_for_recommendation
 25083  def _get_profile_success_stats
 25125  def _build_slim_profiles_with_history
 25137  def _resolve_recommended_profile_id
 25147  def _profile_matches_printer
 25153  def _filter_profiles_by_selection
 25165  def _find_selected_filament_profile
 25176  def _build_filament_context_note
 25194  def _format_duration_fr
 25200  def _estimate_print_seconds
 25238  def _build_process_filament_note
 25257  def api_ollama_recommend_profile
 25378  def _pack_footprints_shelf
 25413  def _pack_footprints
 25441  def _get_polygon_footprint
 25450  def _pack_polygons
 25508  def api_nesting_arrange
 25611  def api_ollama_recommend_profile_batch
 25701  def _get_spoolman_slots
 25706  def _slot_usable_g
 25715  def _slot_needs_spool_change
 25721  def _get_spool_remaining_g
 25745  def _check_restock_for_files
 25786  def api_ai_restock_check
 25798  def _get_required_weight_for_file
 25834  def _compute_estimated_cost
 25911  def _get_material_for_file
 25932  def _compute_eco_estimate
 25974  def api_eco_estimate
 25985  def _get_bambu_ams_slots
 26024  def _get_manual_filament_slots
 26084  def _tigertag_lookup_email
 26126  def _tigertag_login_throttled
 26140  def tigertag_password_login
 26206  def _tigertag_server_extra_roots
 26230  def _tigertag_studio_platform_bases
 26240  def _tigertag_studio_candidate_roots
 26268  def _tigertag_studio_scan_tokens
 26349  def tigertag_auto_detect_studio
 26431  def api_filament_spools
 26490  def _shop_site_key
 26502  def _load_ofd_shops
 26516  def _merge_ofd_shops
 26540  def load_useful_links
 26544  def _load_useful_links_base
 26565  def api_links
 26584  def _low_stock_thresholds
 26598  def _is_low_stock
 26607  def _spool_search_query
 26618  def _brand_key
 26623  def _shop_brand_aliases
 26640  def _shop_matches_brand
 26658  def _brand_shop_query
 26673  def _spool_buy_info
 26708  def api_filament_buy_links
 26749  def _prev_month
 26757  def _report_period_bounds
 26775  def _monthly_report_data
 26783  def _report_data_range
 26846  def api_report_monthly
 26865  def api_report_period
 26891  def build_report_pdf_bytes
 26973  def api_report_export
 26986  def api_report_export_native
 27020  def api_spool_report
 27077  def _model_ref_from_url
 27092  def _parse_remote_dt
 27109  def _fingerprint
 27114  def _printables_fetch_state
 27148  def _makerworld_fetch_state
 27173  def _thingiverse_fetch_state
 27193  def _insert_notification_once
 27209  def _model_updates_collect
 27229  def _thingiverse_token_for
 27243  def _check_one_model_update
 27309  def _model_updates_run
 27340  def api_model_updates_check
 27354  def api_model_updates_list
 27381  def api_model_updates_dismiss
 27402  def _append_stock_aware_warnings
 27483  def _filament_info_for_file
 27548  def _shop_norm
 27553  def _shop_tokens
 27557  def _hex_to_color_group
 27589  def _build_spool_spec
 27618  def _eval_product
 27639  def _shop_http_get
 27650  def _shop_platform
 27664  def _shop_origin
 27670  def _shop_base
 27680  def _price_str
 27688  def _shop_search_shopify
 27721  def _html_text
 27726  def _prestashop_parse_html
 27748  def _page_availability
 27760  def _shop_search_prestashop
 27808  def _shop_search_woocommerce
 27833  def _check_shop
 27865  def load_filament_shops
 27878  def _search_spool_in_shops
 28007  def api_filament_shop_availability
 28021  def api_filament_low_stock
 28081  def _restock_threshold_g
 28089  def _restock_key
 28093  def _restock_collect_spools
 28138  def _restock_forecast_days
 28146  def _forecast_daily_use
 28185  def api_filament_restock
 28254  def api_filament_restock_flag
 28281  def api_filament_restock_snooze
 28308  def _bed_fit
 28326  def _append_bed_fit_warnings
 28380  def api_pre_print_check
 28473  def api_filament_compatibility
 28543  def _slot_matches_material
 28555  def api_filament_printable_files
 28605  def api_filament_printable_now
 28678  def api_list_tigertag_spools
 28726  def _spool_import_norm
 28732  def _spool_import_color_hex
 28757  def _spool_import_read_table
 28795  def _spool_import_to_float
 28808  def _spool_import_cell_text
 28818  def _spool_import_parse
 28885  def api_manual_spools_import_preview
 28907  def api_manual_spools_import
 28950  def _consume_filament_slot
 28973  def get_local_ip
 29023  def api_slicers_installed
 29037  def api_slicers_discover
 29071  def api_slicers_discover_decline
 29079  def pwa_manifest
 29114  def api_network_info
 29124  def api_ping
 29152  def get_remote_state
 29157  def _set_remote_state
 29162  def _get_cloudflared_path
 29195  def start_remote_access
 29298  def restart_remote_access
 29304  def _kill_orphan_cloudflared
 29327  def stop_remote_access
 29347  def api_qrcode
 29417  def api_remote_access
 29427  def api_remote_access_toggle
 29449  def _remote_start_kwargs
 29457  def _normalize_custom_remote_url
 29485  def api_remote_access_custom
 29507  def api_remote_access_disable_custom
 29524  def api_remote_access_configure
 29552  def api_remote_access_disable_fixed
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
| `modules/feedback.py` | 429 | Stellio — suggestions et signalements envoyés comme issues GitHub | `/api/feedback/submit`, `/api/feedback/media`, `/api/feedback/requests`, `/api/feedback/request/<int:number>` … (+3) |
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
| `modules/plugin_host.py` | 503 | Stellio — plugins intégrés (1.1.7). | — |
| `modules/plugin_security.py` | 474 | Stellio — durcissement des plugins externes (1.1.8) : signature, audit automatique, restrictions. | `/api/plugins/security` |
| `modules/plugins.py` | 1174 | Stellio — plugins et SDK (1.1.7). | `/api/plugins`, `/api/plugins/features`, `/api/plugins/install`, `/api/plugins/log` … (+7) |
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
| `interface/filament_tags.js` | 197 |
| `interface/index.html` | 5978 |
| `interface/loginlog.js` | 38 |
| `interface/management.js` | 371 |
| `interface/paged.js` | 217 |
| `interface/planning.js` | 248 |
| `interface/script.js` | 29917 |
| `interface/style.css` | 11285 |
| `interface/suite.js` | 1562 |
| `interface/sw.js` | 72 |
| `interface/trace.js` | 189 |
| `interface/v113.js` | 580 |

### Pages et fenêtres de `interface/index.html`

```
   666  page-dashboard
  1040  page-library
  1050  page-stats
  1151  page-projects
  1179  page-management
  1187  page-print-queue
  1208  page-gallery
  1230  page-timelapses
  1239  page-printed
  1262  page-history
  1334  page-filters
  1360  page-filters-size-min
  1361  page-filters-size-max
  1370  page-settings
  2944  page-repair
  3010  page-trace
  3019  page-plugin-view
  3023  page-plugins
  3030  page-suite
  3037  page-planning
  3072  modal-planning-settings
  3079  page-bigprint
  3195  page-converter
  3271  page-sosprint
  3531  page-acct-likes
  3541  page-acct-creations
  3551  page-printers
  3566  page-resin
  3569  page-spoolman
  3769  modal-select-type
  3791  modal-backup-options
  3842  modal-local-manual
  3868  modal-smb
  3913  modal-nfs
  3950  modal-slicer-import-assign
  3969  modal-slicer
  4025  modal-merge3mf
  4063  modal-nesting
  4122  modal-confirm
  4140  modal-3d-viewer
  4203  modal-partners
  4215  modal-feedback-code
  4247  modal-feedback-code-view
  4264  modal-feedback
  4342  modal-about
  4410  modal-trash
  4434  modal-journal
  4459  modal-shortcuts
  4499  modal-source-types
  4528  modal-rename-source
  4552  modal-filters
  4696  modal-tag-manager
  4746  modal-bulk-tag
  4776  modal-download
  4987  modal-add-remote-instance
  5022  modal-add-printer
  5292  modal-already-printed
  5325  modal-file-actions
  5446  modal-file-metadata
  5456  modal-print-photos
  5488  modal-photo-source
  5511  modal-share-file
  5548  modal-move-file
  5577  modal-delete-file
  5595  modal-rename-file
  5617  modal-split-plates
  5655  modal-duplicates
  5690  modal-qrcode-remote
  5743  modal-qrcode-apk
  5789  modal-whats-new
  5820  modal-bulk-rename
  5891  modal-repair-diff
  5956  modal-bp-picker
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
   813  showUpdateFailureNotice
   850  showBackupRestartPopup
   871  initKofiButton
   884  _fbT
   890  _fbStatusLabel
   895  _fbTypeLabel
   900  _fbFmtDate
   905  openFeedbackOnGithub
   911  _fbNewReplyBadge
   919  _fbUpdateBadge
   927  _fbSaveDraft
   938  _fbLoadDraft
   949  _fbUpdateCounters
   954  _fbShowError
   960  switchFeedbackTab
   968  openFeedbackModal
  1007  _fbValidate
  1018  _fbCodeTotal
  1019  _fbCodeRender
  1047  _fbCodeClear
  1048  _fbCodeError
  1049  openFeedbackCodeEditor
  1066  saveFeedbackCode
  1081  viewFeedbackCode
  1089  copyFeedbackCode
  1104  _fbMediaKind
  1111  _fbMediaSize
  1112  _fbMediaAdd
  1126  _fbMediaRender
  1156  _fbMediaClear
  1157  _fbMediaWire
  1172  _fbMediaUploadAll
  1188  submitFeedback
  1260  openPrefilledIssue
  1269  loadFeedbackList
  1306  closeFeedbackDetail
  1312  openFeedbackDetail
  1363  sendFeedbackReply
  1403  closeFeedbackRequest
  1419  removeFeedbackRequest
  1435  checkFeedbackUpdatesOnStartup
  1453  checkModulesOnStartup
  1478  openBackupSettings
  1490  _loadDashboardBackups
  1538  dashboardBackupNow
  1553  _loadDashboardIssues
  1591  dashboardOpenIssue
  1600  _abT
  1606  _abFmtDate
  1611  _abFmtSize
  1616  autoBackupToggleFields
  1625  _abFillWeekdays
  1634  _abRenderFolder
  1643  _abRenderStatus
  1654  loadAutoBackupSettings
  1674  _abCollectInclude
  1680  saveAutoBackupSettings
  1713  autoBackupBrowseFolder
  1729  autoBackupResetFolder
  1737  runBackupNow
  1760  checkMissedBackupOnStartup
  1797  loadBackupList
  1843  restoreBackupFromList
  1869  deleteBackupFromList
  1891  startIntegrityCheck
  1933  pollIntegrityProgress
  1954  updateIntegrityUI
  1969  renderIntegrityResults
  1994  deleteFileFromIntegrity
  2018  repairFileFromIntegrity
  2058  isTypingContext
  2065  _getGridColumnCount
  2079  _updateKeyboardFocusVisual
  2091  setupKeyboardShortcuts
  2212  setupHoverDelegation
  2264  populateLanguageSelectors
  2295  window.handleThumbnailError
  2324  generateVisibleThumbnails
  2383  _applyTextSize
  2388  _applyColorblind
  2392  window.setTextSize
  2397  window.setColorblindMode
  2403  window.toggleHighContrast
  2408  window.toggleReduceMotion
  2413  _checkSettingsUndoAvailable
  2423  window.undoLastSettingsChange
  2440  window.requestThumbGeneration
  2507  refreshFileThumbnail
  2532  window.requestMetadataAnalysis
  2574  _showStockWarningToast
  2582  checkFavoritesRestock
  2594  _refreshFavoritesRestockBadge
  2608  loadFavorites
  2621  loadSeenFiles
  2632  _setFavoriteStarDom
  2643  _removeCardFromFavoritesView
  2649  _inFavoritesView
  2650  window.toggleFavorite
  2707  window.purgeDeletedFromLibrary
  2722  loadPrintQueueSet
  2735  updatePrintQueueCount
  2745  window.togglePrintQueue
  2777  loadPrintQueue
  2786  renderPrintQueue
  2824  setupPrintQueueDragDrop
  2846  persistPrintQueueOrder
  2870  updateFavoritesCount
  2878  toggleFavoritesFilter
  2925  window.toggleFavoritesFilterFromNav
  2958  decompressFile
  2981  extractArchiveEntry
  3008  showDecompressConfirmToast
  3023  window.dismissDecompressToast
  3032  window.confirmArchiveCleanup
  3064  _b64encodeUtf8
  3067  _b64decodeUtf8
  3071  prefillRememberedLogin
  3088  _isSessionConfirmed
  3091  _markSessionConfirmed
  3094  _clearSessionConfirmed
  3098  showAutoLoginConfirm
  3120  showDemoBanner
  3133  checkAuth
  3178  showPanel
  3185  showApp
  3263  checkWhatsNew
  3280  dismissWhatsNew
  3294  _syncAppHeight
  3309  loadDashboard
  3347  _loadOnboardingChecklist
  3378  window._runOnboardingAction
  3382  window.dismissOnboardingChecklist
  3391  _getStoredDashboardConfig
  3402  _normalizeDashboardConfig
  3408  _paintDashboardConfig
  3427  applyDashboardConfig
  3465  _getCurrentDashboardOrder
  3469  _getCurrentDashboardHidden
  3475  _saveDashboardConfig
  3494  _widgetLabel
  3499  _renderHiddenWidgetsPanel
  3518  window.hideDashboardWidget
  3523  window.showDashboardWidget
  3528  window.toggleDashboardEditMode
  3550  _setupDashboardDragAndDrop
  3590  _loadDashboardSos
  3623  _loadDashboardFavorites
  3656  _loadDashboardGcodes
  3686  window.openGcodeDetails
  3746  _loadDashboardProjects
  3773  _isProjectDone
  3777  _loadDashboardDoneProjects
  3813  _dashGalleryStop
  3817  _dashGalleryStart
  3829  _dashGalleryGo
  3840  window.dashboardGalleryStep
  3846  window.dashboardGalleryOpen
  3851  _loadDashboardGallery
  3894  _quoteDateLabel
  3900  _loadDashboardQuotes
  3947  _quoteLabels
  3975  _quoteDiscountCalc
  3983  _quoteApplyTotals
  4006  _quoteParseMoney
  4011  _quoteLongDate
  4015  _quoteFormOverlay
  4037  _quoteFetchPayload
  4043  _quoteBaseValues
  4056  window.openQuoteEditModal
  4125  window.openQuoteInvoiceModal
  4203  _quoteStatusLabel
  4204  _quoteTypeLabel
  4205  _isoOffset
  4209  _isoToLong
  4210  _isoToShort
  4213  _quoteClientsLoad
  4226  _quoteClientDetails
  4233  _quoteClientInfo
  4240  _quotePost
  4246  _quoteRefreshViews
  4250  window.setQuoteStatus
  4258  window.openQuoteRowMenu
  4286  window.openQuoteDepositModal
  4357  window.openQuoteCreditModal
  4409  window.openQuoteEmailModal
  4482  window.openClientsModal
  4498  _clientsRenderList
  4521  window._clientsImport
  4527  window._clientsRenderForm
  4583  window.openAccountingExportModal
  4614  _collectSmtpSettings
  4621  loadSmtpSettings
  4634  window.saveSmtpSettings
  4638  window.testSmtp
  4647  _ordersApi
  4653  _orderStatusLabel
  4656  window.openOrdersModal
  4671  _ordersRender
  4719  _orderMarginHtml
  4731  window._orderAdd
  4742  window._orderSet
  4747  window._orderTrack
  4819  window._orderDelete
  4826  loadWorkshopSettings
  4835  window.saveWorkshopSettings
  4845  _renderQuoteHistory
  4889  window.openQuoteHistoryModal
  4914  window.openQuotePdf
  4939  window.downloadStoredQuote
  4964  window.deleteStoredQuote
  4982  _loadDashboardTimelapses
  5021  _loadDashboardMqtt
  5060  window.openMqttEntitiesModal
  5116  _loadDashboardStats
  5141  _loadDashboardMaintenance
  5177  _loadDashboardQueue
  5205  _loadDashboardDownloads
  5238  _loadDashboardInstances
  5270  _loadDashboardAccounts
  5322  _loadDashboardUpdate
  5341  _filamentSwatchStyle
  5351  _renderDashboardUpdate
  5367  _loadDashboardSuggestions
  5423  goToFileInLibrary
  5438  loadNotifications
  5457  _updateNotifBadge
  5464  _notifText
  5480  _renderNotifList
  5511  _formatRelativeTime
  5519  window.toggleNotificationPanel
  5543  window.handleNotificationClick
  5556  window.openAllNotifications
  5562  window.markAllNotificationsRead
  5572  window.deleteNotificationItem
  5582  createNotification
  5597  startNotificationPolling
  5604  _getPresenceClientId
  5617  _currentPageName
  5621  _sendPresenceHeartbeat
  5642  _renderPresenceIndicator
  5658  startPresence
  5665  isFileViewedByOther
  5672  updateBrowserNotifStatus
  5690  window.requestBrowserNotifPermission
  5698  maybeFireBrowserNotifications
  5717  getTourSteps
  5794  window.startTour
  5802  _tourDemoThumb
  5807  _tourDemoData
  5823  _tourAddDemoCard
  5842  _tourRemoveDemo
  5849  _tourOpenDemoModal
  5869  _showTourStepAt
  5902  _isTourTargetVisible
  5908  _positionTourStep
  5950  window.nextTourStep
  5954  window.prevTourStep
  5958  window.skipTour
  5962  endTour
  5973  _markWhatsNewSeen
  5982  maybePromptAddSource
  6009  window.closeAddSourcePrompt
  6010  window.confirmAddSourcePrompt
  6015  maybeAutoStartTour
  6024  _staticCommands
  6038  _navCommands
  6054  _fileCommands
  6069  _tagCommands
  6090  _filamentCommands
  6104  _slicerProfileCommands
  6118  _loadCommandPaletteCaches
  6133  _filterAndScore
  6141  _rebuildCommandResults
  6188  _highlightSelectedCommand
  6195  _executeCommand
  6202  window.openCommandPalette
  6212  window.closeCommandPalette
  6235  _loadDashboardPrinters
  6283  _stopDashboardCameras
  6292  _renderDashboardCameras
  6340  _ensureModal
  6354  _closeCameraPopup
  6360  openCameraPopup
  6395  openCameraPicker
  6431  _loadDashboardHistory
  6460  _ensureLowStockThresholds
  6477  _isLowStockUI
  6484  loadLowStockSettings
  6497  window.saveLowStockSettings
  6526  _loadDashboardStock
  6576  _restockKeyOf
  6580  window.toggleRestockFlag
  6597  _loadDashboardRestock
  6649  _restockLabel
  6654  window.restockOrder
  6661  window.restockSnooze
  6681  _recentAdded
  6682  _recentRank
  6683  _recentFilesTop
  6684  _recentSignature
  6685  _recentTrackNewFiles
  6702  _loadDashboardRecentFiles
  6734  showToast
  6752  showProgressToast
  6780  postFormWithProgress
  6802  showUndoToast
  6848  showGenericUndoToast
  6944  checkSpoolmanAutoDiscovery
  6976  checkSlicerDefaultDiscovery
  6986  showSlicerDefaultPopup
  7062  checkAccountsStatusOnStartup
  7097  startAutoFileMonitor
  7136  escapeHtml
  7142  escapeJs
  7152  formatSize
  7158  openLinksModal
  7195  openModal
  7201  loadSourceSuggestions
  7248  closeModal
  7256  pickPhoto
  7293  loadFileMetadata
  7304  addSource
  7323  loadRemoteInstances
  7340  discoverRemoteInstances
  7372  addDiscoveredRemoteInstance
  7380  _renderRemoteInstances
  7404  copyLocalPeerKey
  7413  openAddRemoteInstanceModal
  7458  pingRemoteInstance
  7475  deleteRemoteInstance
  7487  sendFileToRemoteInstance
  7505  _openSendToInstancePicker
  7537  _doSendToRemoteInstance
  7541  _sendToRemoteInstanceNow
  7557  _openRemoteFolderPicker
  7647  loadSources
  7659  renderSources
  7670  window.openSourceTypes
  7684  window.toggleAllSourceTypes
  7689  window.saveSourceTypes
  7714  window.editSourceName
  7725  showConfirmModal
  7738  deleteSource
  7769  _kickFileAnalysis
  7780  loadFiles
  7855  pollScanProgress
  7928  updateScanBadge
  7946  showScanBadge
  7966  hideScanBadge
  7978  updateFooterCounts
  8003  _detailSortFn
  8023  _folderFilesSort
  8028  _headerSortValue
  8032  refreshFilePrintColumns
  8055  _detailDate
  8060  _detailDuration
  8077  buildDetailsHeader
  8106  applySorting
  8142  _applyThumbPausedUI
  8156  toggleThumbPause
  8167  startThumbProgressMonitor
  8239  _applySourceMap
  8249  _markNetworkSourcesDown
  8255  loadSourceStatus
  8277  _sourceStateHtml
  8281  _refreshSourceBadges
  8291  _loadDashboardSources
  8299  _renderDashboardSources
  8345  _fileInfoFetchMeta
  8365  _fileInfoLoadCostSettings
  8386  window.openFileInfoModal
  8693  renderFileCard
  8786  window.toggleSelectionMode
  8801  window.toggleFileSelection
  8823  window.selectAllFiles
  8829  updateSelectionCount
  8835  _stockConfirmMessage
  8839  _batchSpoolStep
  8909  _slicerBatchPost
  8923  window.sendSelectedToSlicer
  8950  window.deleteSelectedFiles
  8993  _pollRegeneratedThumbs
  9037  window.regenSelectedThumbnails
  9070  buildLibraryEmptyStateHTML
  9100  _libFolderCollapsed
  9101  _libFolderSave
  9121  renderFiles
  9181  buildFolderBlock
  9205  armMoreSentinel
  9232  renderChunk
  9272  window._libRenderEnsure
  9288  startPendingThumbPolling
  9334  startThumbnailGeneration
  9340  processBatch
  9381  updateFileThumbnail
  9405  startThumbAutoRefresh
  9441  startThumbFailureMonitor
  9462  showThumbSummaryModal
  9515  loadTags
  9526  renderTagFilters
  9537  updateSidebarCounts
  9551  openTagModal
  9554  openTagManagerModal
  9613  createGlobalTag
  9644  applyTagsToFile
  9673  openBulkTagModal
  9690  openBulkRenameModal
  9709  _toggleBulkRenameFields
  9715  _computeBulkRenameName
  9743  window.updateBulkRenamePreview
  9765  window.applyBulkRename
  9811  applyTagsToSelection
  9841  window.deleteTag
  9869  window.editTag
  9894  updateThingiverseFooterStatus
  9901  _fillDownloadSources
  9917  loadDownloadSources
  9940  openDownloadModal
  9953  chooseDownloadFiles
  9995  handleDownload
 10023  startDownload
 10074  createDownloadToast
 10087  updateDownloadToast
 10104  removeDownloadToast
 10114  reorganizeDownloadToasts
 10125  cancelDownload
 10138  window.openCreateFolderModal
 10279  window.browseDownloadLocation
 10293  _filterByAdvancedFilters
 10311  applyFilters
 10331  toggleAstuceSubmenu
 10344  openFiltersModal
 10364  applyFiltersFromModal
 10402  resetFilters
 10444  renderSmartCollections
 10460  window.toggleSmartCollection
 10467  _loadSavedFilters
 10475  _persistSavedFilters
 10479  renderSavedFiltersList
 10496  window.saveCurrentFilterSet
 10518  window.applySavedFilterSet
 10541  window.deleteSavedFilterSet
 10547  renderFilterTagsModal
 10568  openFileWith
 10594  _fillPrinterSlicerSelect
 10607  _slicerLabelFor
 10612  _refreshSlicerPrinterHint
 10634  sendToSlicer
 10653  _loadSlicerQuickEstimate
 10694  _runPrePrintCheck
 10718  _loadProcessProfileSelect
 10756  _spoolDotHex
 10760  _spoolDotGradient
 10767  _spoolDotStyle
 10774  _slicerSpoolRefresh
 10800  _slicerSpoolRenderOptions
 10809  window.filterSlicerSpools
 10812  _loadSlicerSpoolBox
 10845  window.onSlicerSpoolChange
 10872  recenterViewerCamera
 10881  disposeViewer3D
 10941  _sourceUnavailableReason
 10959  showSourceUnavailablePopup
 10982  open3DViewer
 10999  sendViewerFileToSlicer
 11007  updatePlateNavUI
 11024  goToPlate
 11032  close3DViewer
 11057  makeAxisLabelSprite
 11079  buildAxisGizmo
 11103  _getViewerOrientationMatrix
 11115  setViewerOrientation
 11145  computeOverhangVertexColors
 11188  _scoreMeshOrientation
 11238  computeOrientationSuggestions
 11270  suggestBestOrientation
 11307  _explainOrientationSuggestion
 11333  _applySuggestedOrientation
 11344  toggleOverhangView
 11356  _viewerLiftRGB
 11363  _viewerLiftColorArray
 11374  _syncViewerColorAttr
 11382  _createViewerRenderer
 11402  load3DModel
 11579  loadSlicerSettings
 11619  _profileTypeMeta
 11627  loadSlicerProfiles
 11642  showSlicerAutoImportPopup
 11688  filterSlicerProfiles
 11693  filterSlicerProfilesByType
 11698  _populatePrinterSelects
 11724  _populateMaterialSelects
 11759  renderSlicerProfiles
 11832  reassignSlicerProfilePrinter
 11846  confirmSlicerProfileMatch
 11850  reassignSlicerProfileType
 11865  importSlicerProfiles
 11890  _confirmSlicerImportWithoutPrinters
 11903  window.openSlicerProfileFilePicker
 11911  window.openSlicerImportAssignModal
 11935  confirmSlicerImportAssign
 11985  autoDetectSlicerProfiles
 12014  importSlicerProfileJson
 12042  saveSlicerProfilesWatchDir
 12076  refreshSlicerProfiles
 12100  deleteSlicerProfile
 12119  _t3
 12127  requestProfileRecommendation
 12165  _fmtDurationSec
 12173  renderProfileSuggestions
 12212  _useSuggestedProfile
 12231  _refineSuggestionTime
 12266  renderProfileRecommendation
 12296  openNestingModal
 12309  runNesting
 12342  renderNestingPreview
 12378  requestBatchProfileRecommendation
 12417  sendNestedPlateToSlicer
 12424  _hexToRgb
 12428  _shadeColor
 12435  applyCustomAccent
 12442  clearCustomAccent
 12448  _getPaletteId
 12453  _getCustomColors
 12461  _saveCustomColors
 12467  applyCustomColors
 12472  _syncThemeColorMeta
 12478  applyPalette
 12485  _rgb2hsl
 12496  _hsl2hex
 12502  _paletteFromPixels
 12527  _buildPalette
 12545  _getMatchedPalette
 12552  _isMatchedActive
 12557  _applyMatchedPalette
 12564  _syncMatchedCard
 12575  _matchColorsToBackground
 12598  _cssColorToHex
 12608  _currentBgUrl
 12614  _getBgOpts
 12622  _bgFocusX
 12632  applyBackgroundImage
 12655  _downscaleImageToDataUrl
 12671  setBackgroundImageFromFile
 12685  resetBackgroundImage
 12689  removeBackgroundImage
 12694  refreshBackgroundControls
 12706  _wireBackgroundControls
 12731  buildThemeEditor
 12855  refreshThemeEditor
 12873  applyTheme
 12883  applyFabricant
 12886  initSettings
 12970  _accordIsPopup
 12973  _accordPopupKey
 12974  _accordClosePopup
 12984  _accordOpenPopup
 12997  toggleAccord
 13024  normalizeSpoolmanUrl
 13039  saveSpoolmanUrl
 13065  loadSpoolmanSettings
 13089  deleteSpoolmanUrl
 13113  loadOllamaSettings
 13141  applyAiEnabledUI
 13171  applyOrientationSuggestAiState
 13180  applyProfileRecommendAiState
 13192  applySosprintAiState
 13205  toggleAiEnabled
 13224  applyAutoScanUI
 13232  toggleAutoScanEnabled
 13251  saveAutoScanInterval
 13274  loadAutoScanSettings
 13288  loadThumbColorSetting
 13299  loadThumbPerfSetting
 13309  window.applyThumbPerf
 13322  _syncSplashTheme
 13340  _thumbIsManual
 13341  _syncThumbColorControls
 13349  window.setThumbManual
 13361  _followThumbColor
 13373  resetThumbColor
 13380  applyThumbColor
 13413  loadManualInventorySettings
 13425  toggleManualInventoryEnabled
 13451  applyLaunchAtStartupUI
 13460  toggleLaunchAtStartup
 13486  toggleLaunchMinimized
 13508  loadStartupSettings
 13538  formatCost
 13544  applyCurrencySymbols
 13550  _sourceLabelFor
 13557  renderSpoolsList
 13588  loadCostSpoolsFromInventory
 13622  updateSpoolPrice
 13629  setDefaultSpool
 13636  applyCommercialFlag
 13649  window.onCommercialToggle
 13659  onSettingsPrinterPowerSelectChange
 13669  loadPrintCostSettings
 13705  savePrintCostSettings
 13771  _renderQuoteLogoPreview
 13794  _fillQuoteSettingsForm
 13810  onQuoteLogoSelected
 13839  removeQuoteLogo
 13845  window.fillQuoteTermsDefault
 13847  saveQuoteSettings
 13888  toggleOllamaGuide
 13895  copyOllamaCmd
 13906  copyOllamaGuideCmd
 13912  ollamaErrorMessage
 13926  _aiProviderInfo
 13930  loadAiProviderSettings
 13941  refreshAiProviderUI
 13973  onAiProviderChange
 14003  saveAiProviderKey
 14024  deleteAiProviderKey
 14038  saveAiProviderModel
 14051  _aiCloudStatus
 14061  listAiProviderModels
 14081  testAiProvider
 14105  testOllamaConnection
 14155  recommendOllamaModel
 14221  saveOllamaSettings
 14237  ollamaAutoTag
 14298  ollamaAddSuggestedTag
 14343  mergeSosprintHypotheses
 14353  getSosprintFormValues
 14364  _sosprintSettingsMode
 14369  _sosprintProfileState
 14373  updateSosprintSettingsVisibility
 14387  getSosprintPrintSettings
 14412  loadSosprintProfiles
 14436  onSosprintProfileChange
 14452  onSosprintProfileStateChange
 14456  setSosprintPrintSettings
 14488  setSosprintPhoto
 14514  clearSosprintPhoto
 14586  runSosprintDiagnosis
 14731  renderSosprintSuspects
 14760  renderSosprintQuestionStep
 14788  resetSosprintInvestigation
 14798  resetSosprintResolveBox
 14924  loadSosprintHistory
 14973  resumeSosprintConversation
 15037  deleteSosprintConversation
 15241  getSpoolmanUrl
 15252  loadSpoolmanPage
 15320  loadSpoolmanServer
 15356  loadManualSpoolInventory
 15390  _manualSpoolFilterValue
 15398  _manualSpoolFilterState
 15407  _populateManualSpoolFilterOptions
 15427  _applyManualSpoolFiltersAndSort
 15451  _bindManualSpoolFilterListeners
 15477  renderManualSpoolGrid
 15485  _renderManualSpoolCards
 15579  openSpoolInventoryModal
 15662  saveSpoolInventoryEntry
 15697  openSpoolImportModal
 15730  previewSpoolImport
 15766  confirmSpoolImport
 15788  toggleArchiveManualSpool
 15801  deleteManualSpoolFromInventory
 15818  _tf
 15824  applyRoleUI
 15844  _extrasGetPrinters
 15853  _extrasPrinterOptions
 15858  _extrasNumInput
 15862  _initSpoolDetailExtras
 15878  _extrasFmtDate
 15882  _loadSpoolDrying
 15893  _dryPost
 15907  _renderSpoolDrying
 15980  _calibSummary
 15992  _loadSpoolCalib
 16005  _renderSpoolCalib
 16065  _loadSlicerCalibBox
 16094  _partCatLabel
 16099  openPartsModal
 16129  loadParts
 16177  _partsShowForm
 16212  _maintenancePartOptions
 16221  _maintenancePartOptionsHtml
 16227  _refreshMaintenancePartSelect
 16233  _handleMaintenanceResetPart
 16243  checkPartsLowAlerts
 16257  checkDryingDueAlerts
 16272  checkStellioExtrasAlerts
 16279  loadGuests
 16317  createGuest
 16335  _prePrintWarningHtml
 16360  _pushShowProviderFields
 16365  loadPushSettings
 16380  _collectPushSettings
 16390  savePushSettings
 16398  testPush
 16408  _collectMqttSettings
 16424  loadMqttSettings
 16444  refreshMqttStatus
 16456  saveMqttSettings
 16464  testMqtt
 16482  _reportFmtGrams
 16483  _reportFmtHours
 16484  _reportDelta
 16496  _reportTitle
 16500  _reportLoadFreq
 16503  _reportSaveFreq
 16505  _reportIso
 16506  _reportParseIso
 16508  _reportModel
 16534  _reportPeriodLabel
 16550  openMonthlyReport
 16600  _reportShift
 16612  loadReport
 16649  exportReportCsv
 16662  exportReport
 16700  _loadSpoolReport
 16736  loadModelUpdates
 16756  _renderModelUpdates
 16808  autoCheckModelUpdates
 16824  _detailFromSpoolman
 16849  _detailFromManual
 16868  _detailFromTigerTag
 16890  _typicalTempsFor
 16895  showSpoolDetailPopup
 17005  renderSpoolmanGrid
 17058  updateAccountBadge
 17074  showAccountKeyConfigured
 17080  showAccountKeyInput
 17101  saveAccountKey
 17126  nexprintBrowserLogin
 17172  platformBrowserLogin
 17222  makerWorldStep1
 17252  makerWorldStep2
 17274  makerWorldReset
 17284  makerWorldShowLogin
 17292  makerWorldOnConnected
 17309  makerWorldDisconnect
 17325  tigerTagAutoDetectStudio
 17351  tigerTagPasswordLogin
 17380  loadTigerTagStudioDir
 17389  saveTigerTagStudioDir
 17420  tigerTagOnConnected
 17432  tigerTagShowLogin
 17440  tigerTagDisconnect
 17457  loadTigerTagSpools
 17476  startTigerTagAutoRefresh
 17491  _materialRank
 17506  _materialSections
 17528  _observeMaterialGrid
 17539  _fitMaterialBodies
 17573  _spoolGroupKey
 17577  _spoolGroupBadge
 17585  _openSpoolGroupPopup
 17611  _deleteSpoolFromGroup
 17627  renderTigerTagGrid
 17678  loadAccountBadges
 17725  setupNavDragAndDrop
 17762  getNavOrderFromList
 17765  applyNavOrderToSidebar
 17773  applyNavOrderToList
 17781  onNavOrderChanged
 17795  loadNavOrder
 17818  setupEventListeners
 17878  loadSecurityQuestionFor
 17959  showRecoveryCodeModal
 18019  updateHeaderVisibilityForPage
 18056  resetGlobalSearch
 18121  openMobileSidebar
 18126  closeMobileSidebar
 18131  toggleMobileSidebar
 18161  setPluginUpdatesBadge
 18173  refreshPluginUpdatesBadge
 18190  applyLibraryView
 18250  _uploadDroppedFiles
 18287  window.__stellioHandleDroppedPaths
 18441  handleFilePicker
 18476  rebuildFilteredFiles
 18507  _photoErr
 18518  _photoResize
 18526  _photoRefreshIndex
 18548  window._photoIndexCtl
 18553  window.openPhotoSearch
 18614  cancelSemanticSearch
 18636  isSemanticQuery
 18644  setSearchMode
 18669  runSemanticSearch
 18746  handleSearchInput
 18795  clearSearchInput
 18807  getRecentSearches
 18815  saveRecentSearch
 18824  removeRecentSearch
 18829  clearRecentSearches
 18833  renderRecentSearchesDropdown
 18871  setupRecentSearches
 18900  openMobileSearch
 18905  closeMobileSearch
 18913  toggleNavItem
 19004  _openInPcSlicer
 19026  _confirmSendToSlicer
 19187  window.selectFolderFiles
 19204  updateFolderSelectionBar
 19225  window.sendFolderSelectionToSlicer
 19235  window.clearFolderSelection
 19246  window.testFolderFiles
 19247  window.testBatchSend
 19248  window.testBatchPreview
 19266  loadRepairFiles
 19287  _repairCountLabel
 19291  updateRepairHero
 19308  renderRepairFiles
 19326  scanUnanalyzedFiles
 19376  updateRepairBadge
 19384  showRepairDiff
 19429  window.repairFile
 19474  window.repairAndRegenThumb
 19523  loadConverterFiles
 19538  getConverterFilteredList
 19553  renderConverterFiles
 19585  window.toggleConverterFileSelection
 19593  updateConverterActionState
 19615  window.convertSingleFile
 19998  checkPrinterCompatibility
 20034  displayCompatibilityIndicator
 20084  window.addPrinter
 20178  window.loadBambuddyPrinters
 20199  window.editPrinter
 20266  window.loadStats
 20385  _getRatingReasonLabels
 20397  _renderHistoryCostBadge
 20411  toggleCostEditor
 20434  saveHistoryCost
 20470  _renderHistoryRatingBlock
 20493  _resetHistoryRating
 20508  toggleFailureReasonPicker
 20522  _onFailureReasonChange
 20535  confirmFailureRating
 20545  rateHistoryEntry
 20567  _populateHistoryPlatformFilter
 20580  window.applyHistoryFilters
 20584  window.resetHistoryFilters
 20596  _historyFilterParams
 20609  _historyWeekLabel
 20620  _renderHistoryPager
 20633  window.historyGoToWeek
 20639  window.loadHistory
 20754  _refreshHistoryDay
 20763  _historyTraceChip
 20771  _historyTraceButton
 20779  window.toggleHistoryDay
 20787  _checkHistoryFileExists
 20797  window.viewHistoryFile
 20805  window.reprintHistoryFile
 20814  loadDownloadHistory
 20860  _blinkFileCard
 20880  _resolveLibraryPath
 20890  window.goToFileInLibrary
 20958  window.clearDownloadHistory
 20970  window.deleteHistoryEntry
 20984  window.clearAllHistory
 21001  loadPrinters
 21012  formatDuration
 21022  renderPrinters
 21076  _setupPrinterCardCameras
 21094  _startPrinterCardCamera
 21111  _stopPrinterCardCamera
 21124  _isResin
 21125  _printerOfflineLogoHtml
 21131  _setPrinterCardOffline
 21152  stopAllPrinterCardCameras
 21158  _costElecLabel
 21160  getPrinterIcon
 21168  _renderSpoolChips
 21195  _miniWidgetSuppressed
 21199  _applyMiniWidgetVisibility
 21211  _updateMiniPrinterWidget
 21238  window.dismissMiniPrinterWidget
 21244  window._openMiniWidgetTarget
 21254  _normalizePrintJobName
 21264  _findLibraryFileForPrintJob
 21279  _printJobThumbError
 21285  _updatePrinterCardJob
 21316  initAccountCardsCollapsible
 21345  refreshAllPrinters
 21432  _checkMaintenanceBadge
 21455  openMaintenanceModal
 21604  renderMaintenanceBrandRecommendations
 21627  onMaintenanceBrandChange
 21643  quickAddRecommendedTask
 21660  loadMaintenanceTasks
 21688  renderMaintenanceTasks
 21731  toggleEditMaintenanceTask
 21755  saveMaintenanceTaskEdit
 21779  addMaintenanceTask
 21803  resetMaintenanceTask
 21817  deleteMaintenanceTask
 21831  addManualHours
 21853  startMaintenanceDueChecker
 21859  checkMaintenanceDueGlobal
 21876  showMaintenanceAlertPopup
 21900  checkLowStockOnStartup
 21912  showLowStockToast
 21948  showLowStockListPopup
 21982  _openShopUrl
 21986  showLowStockShopPopup
 22124  openPrinterMonitor
 22148  initMonitorUI
 22210  fetchAndUpdateMonitor
 22217  updateMonitorUI
 22292  _formatPrinterFinishedAt
 22305  loadPrinterCamera
 22339  closePrinterMonitor
 22353  renderTempRow
 22362  refreshPrinterStatus
 22367  deletePrinter
 22385  window.openAddPrinterModal
 22402  _printerTypeLabel
 22407  window.discoverPrinters
 22447  window.applyDiscoveredPrinter
 22473  window.togglePrinterFields
 22522  window.manualCheckUpdate
 22858  window.showQuitConfirmation
 22905  loadAppVersion
 22931  onDiagnosticAccordToggle
 22946  refreshDebugSessionStatus
 22960  enableDebugSessionAndRestart
 22988  startDiagnosticConsolePoll
 22998  stopDiagnosticConsolePoll
 23004  pollDiagnosticConsole
 23039  _journalFolder
 23045  openJournalModal
 23051  loadJournal
 23082  undoJournalEntry
 23094  _loadDashboardHealth
 23115  openHealthAlertsPopup
 23149  _trashKindLabel
 23153  _trashLeft
 23159  _trashSub
 23168  _fetchTrashItems
 23177  _updateTrashBadge
 23183  refreshTrashBadge
 23189  showTrashedToast
 23204  _loadDashboardTrash
 23224  _trashRefreshViews
 23233  restoreTrashItem
 23249  window.restoreTrashBatch
 23251  purgeTrashItem
 23264  emptyTrash
 23277  saveTrashRetention
 23285  openTrashModal
 23291  loadTrashModal
 23320  _loadDashboardChangelog
 23341  _healthDuration
 23346  _healthRows
 23368  refreshDiagnosticHealth
 23389  copyDiagnosticHealth
 23407  cancelIntegrityCheck
 23413  cancelThumbQueue
 23425  clearDiagnosticConsole
 23431  exportDiagnosticLogs
 25347  _applyCostSpoolSelection
 25359  _applyCostPrinterSelection
 26252  _isHiddenPlatePath
 26256  projectFileThumb
 26267  window.openProjectFile3D
 26282  window.openProjectFileInSlicer
 26288  refreshProjectsViews
 26297  _pickerShowError
 26303  _pickerClearError
 26315  renderProjectsGrid
 26351  window.setProjectsFilter
 26358  loadProjects
 26378  renderProjectCard
 26412  window.openProjectFormModal
 26456  window.saveProjectForm
 26494  window.deleteProjectConfirm
 26508  window.openProjectDetailModal
 26532  _gcodeItemHtml
 26562  window.openProjectGcodeInSlicer
 26575  window.downloadProjectGcode
 26601  _projectGcodeSectionHtml
 26614  window.uploadProjectGcodes
 26635  window.openFileGcodesModal
 26657  _renderFileGcodes
 26675  window.uploadFileGcodes
 26696  window.deleteFileGcode
 26706  window.saveProjectGcodeNotes
 26714  window.deleteProjectGcode
 26723  refreshProjectDetail
 26777  _scheduleProjectDetailRefresh
 26806  window.updateProjectFileQty
 26826  window.setProjectFileNeeded
 26841  window.removeProjectFile
 26855  window.openProjectFilePicker
 26862  window.openAddToProjectModal
 26941  window.openProjectFormForFile
 26948  window.confirmAddFileToProjects
 26968  window.confirmAddFilesToProject
 26989  window.openSelectionProjectModal
 27022  window.selectionOpenNewProject
 27029  window.selectionOpenExistingProjectList
 27058  window.confirmSendSelectionToProjects
 27080  _detectMobileBrowserContext
 27095  _renderPwaBrowserHint
 27127  window.openRemoteQRModal
 27133  window.openApkQRModal
 27155  window.copyApkDownloadUrl
 27166  window.setQrFormat
 27178  _loadQrCode
 27211  window.toggleRemoteAccessEnabled
 27238  window.loadRemoteAccess
 27317  window.saveFixedRemoteAccess
 27349  window.disableFixedRemoteAccess
 27370  window.saveCustomRemoteAccess
 27403  window.disableCustomRemoteAccess
 27424  window.copyRemoteUrl
 27567  suggestBedSize
 27577  applyBedSizeSuggestion
 27604  _reportRoundRect
 27608  _reportFit
 27614  _reportLoadImage
 27622  _renderPrintReportCanvas
 27714  window.openPrintReport
 27774  _workshopStatusInfo
 27781  _workshopTileHtml
 27808  _workshopRefresh
 27830  _workshopTick
 27834  _workshopKeepAwake
 27837  window.openWorkshopMode
 27894  window.onPrinterMeterKindChange
 27907  _collectMeterConfig
 27920  _fillMeterFields
 27933  window.testPrinterMeter
 27964  _refreshMeters
 27981  _startMeterPolling
 27986  window.openEnergyModal
 28006  _renderEnergy
 28039  window.deleteEnergySession
 28048  _fmtBytes
 28049  window.openTimelapseModal
 28069  _renderTimelapseList
 28104  window.saveTimelapseInterval
 28112  window.deleteTimelapse
 28120  loadTimelapsesPage
 28149  window.openStatusLinksModal
 28218  _acctCollapsedState
 28219  _acctSaveCollapsed
 28220  _acctResetOpen
 28222  refreshAcctModelsNav
 28249  _acctDate
 28255  _acctCard
 28283  loadAcctModels
 28329  _acctDestPopup
 28406  _acctDownloadUrls
 28468  runAcctDiagnostic
 28492  loadPrintablesAccount
 28504  savePrintablesAccount
 28517  disconnectPrintables
 28527  exportSpoolTag
 28540  _ofdLoadStatus
 28564  _ofdSearch
 28590  _ofdAdd
 28605  _ofdRefresh
 28617  _ofdImportFile
 28632  _optPick
 28651  _optImport
 28666  _ofdTab
 28677  openFilamentCatalogModal
 28853  _fetchPrintedFiles
 28859  _printedBaseName
 28860  _printedBadges
 28867  _printedWhen
 28872  removePrintedFile
 28888  loadPrintedPage
 28895  renderPrintedPage
 28939  _loadDashboardPrinted
 29030  runMerge3mf
 29106  _refreshLicenseBadge
 29120  _initLicenseBadge
 29196  _getUsageProfile
 29197  applyUsageProfile
 29381  window.StellioServerSlice
 29527  window.StellioExt
 29879  _collapseAllSections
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

### `interface/suite.js` (40 fonctions de premier niveau)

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
  1120  refreshSvgLibNav
  1129  svglFiltered
  1134  svglCard
  1144  svglPaint
  1154  svglOpenInPlugin
  1161  svglEditName
  1181  svglEditTags
  1337  serverEdition
  1339  build
  1342  addReset
  1357  show
  1372  onShow
  1381  onShowPlugins
  1390  open
  1406  pvTheme
  1411  pvPost
  1412  pvApi
  1460  busyRunning
  1490  openPluginView
  1506  paintPluginNav
  1512  refreshPluginNav
  1521  wirePluginNav
  1533  applyHostFeatures
  1559  registerTab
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
| `de.json` | 4284 |
| `en.json` | 4284 |
| `es.json` | 4284 |
| `fr.json` | 4284 |
| `it.json` | 4284 |
| `ja.json` | 4284 |
| `pt.json` | 4284 |
| `zh.json` | 4284 |

## 8. Autres dossiers

| Dossier | Contenu | Fichiers |
|---|---|---|
| `tests/` | tests Pytest (API, navigateur avec Playwright) et vérifications du relais en Node (`*.mjs`) | 138 |
| `tools/` | outils de maintenance (génération de cartes, signature de plugins, notes de version, démarrage à blanc) | 446 |
| `sdk/` | SDK Python et JavaScript de l'API publique | 15 |
| `browser-extension/` | extension « Envoyer vers Stellio » (Chrome, Edge, Firefox) | 9 |
| `relay/` | relais Cloudflare Worker des signalements (issues GitHub) et nettoyage des pièces jointes | 5 |
| `apk-src/` | application Android compagnon (Java) | 22 |
| `packaging/` | lanceur et fichiers de construction des installateurs | 3 |
| `docs/` | documentation (architecture, sécurité, API, plugins, confidentialité, traductions du README) | 266 |
| `.github/` | workflows de construction, de signature et de publication | 11 |

Tests : 127 fichiers `tests/test_*.py`. Instantané des routes : `docs/routes.json` (`python tests/route_contract.py --update` après un ajout de route).
