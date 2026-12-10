# CODEMAP — Stellio v1.3.3

Carte de navigation du code, **générée** par `tools/gen_codemap.py` (numéros de ligne exacts pour cette version). Ne pas la modifier à la main : relancer le script. L'ancienne carte rédigée à la main (jusqu'à la 1.0.7, numéros de ligne périmés) est conservée dans `docs/CODEMAP-historique.md`.

## 1. Vue d'ensemble

| Élément | Fichier | Lignes |
|---|---|---|
| Serveur Flask (routes, base SQLite, services) | `main.py` | 29692 |
| Interface (une seule page) | `interface/index.html` | 5919 |
| Logique de l'interface | `interface/script.js` | 29429 |
| Styles | `interface/style.css` | 11142 |

- Version : `CURRENT_VERSION = "1.3.3"` (`main.py` l.21385).
- Pas de framework front : les pages sont des `<div class="page" id="page-*">` affichées/masquées, les fenêtres ont l'id `modal-*`.
- Toutes les chaînes de l'interface passent par l'i18n (`languages/*.json`, `data-i18n` / `I18N.t`).

## 2. `main.py` — routes

| Ligne | Méthodes | Chemin | Fonction |
|---|---|---|---|
| 9176 | POST | `/api/files/analyze` | `api_analyze_file` |
| 9268 | GET | `/` | `index` |
| 9268 | GET | `/index.html` | `index` |
| 9273 | GET | `/script.js` | `ui_script` |
| 9278 | GET | `/paged.js` | `ui_paged_script` |
| 9283 | GET | `/v113.js` | `ui_v113_script` |
| 9289 | GET | `/planning.js` | `ui_planning_script` |
| 9296 | GET | `/suite.js` | `suite_js` |
| 9301 | GET | `/assistant.js` | `ui_assistant_script` |
| 9306 | GET | `/api_tokens.js` | `ui_api_tokens_script` |
| 9311 | GET | `/loginlog.js` | `ui_loginlog_script` |
| 9316 | GET | `/trace.js` | `ui_trace_script` |
| 9320 | GET | `/management.js` | `ui_management_script` |
| 9324 | GET | `/filament_tags.js` | `ui_filament_tags_script` |
| 9329 | GET | `/style.css` | `ui_style` |
| 9334 | GET | `/sw.js` | `ui_service_worker` |
| 9394 | GET | `/api/auth/first-launch` | `api_first_launch` |
| 9428 | POST | `/api/auth/register` | `api_register` |
| 9476 | POST | `/api/auth/login` | `api_login` |
| 9518 | POST | `/api/auth/logout` | `api_logout` |
| 9525 | GET | `/api/auth/me` | `api_me` |
| 9532 | GET | `/api/auth/guests` | `api_guests_list` |
| 9547 | POST | `/api/auth/guests` | `api_guests_create` |
| 9571 | PUT | `/api/auth/guests/<int:guest_id>` | `api_guests_update` |
| 9592 | DELETE | `/api/auth/guests/<int:guest_id>` | `api_guests_delete` |
| 9608 | GET | `/api/auth/security-question` | `api_get_security_question` |
| 9626 | POST | `/api/auth/recovery-code/regenerate` | `api_regenerate_recovery_code` |
| 9646 | POST | `/api/auth/reset-with-recovery` | `api_reset_with_recovery` |
| 9691 | GET | `/api/app-config` | `api_app_config` |
| 9701 | GET | `/api/sources` | `api_get_sources` |
| 9780 | GET | `/api/sources/status` | `api_sources_status` |
| 9834 | GET | `/api/sources/suggestions` | `api_source_suggestions` |
| 9886 | POST | `/api/sources` | `api_add_source` |
| 9928 | POST | `/api/sources/drop` | `api_add_sources_from_drop` |
| 9999 | POST | `/api/files/upload-drop` | `api_upload_dropped_files` |
| 10079 | PUT | `/api/sources/<int:source_id>` | `api_update_source` |
| 10132 | DELETE | `/api/sources/<int:source_id>` | `api_delete_source` |
| 10206 | GET | `/api/accounts` | `api_get_accounts` |
| 10224 | GET | `/api/accounts/<platform>` | `api_get_account` |
| 10247 | GET | `/api/accounts/<platform>/key` | `api_get_account_key` |
| 10271 | POST | `/api/accounts/thingiverse/validate` | `validate_thingiverse_account` |
| 10358 | POST | `/api/accounts` | `api_save_account` |
| 10536 | POST | `/api/accounts/nexprint/browser-login` | `api_nexprint_browser_login` |
| 10619 | GET | `/api/accounts/nexprint/browser-login/status` | `api_nexprint_browser_login_status` |
| 10791 | POST | `/api/accounts/<platform>/browser-login` | `api_platform_browser_login` |
| 10898 | GET | `/api/accounts/<platform>/browser-login/status` | `api_platform_browser_login_status` |
| 10907 | POST | `/api/accounts/printables` | `api_save_printables_account` |
| 10931 | DELETE | `/api/accounts/<platform>` | `api_delete_account` |
| 11005 | GET | `/api/file/mesh` | `api_file_mesh` |
| 11144 | GET | `/api/file/plate-count` | `api_file_plate_count` |
| 11381 | POST | `/api/files/split-plates` | `api_split_plates` |
| 11460 | GET | `/api/files/split-plates/<job_id>` | `api_split_plates_status` |
| 11471 | POST | `/api/files/split-plates/<job_id>/cancel` | `api_split_plates_cancel` |
| 11629 | POST | `/api/ui/activity` | `api_ui_activity` |
| 11638 | GET | `/api/thumb` | `api_get_thumb` |
| 11813 | GET | `/api/thumb/failures` | `api_thumb_failures` |
| 11825 | POST | `/api/thumb/check` | `api_check_thumb` |
| 11968 | GET | `/api/journal` | `api_journal_list` |
| 11998 | POST | `/api/journal/undo` | `api_journal_undo` |
| 12041 | POST | `/api/thumb/cancel` | `api_thumb_cancel` |
| 12067 | GET | `/api/thumb/progress` | `api_thumb_progress` |
| 12106 | POST | `/api/thumb/pause` | `api_thumb_pause` |
| 12117 | GET | `/api/thumb/summary` | `api_thumb_summary` |
| 12127 | POST | `/api/thumb/generate-now` | `api_generate_thumb_now` |
| 12166 | POST | `/api/thumb/regen-batch` | `api_regen_thumb_batch` |
| 12207 | POST | `/api/analysis/run` | `api_analysis_run` |
| 12215 | POST | `/api/files/analyze-now` | `api_analyze_now` |
| 12227 | GET | `/api/tags` | `api_get_tags` |
| 12239 | POST | `/api/tags` | `api_create_tag` |
| 12263 | PUT | `/api/tags/<int:tag_id>` | `api_update_tag` |
| 12288 | DELETE | `/api/tags/<int:tag_id>` | `api_delete_tag` |
| 12306 | POST | `/api/tags/restore` | `api_restore_tag` |
| 12331 | POST | `/api/files/tags` | `api_assign_tags` |
| 12359 | POST | `/api/files/tags/bulk-add` | `api_assign_tags_bulk_add` |
| 13106 | GET | `/api/files/print-columns` | `api_file_print_columns` |
| 13227 | GET | `/api/files/summary` | `api_files_summary` |
| 13256 | POST | `/api/files/lookup` | `api_files_lookup` |
| 13288 | GET | `/api/files` | `api_get_files` |
| 13491 | GET | `/api/files/changes` | `api_check_changes` |
| 13531 | POST | `/api/files/invalidate-cache` | `api_invalidate_cache_route` |
| 13537 | GET | `/api/scan/status` | `api_scan_status` |
| 13543 | GET | `/api/scan/delta` | `scan_delta` |
| 13564 | POST | `/api/files/share` | `api_create_share_link` |
| 13600 | GET | `/api/slicer-fetch/<token>/<path:fname>` | `slicer_fetch_file` |
| 13632 | GET | `/share/<token>` | `download_shared_file` |
| 13679 | GET | `/api/peer/handshake` | `api_peer_handshake` |
| 13689 | POST | `/api/peer/receive-file` | `api_peer_receive_file` |
| 13922 | POST | `/api/files/open-with` | `api_open_file_with` |
| 13961 | GET | `/api/files/exists` | `api_file_exists` |
| 14019 | POST | `/api/files/restore-batch` | `api_restore_trash_batch` |
| 14100 | POST | `/api/files/rename` | `api_rename_file` |
| 14169 | GET | `/api/files/duplicates` | `api_find_duplicates` |
| 14283 | GET | `/api/files/duplicates/similar` | `api_find_similar_duplicates` |
| 14380 | GET | `/api/stats` | `api_get_stats` |
| 14522 | GET | `/api/print-history` | `api_get_print_history` |
| 14627 | DELETE | `/api/print-history/<int:entry_id>` | `api_delete_print_history` |
| 14645 | DELETE | `/api/print-history/clear` | `api_clear_print_history` |
| 14685 | POST | `/api/print-history/manual` | `api_manual_print_history` |
| 14785 | GET | `/api/printed-files` | `api_printed_files` |
| 14809 | DELETE | `/api/print-history/by-file` | `api_print_history_delete_by_file` |
| 14874 | POST | `/api/print-history/sent` | `api_print_history_mark_sent` |
| 14903 | GET | `/api/print-history/by-file` | `api_print_history_by_file` |
| 14935 | POST | `/api/print-history/<int:entry_id>/rate` | `api_rate_print_history` |
| 14976 | POST | `/api/print-history/<int:entry_id>/cost` | `api_set_print_history_cost` |
| 15020 | GET | `/api/print-photos` | `api_get_print_photos` |
| 15050 | POST | `/api/print-photos` | `api_add_print_photo` |
| 15102 | GET | `/api/print-photos/<int:photo_id>/image` | `api_get_print_photo_image` |
| 15121 | PATCH | `/api/print-photos/<int:photo_id>` | `api_update_print_photo` |
| 15139 | DELETE | `/api/print-photos/<int:photo_id>` | `api_delete_print_photo` |
| 15160 | POST | `/api/browse-folder` | `api_browse_folder` |
| 15182 | POST | `/api/files/move` | `api_move_file` |
| 15276 | POST | `/api/files/decompress` | `api_decompress_archive` |
| 15341 | POST | `/api/archive/extract-entry` | `api_archive_extract_entry` |
| 15380 | POST | `/api/files/cleanup-archive` | `api_cleanup_archive` |
| 16334 | POST | `/api/slicer/pre-slice-estimate` | `api_request_slice_estimate` |
| 16379 | GET | `/api/slicer/pre-slice-estimate` | `api_get_slice_estimate` |
| 16626 | GET | `/api/slicer/process-profiles` | `api_slicer_process_profiles` |
| 16659 | POST | `/api/slicer/send` | `api_send_to_slicer` |
| 16857 | POST | `/api/slicer/send-batch` | `api_slicer_send_batch` |
| 16964 | POST | `/api/picker/folder` | `api_pick_folder` |
| 16984 | POST | `/api/picker/file` | `api_pick_file` |
| 17009 | POST | `/api/test-connection` | `api_test_connection` |
| 17105 | POST | `/api/download/create-folder` | `api_create_download_folder` |
| 17267 | GET | `/api/download/progress/<int:download_id>` | `api_download_progress` |
| 17282 | POST | `/api/download/cancel/<int:download_id>` | `api_download_cancel` |
| 17822 | POST | `/api/accounts/makerworld/login` | `makerworld_login_step1` |
| 17855 | POST | `/api/accounts/makerworld/verify` | `makerworld_login_step2` |
| 17884 | DELETE | `/api/accounts/makerworld/disconnect` | `makerworld_disconnect` |
| 18410 | POST | `/api/download/preview` | `api_download_preview` |
| 18455 | POST | `/api/download` | `api_download_file` |
| 19199 | GET | `/api/download-history` | `api_get_download_history` |
| 19216 | DELETE | `/api/download-history/clear` | `api_clear_download_history` |
| 19232 | GET | `/api/file/data` | `api_get_file_data` |
| 19288 | GET | `/api/model-notes` | `api_model_notes_get` |
| 19303 | PUT | `/api/model-notes` | `api_model_notes_put` |
| 19328 | GET | `/api/favorites` | `api_get_favorites` |
| 19348 | POST | `/api/favorites` | `api_toggle_favorite` |
| 19386 | GET | `/api/print-queue` | `api_get_print_queue` |
| 19404 | POST | `/api/print-queue` | `api_add_to_print_queue` |
| 19439 | DELETE | `/api/print-queue` | `api_remove_from_print_queue` |
| 19462 | POST | `/api/print-queue/reorder` | `api_reorder_print_queue` |
| 19486 | POST | `/api/presence/heartbeat` | `api_presence_heartbeat` |
| 19512 | GET | `/api/presence/active` | `api_presence_active` |
| 19540 | GET | `/api/notifications` | `api_get_notifications` |
| 19768 | POST | `/api/notifications` | `api_create_notification` |
| 19810 | POST | `/api/notifications/<int:notif_id>/read` | `api_mark_notification_read` |
| 19876 | GET | `/api/notifications/all` | `api_notifications_all` |
| 19909 | POST | `/api/notifications/clear-read` | `api_notifications_clear_read` |
| 19921 | POST | `/api/notifications/read-all` | `api_mark_all_notifications_read` |
| 19940 | DELETE | `/api/notifications/<int:notif_id>` | `api_delete_notification` |
| 19969 | GET | `/api/projects` | `api_get_projects` |
| 20011 | POST | `/api/projects` | `api_create_project` |
| 20044 | GET | `/api/projects/<int:project_id>` | `api_get_project` |
| 20090 | PUT | `/api/projects/<int:project_id>` | `api_update_project` |
| 20121 | DELETE | `/api/projects/<int:project_id>` | `api_delete_project` |
| 20157 | POST | `/api/projects/restore` | `api_restore_project` |
| 20190 | POST | `/api/projects/<int:project_id>/files` | `api_add_project_files` |
| 20224 | PUT | `/api/projects/<int:project_id>/files` | `api_update_project_file` |
| 20809 | GET | `/api/feedback/config` | `api_feedback_config` |
| 20818 | GET | `/api/system/modules` | `api_system_modules` |
| 21104 | GET | `/api/diagnostic/health` | `api_diagnostic_health` |
| 21116 | GET | `/api/logs/export` | `api_export_logs` |
| 21128 | POST | `/api/logs/export-native` | `api_export_logs_native` |
| 21161 | GET | `/api/logs/tail` | `api_logs_tail` |
| 21201 | GET | `/api/debug/session` | `api_debug_session_status` |
| 21207 | POST | `/api/debug/enable` | `api_debug_session_enable` |
| 21220 | GET | `/api/settings` | `api_get_settings` |
| 21255 | POST | `/api/settings/undo` | `api_undo_settings` |
| 21269 | POST | `/api/settings` | `api_save_settings` |
| 21409 | GET | `/api/suggestions` | `api_get_suggestions` |
| 21470 | GET | `/api/onboarding/status` | `api_onboarding_status` |
| 21504 | POST | `/api/onboarding/dismiss` | `api_onboarding_dismiss` |
| 21517 | GET | `/api/changelog/latest` | `api_changelog_latest` |
| 21543 | GET | `/api/changelog/recent` | `api_changelog_recent` |
| 21564 | POST | `/api/changelog/seen` | `api_changelog_seen` |
| 22087 | GET | `/api/update/check` | `api_check_update` |
| 22111 | GET | `/api/update/version` | `api_get_version` |
| 22120 | POST | `/api/update/download` | `api_download_update` |
| 22145 | POST | `/api/update/install` | `api_install_update` |
| 22161 | GET | `/api/printers` | `api_get_printers` |
| 22201 | POST | `/api/printers` | `api_add_printer` |
| 22263 | GET | `/api/printers/discover` | `api_discover_printers` |
| 22326 | GET | `/api/printers/<int:pid>/job-thumb` | `api_printer_job_thumb` |
| 22354 | GET | `/api/printers/<int:pid>/status` | `api_printer_status` |
| 22409 | POST | `/api/printers/<int:pid>/upload` | `api_printer_upload` |
| 22440 | PUT | `/api/printers/<int:pid>/brand` | `api_printer_set_brand` |
| 22464 | PUT | `/api/printers/<int:pid>/power` | `api_printer_set_power` |
| 22493 | GET | `/api/printers/<int:pid>/camera/stream` | `api_printer_camera_stream` |
| 22538 | PUT | `/api/printers/<int:pid>` | `api_edit_printer` |
| 22625 | DELETE | `/api/printers/<int:pid>` | `api_delete_printer` |
| 22747 | POST | `/api/bambuddy/printers` | `api_bambuddy_printers` |
| 22780 | GET | `/api/printers/<int:pid>/camera/bambuddy` | `api_printer_camera_bambuddy` |
| 23169 | GET | `/api/printers/<int:pid>/camera` | `api_printer_camera` |
| 23237 | GET | `/api/printers/<int:pid>/maintenance` | `api_printer_maintenance_list` |
| 23294 | POST | `/api/printers/<int:pid>/maintenance` | `api_printer_maintenance_create` |
| 23333 | POST | `/api/printers/maintenance/<int:task_id>/reset` | `api_printer_maintenance_reset` |
| 23373 | PUT | `/api/printers/maintenance/<int:task_id>` | `api_printer_maintenance_update` |
| 23412 | DELETE | `/api/printers/maintenance/<int:task_id>` | `api_printer_maintenance_delete` |
| 23430 | POST | `/api/printers/<int:pid>/hours/add` | `api_printer_add_hours` |
| 23456 | GET | `/api/printers/maintenance/due` | `api_printer_maintenance_due` |
| 23616 | POST | `/api/app/quit` | `api_quit_app` |
| 23635 | POST | `/api/app/save-cache` | `api_save_cache` |
| 23724 | POST | `/api/ollama/sos-print/questions` | `api_ollama_sos_print_questions` |
| 23823 | POST | `/api/ollama/sos-print/next-question` | `api_ollama_sos_print_next_question` |
| 24018 | POST | `/api/ollama/sos-print` | `api_ollama_sos_print` |
| 24280 | GET | `/api/sos-print/conversations` | `api_sos_print_conversations_list` |
| 24303 | GET | `/api/sos-print/conversations/<int:conv_id>` | `api_sos_print_conversation_get` |
| 24312 | DELETE | `/api/sos-print/conversations/<int:conv_id>` | `api_sos_print_conversation_delete` |
| 24340 | GET | `/api/sos-print/conversations/photo/<path:filename>` | `api_sos_print_conversation_photo` |
| 24362 | POST | `/api/sos-print/conversations/<int:conv_id>/photo` | `api_sos_print_conversation_add_photo` |
| 24387 | POST | `/api/sos-print/conversations/<int:conv_id>/resolve` | `api_sos_print_conversation_resolve` |
| 24419 | POST | `/api/sos-print/conversations/<int:conv_id>/reopen` | `api_sos_print_conversation_reopen` |
| 24429 | POST | `/api/ollama/semantic-search` | `api_ollama_semantic_search` |
| 24757 | POST | `/api/ollama/recommend-profile` | `api_ollama_recommend_profile` |
| 25008 | POST | `/api/nesting/arrange` | `api_nesting_arrange` |
| 25111 | POST | `/api/ollama/recommend-profile-batch` | `api_ollama_recommend_profile_batch` |
| 25264 | GET | `/api/ai/restock-check` | `api_ai_restock_check` |
| 25452 | GET | `/api/eco/estimate` | `api_eco_estimate` |
| 25607 | POST | `/api/accounts/tigertag/login` | `tigertag_password_login` |
| 25808 | POST | `/api/accounts/tigertag/auto-detect-studio` | `tigertag_auto_detect_studio` |
| 25875 | GET | `/api/filament/spools` | `api_filament_spools` |
| 26009 | GET | `/api/links` | `api_links` |
| 26152 | GET | `/api/filament/buy-links` | `api_filament_buy_links` |
| 26290 | GET | `/api/reports/monthly` | `api_report_monthly` |
| 26309 | GET | `/api/reports/period` | `api_report_period` |
| 26417 | POST | `/api/reports/export` | `api_report_export` |
| 26430 | POST | `/api/reports/export-native` | `api_report_export_native` |
| 26464 | GET | `/api/filament/spool-report` | `api_spool_report` |
| 26784 | POST | `/api/model-updates/check` | `api_model_updates_check` |
| 26798 | GET | `/api/model-updates` | `api_model_updates_list` |
| 26825 | POST | `/api/model-updates/<int:item_id>/dismiss` | `api_model_updates_dismiss` |
| 27451 | GET | `/api/filament/shop-availability` | `api_filament_shop_availability` |
| 27465 | GET | `/api/filament/low-stock` | `api_filament_low_stock` |
| 27627 | GET | `/api/filament/restock` | `api_filament_restock` |
| 27696 | POST | `/api/filament/restock/flag` | `api_filament_restock_flag` |
| 27723 | POST | `/api/filament/restock/snooze` | `api_filament_restock_snooze` |
| 27822 | POST | `/api/files/pre-print-check` | `api_pre_print_check` |
| 27904 | GET | `/api/filament/compatibility` | `api_filament_compatibility` |
| 27984 | GET | `/api/filament/printable-files` | `api_filament_printable_files` |
| 28034 | GET | `/api/filament/printable-now` | `api_filament_printable_now` |
| 28107 | GET | `/api/filament/tigertag` | `api_list_tigertag_spools` |
| 28306 | POST | `/api/filament/manual/import/preview` | `api_manual_spools_import_preview` |
| 28328 | POST | `/api/filament/manual/import` | `api_manual_spools_import` |
| 28444 | GET | `/api/slicers/installed` | `api_slicers_installed` |
| 28458 | GET | `/api/slicers/discover` | `api_slicers_discover` |
| 28492 | POST | `/api/slicers/discover/decline` | `api_slicers_discover_decline` |
| 28500 | GET | `/manifest.json` | `pwa_manifest` |
| 28535 | GET | `/api/network-info` | `api_network_info` |
| 28545 | GET | `/api/ping` | `api_ping` |
| 28768 | GET | `/api/qrcode` | `api_qrcode` |
| 28838 | GET | `/api/remote-access` | `api_remote_access` |
| 28848 | POST | `/api/remote-access/toggle` | `api_remote_access_toggle` |
| 28906 | POST | `/api/remote-access/custom` | `api_remote_access_custom` |
| 28928 | POST | `/api/remote-access/disable-custom` | `api_remote_access_disable_custom` |
| 28945 | POST | `/api/remote-access/configure` | `api_remote_access_configure` |
| 28973 | POST | `/api/remote-access/disable-fixed` | `api_remote_access_disable_fixed` |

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
  1678  def _prevent_system_sleep
  1713  def get_base_path
  1716  def get_data_path
  1731  def _detect_server_edition
  1748  def _port_is_free
  1760  def _port_held_by_stellio
  1770  def _resolve_server_port
  1795  def _local_port
  1851  def _trash_retention_seconds
  1860  def _trash_save_manifest
  1873  def _trash_load_registry
  1891  def _purge_expired_trash
  1913  def journal_log
  1936  def _journal_convert_results
  1943  def _move_file_to_trash
  1987  def setup_logging
  2054  def _check_required_modules
  2120  def _modules_report_get
  2130  def _modules_report_background
  2145  def formatSize
  2156  def _setup_rar_tool
  2186  def _setup_ffmpeg_tool
  2235  def load_settings
  2245  def save_settings
  2256  def _get_startup_launch_command
  2267  def _get_startup_launch_args
  2278  def _macos_launch_agent_path
  2281  def _linux_autostart_desktop_path
  2284  def _read_startup_registry_command
  2298  def is_startup_enabled
  2306  def is_startup_minimized
  2320  def set_startup_enabled
  2404  def save_cache_on_exit
  2436  def _cleanup_expired_shares
  2448  def _cleanup_slicer_fetch_links
  2455  def _smb_kwargs_for_path
  2479  def encrypt_password
  2490  def _decrypt_v2
  2498  def decrypt_password
  2546  def _is_encrypted_format
  2549  def _is_legacy_encrypted
  2552  def decrypt_account_secret
  2560  def _safe_int
  2568  def migrate_account_passwords_to_random_iv
  2609  def upgrade_legacy_secrets_to_gcm
  2649  def migrate_printer_api_keys
  2671  def get_db
  2680  def _tags_for_paths
  2696  def init_db
  3083  def migrate_print_history
  3127  def migrate_printer_maintenance
  3160  def migrate_stellio_extras
  3277  def migrate_print_photos
  3291  def migrate_manual_filament_spools
  3323  def migrate_users_recovery_code
  3346  def stamp_schema_version
  3412  def _build_bambu_result_from_state
  3480  class BambuPersistentConnection
  3568  def _ensure_bambu_connection
  3588  def _stop_bambu_connection
  3595  def _generate_bambu_mjpeg_stream
  3660  def _generate_bambu_auto_stream
  3671  def _generate_bambu_rtsp_mjpeg_stream
  3725  def _elegoo_sdcp_discover
  3746  def _elegoo_cc2_discover
  3765  def _hosted
  3775  def _safe_quote_pdf_filename
  3784  def _ensure_quote_columns
  3791  def _migrate_legacy_quote_logo
  3797  def _discover_usb_if_loaded
  3802  def _discover_bambu_ssdp
  3849  def _sdcp_is_resin
  3859  def _discover_photon
  3902  def _discover_elegoo_broadcast
  3975  def _discover_flashforge
  4014  def _get_all_lan_prefixes
  4033  def _scan_lan_for_printers
  4120  def _build_elegoo_sdcp_result
  4144  class ElegooSDCPConnection
  4281  def _ensure_elegoo_sdcp_connection
  4301  def _stop_elegoo_sdcp_connection
  4308  def _build_creality_result
  4343  class CrealityConnection
  4428  def _ensure_creality_connection
  4443  def _stop_creality_connection
  4450  def _build_flashforge_result
  4473  class FlashForgePersistentConnection
  4548  def _ensure_flashforge_connection
  4568  def _stop_flashforge_connection
  4585  def _klipper_gcode_meta
  4611  def _klipper_gcode_bounds
  4618  def _build_elegoo_cc2_result
  4646  class ElegooCC2Connection
  4754  def _ensure_elegoo_cc2_connection
  4779  def _fetch_klipper_spoolman_active_spool
  4815  def _stop_elegoo_cc2_connection
  4829  def _clean_external_url
  4845  def _printers_ext_reload
  4872  def _local_printer_reachable
  4887  def _pbase
  4898  def _pbase_is_external
  4902  def _extra_printer_port
  4910  class PrinterManager
  5396  def parse_printer_config
  5415  def is_first_launch
  5423  def hash_pw
  5428  def _scrypt_hex
  5431  def hash_pw_strong
  5435  def verify_pw_strong
  5456  def _is_legacy_hash
  5465  def generate_recovery_code
  5472  def normalize_answer
  5475  def hash_answer
  5478  def verify_answer
  5481  def login_required
  5499  def _block_source_files
  5528  def _desktop_url
  5535  def _own_ip_addresses
  5560  def _browser_blocked_response
  5579  def _is_extension_origin
  5584  def _extension_cors_preflight
  5597  def _extension_cors_headers
  5605  def _desktop_only_guard
  5627  def _desktop_only_cookie
  5634  def _csrf_protect
  5678  def _is_viewer
  5681  def _viewer_sanitize
  5690  def _viewer_guard
  5730  def _gzip_big_json
  5758  def _gzip_static_files
  5798  def _set_security_headers
  5828  def _handle_payload_too_large
  5832  def _handle_internal_error
  5842  def _step_to_trimesh
  5871  def _amf_to_trimesh
  5946  def _stl_huge_limit
  5961  class ModelTooLargeError
  5965  def _stl_is_huge
  5975  def _stl_binary_count
  5992  def _stl_looks_ascii
  5997  def _stl_is_ascii
  6010  def _stl_ascii_chunks
  6054  def _stl_iter_chunks
  6073  def stl_stream_stats
  6094  def stl_cluster_decimate
  6132  def _check_mesh_fits_in_memory
  6147  def load_model_mesh
  6186  class UnsafeArchiveError
  6189  def _assert_safe_member_path
  6200  def safe_extract_zip
  6205  def safe_extract_tar
  6218  def safe_extract_rar
  6223  def safe_extract_7z
  6233  def is_virtual_archive_path
  6236  def split_virtual_archive_path
  6240  def read_archive_entry_bytes
  6261  def get_cache_key
  6265  def load_file_cache
  6292  def _read_cache_json_safe
  6313  def _atomic_replace
  6331  def save_file_cache
  6359  def note_deleted_paths
  6371  def drop_recently_deleted
  6391  def invalidate_cache
  6399  def _migrate_file_cache_schema
  6471  def _backfill_multiplate_tags
  6533  def _norm_source_path
  6537  def _cache_add_downloaded_file
  6601  def _invalidate_cache_after_download
  6613  def mark_download_complete_and_refresh_thumbnail
  6631  def process_generation_queue
  6830  def _get_transformed_scene_geometries
  6850  def _concatenate_filtering_outliers
  6888  def _parse_3mf_plate_object_ids
  6920  def get_3mf_plate_count
  6929  def _plate_count_memoized
  6942  def _hex_to_rgb
  6953  def _decode_paint_state
  6987  def _read_3mf_color_context
  7034  def _read_3mf_material_groups
  7052  def _export_colored_stl
  7076  def _fast_parse_mesh_block
  7139  def _resolve_3mf_plate_mesh
  7469  def load_3mf_mesh
  7611  def _build_multiplate_overview_mesh
  7676  def create_fallback_thumbnail
  7714  def _draw_fallback_cube
  7729  def _thumb_base_rgb
  7740  def _clean_preview_background
  7774  def _prusa_mono_filament_rgb
  7794  def _extract_3mf_embedded_preview
  7844  def _extract_3mf_plate_montage
  7911  def _consume_thumb_timeout
  7920  def _live_thumb_ghosts
  7927  def _render_cancelled
  7932  def _wait_for_thumb_ghosts
  7956  def _thumb_sig
  7964  def _thumb_json_load
  7973  def _thumb_json_save
  7983  def _thumb_crash_init
  8003  def _thumb_crashed_before
  8012  def _thumb_inflight_mark
  8027  def _thumb_worker_cmd
  8033  def _thumb_crash_record
  8041  def _render_thumb_isolated
  8090  def generate_thumbnail_pyrender
  8169  def _thumb_tmp_path
  8179  def _thumb_tmp_dir
  8190  def _sweep_thumb_tmp
  8213  def _thumb_tmp_space_ok
  8222  def _generate_thumbnail_pyrender_impl
  8504  def _raster_zbuffer
  8575  def _generate_thumbnail_raster
  8682  def _mesh_open_edge_count
  8709  def mesh_really_needs_repair
  8728  def _analysis_hash
  8732  def _analysis_stat
  8740  def analysis_db_get
  8761  def analysis_db_put
  8781  def analyze_3d_file_stored
  8794  def analysis_background_worker
  8857  def thumb_render_migration_worker
  8968  def _record_integrity_hint
  8984  def _take_integrity_hint
  8993  def _analyze_huge_stl
  9014  def analyze_3d_file
  9083  def _flush_analysis_pending
  9107  def _queue_analysis_for_cache
  9128  def get_cached_3d_analysis
  9176  def api_analyze_file
  9260  def _ui_file
  9268  def index
  9273  def ui_script
  9278  def ui_paged_script
  9283  def ui_v113_script
  9289  def ui_planning_script
  9296  def suite_js
  9301  def ui_assistant_script
  9306  def ui_api_tokens_script
  9311  def ui_loginlog_script
  9316  def ui_trace_script
  9320  def ui_management_script
  9324  def ui_filament_tags_script
  9329  def ui_style
  9334  def ui_service_worker
  9345  def _macos_ui_lang
  9357  def _system_ui_lang
  9394  def api_first_launch
  9403  def _check_rate_limit
  9417  def _record_failed_attempt
  9422  def _clear_attempts
  9428  def api_register
  9476  def api_login
  9518  def api_logout
  9525  def api_me
  9532  def api_guests_list
  9547  def api_guests_create
  9571  def api_guests_update
  9592  def api_guests_delete
  9608  def api_get_security_question
  9626  def api_regenerate_recovery_code
  9646  def api_reset_with_recovery
  9691  def api_app_config
  9701  def api_get_sources
  9717  def _network_up
  9741  def _smb_host_reachable
  9753  def _check_one_source_available
  9780  def api_sources_status
  9815  def _count_3d_files
  9834  def api_source_suggestions
  9886  def api_add_source
  9928  def api_add_sources_from_drop
  9999  def api_upload_dropped_files
 10079  def api_update_source
 10132  def api_delete_source
 10206  def api_get_accounts
 10224  def api_get_account
 10247  def api_get_account_key
 10271  def validate_thingiverse_account
 10358  def api_save_account
 10429  def _nexprint_save_token
 10444  def _nexprint_save_credentials
 10460  def _nexprint_load_credentials
 10478  def _nexprint_autofill_js
 10518  def _nexprint_cookie_from_window
 10536  def api_nexprint_browser_login
 10619  def api_nexprint_browser_login_status
 10647  def _host_matches
 10652  def _clean_cookie_header
 10659  def _bl_save_token
 10674  def _bl_save_credentials
 10689  def _bl_load_credentials
 10706  def _bl_autofill_js
 10759  def _bl_scan_jwt
 10769  def _bl_cookies_from_window
 10791  def api_platform_browser_login
 10898  def api_platform_browser_login_status
 10907  def api_save_printables_account
 10931  def api_delete_account
 10946  def _viewer_cache_file
 10959  def _viewer_cache_store
 10991  def _viewer_build_3mf
 11005  def api_file_mesh
 11144  def api_file_plate_count
 11179  def _unique_file_path
 11189  def _rewrite_3mf_model_settings
 11230  def _rewrite_3mf_build_items
 11250  def _rewrite_3mf_xml_parts
 11277  def _split_3mf_plate_to_3mf
 11318  def _split_3mf_plate_to_stl
 11330  class _JobCancelled
 11337  def _purge_split_jobs
 11345  def _run_split_plates
 11381  def api_split_plates
 11460  def api_split_plates_status
 11471  def api_split_plates_cancel
 11485  def _is_hidden_plate_path
 11489  def _thumb_base_path
 11494  def _has_thumb_on_disk
 11499  def _write_thumb_from_3mf_preview
 11519  def _hide_dir_on_windows
 11528  def _rescan_sources_in_background
 11549  def _expand_multiplate_3mf_for_project
 11608  def _expand_project_file_items
 11629  def api_ui_activity
 11638  def api_get_thumb
 11667  def update_cache_thumb_status
 11687  def _schedule_trailing_thumb_flush
 11699  def _run_trailing_thumb_flush
 11709  def flush_pending_thumb_updates
 11746  def pregenerate_thumbnails_on_startup
 11813  def api_thumb_failures
 11825  def api_check_thumb
 11868  def reconcile_thumbnails_with_disk
 11953  def _journal_entry_can_undo
 11968  def api_journal_list
 11998  def api_journal_undo
 12041  def api_thumb_cancel
 12067  def api_thumb_progress
 12106  def api_thumb_pause
 12117  def api_thumb_summary
 12127  def api_generate_thumb_now
 12166  def api_regen_thumb_batch
 12207  def api_analysis_run
 12215  def api_analyze_now
 12227  def api_get_tags
 12239  def api_create_tag
 12263  def api_update_tag
 12288  def api_delete_tag
 12306  def api_restore_tag
 12331  def api_assign_tags
 12359  def api_assign_tags_bulk_add
 12389  def extract_archive_to_disk
 12461  def scan_local_folder
 12522  def scan_smb_folder_recursive
 12610  def _get_or_create_tag
 12624  def _auto_tag_new_files
 12676  def _source_allowed_exts
 12693  def _filter_files_for_source
 12700  def _drop_disabled_type_files
 12722  def _do_background_scan
 12941  def _auto_scan_scheduler
 12975  def _md5_path
 12985  def _cache_listing_shared
 13011  def _read_cache_for_listing
 13025  def _fold
 13030  def _dir_of
 13042  def _listing_sort_spec
 13048  def _listing_sorted
 13062  def _file_print_columns
 13106  def api_file_print_columns
 13120  def _enrich_listing_page
 13168  def _listing_visible
 13173  def _is_bigprint_entry
 13180  def _listing_bp_paths
 13191  def _files_page_fast
 13227  def api_files_summary
 13256  def api_files_lookup
 13288  def api_get_files
 13491  def api_check_changes
 13531  def api_invalidate_cache_route
 13537  def api_scan_status
 13543  def scan_delta
 13564  def api_create_share_link
 13600  def slicer_fetch_file
 13632  def download_shared_file
 13649  def _get_or_create_local_peer_key
 13656  def _get_primary_user_id
 13664  def require_peer_key
 13679  def api_peer_handshake
 13689  def api_peer_receive_file
 13764  class _bulk_source_scope
 13777  def _get_all_source_paths
 13798  def _is_path_within_sources
 13848  def _get_source_root_paths
 13861  def _cleanup_empty_parent_dirs
 13883  def _show_open_with_dialog_windows
 13922  def api_open_file_with
 13961  def api_file_exists
 14019  def api_restore_trash_batch
 14027  def api_restore_trash_batch_core
 14100  def api_rename_file
 14169  def api_find_duplicates
 14216  def _analysis_db_get_many
 14241  def _similar_signature
 14245  def _group_similar
 14264  def _geometric_signatures_match
 14283  def api_find_similar_duplicates
 14380  def api_get_stats
 14522  def api_get_print_history
 14627  def api_delete_print_history
 14645  def api_clear_print_history
 14660  def _sync_print_success_links
 14685  def api_manual_print_history
 14785  def api_printed_files
 14809  def api_print_history_delete_by_file
 14851  def _multiplate_sent_from_parts
 14874  def api_print_history_mark_sent
 14903  def api_print_history_by_file
 14935  def api_rate_print_history
 14976  def api_set_print_history_cost
 15020  def api_get_print_photos
 15050  def api_add_print_photo
 15102  def api_get_print_photo_image
 15121  def api_update_print_photo
 15139  def api_delete_print_photo
 15160  def api_browse_folder
 15182  def api_move_file
 15276  def api_decompress_archive
 15341  def api_archive_extract_entry
 15380  def api_cleanup_archive
 15395  def get_slice_temp_dir
 15409  def _export_reoriented_mesh
 15441  def _slicer_reads_cad_natively
 15449  def _prepare_model_for_slicer
 15481  def _popen_kwargs_silent
 15487  def _slicer_search_roots
 15500  def _find_exe_by_glob
 15511  def _find_exe_in_registry
 15530  def _locate_slicer
 15536  def _macos_search_roots
 15541  def _macos_bundle_executable
 15570  def _find_app_bundle
 15583  def _locate_slicer_macos
 15769  def locate_slicer_by_id
 15795  def _detect_cura
 15833  def detect_installed_slicers
 15869  def get_cached_installed_slicers
 15876  def _parse_duration_to_seconds
 15891  def _seconds_to_result
 15908  def _extract_gcode_from_gcode3mf
 15938  def _filament_length_m_to_weight_g
 15943  def _extract_weight_time_from_gcode_text
 15980  def parse_bambu_orca_gcode3mf
 15987  def parse_slic3r_derived_gcode
 16003  def parse_cura_gcode
 16014  def parse_generic_output
 16024  def _json_profile_type
 16032  def run_silent_slice
 16164  def _slice_cache_set
 16170  def process_slice_estimate_queue
 16275  def detect_platform_from_path
 16287  def find_slicer_by_name
 16299  def _clean_scale_pct
 16307  def _slice_estimate_key
 16315  def _attached_gcode_estimate
 16334  def api_request_slice_estimate
 16370  def _get_cached_slice_estimate_seconds
 16379  def api_get_slice_estimate
 16417  def _resolve_slicer_family
 16435  def _profile_fits_family
 16444  def _normalize_hex_colour
 16451  def _assigned_spool_for_files
 16468  def _filament_profiles_with_colour
 16516  def _resolve_slicer_profile_paths
 16581  def _is_resin_printer_row
 16586  def _installed_resin_slicer_value
 16599  def _slicer_for_printer
 16626  def api_slicer_process_profiles
 16659  def api_send_to_slicer
 16857  def api_slicer_send_batch
 16964  def api_pick_folder
 16984  def api_pick_file
 17009  def api_test_connection
 17074  def _find_covering_source
 17105  def api_create_download_folder
 17267  def api_download_progress
 17282  def api_download_cancel
 17300  def printables_get_model_files
 17338  def printables_get_download_link
 17388  class NexprintError
 17394  def _nexprint_clean_token
 17404  def _nexprint_json
 17428  def _nexprint_auth_strategies
 17438  def nexprint_get_model_files
 17592  def makerworld_get_model_files
 17803  def _makerworld_save_token
 17822  def makerworld_login_step1
 17855  def makerworld_login_step2
 17884  def makerworld_disconnect
 17902  class ModelPageError
 17908  def _is_public_http_url
 17924  def model_page_get_files
 17987  def _cookie_header_to_dict
 17996  def crealitycloud_get_model_files
 18068  def snapmaker_get_model_files
 18139  def _download_model_page_platform
 18245  def _makerworld_token_for_user
 18257  def _makerworld_url_parts
 18272  def _dl_tag
 18280  def _dl_select
 18285  def _dl_target_dir
 18307  def _dl_existing_names
 18315  def _dl_file_name
 18319  def _dl_choices
 18343  def _thingiverse_list_files
 18363  def _dl_account_secret
 18375  def _dl_listing
 18410  def api_download_preview
 18455  def api_download_file
 19148  def _ensure_download_folder_registered
 19183  def save_download_history
 19199  def api_get_download_history
 19216  def api_clear_download_history
 19232  def api_get_file_data
 19265  def _follow_model_notes
 19288  def api_model_notes_get
 19303  def api_model_notes_put
 19328  def api_get_favorites
 19348  def api_toggle_favorite
 19386  def api_get_print_queue
 19404  def api_add_to_print_queue
 19439  def api_remove_from_print_queue
 19462  def api_reorder_print_queue
 19486  def api_presence_heartbeat
 19512  def api_presence_active
 19532  def _notif_kind
 19540  def api_get_notifications
 19568  def _register_toast_identity
 19586  def _send_windows_toast
 19611  def _toast_worker
 19621  def _send_native_notification
 19637  def _send_native_notification_now
 19666  def _server_t
 19681  def _webhook_emit
 19702  def _webhook_active
 19713  def _push_notify_async
 19720  def _push_wanted
 19734  def _normalize_dedup_key
 19739  def _dedupe_notifications_once
 19768  def api_create_notification
 19810  def api_mark_notification_read
 19830  def _notif_category
 19852  def _notif_source
 19876  def api_notifications_all
 19909  def api_notifications_clear_read
 19921  def api_mark_all_notifications_read
 19940  def api_delete_notification
 19957  def _project_effective_status
 19969  def api_get_projects
 20011  def api_create_project
 20044  def api_get_project
 20090  def api_update_project
 20121  def api_delete_project
 20157  def api_restore_project
 20190  def api_add_project_files
 20224  def api_update_project_file
 20297  def _acct_redact
 20306  def _acct_log
 20312  def _acct_json_shape
 20320  def _acct_probe
 20352  def _acct_extract_list
 20370  def _acct_deep_items
 20392  def _acct_ts
 20397  def _acct_first
 20405  def _acct_norm_thingiverse
 20423  def _acct_norm_makerworld
 20450  def _acct_norm_generic
 20501  def _acct_token_for
 20522  def _acct_run_candidates
 20560  def _acct_cands
 20608  def _load_mesh_for_conversion
 20706  def _feedback_repo
 20710  def _feedback_relay
 20716  def _feedback_load
 20728  def _feedback_save
 20735  def _feedback_status
 20748  def _feedback_public
 20761  def _gh_headers
 20769  def _feedback_refresh
 20803  def _feedback_find
 20809  def api_feedback_config
 20818  def api_system_modules
 20846  def _redact_secrets
 20860  def _get_ram_info
 20886  def _printers_tech_summary
 20909  def _collect_diagnostic_info
 20993  def build_diagnostic_zip_bytes
 21009  def _log_tail_counts
 21032  def _collect_health_info
 21104  def api_diagnostic_health
 21116  def api_export_logs
 21128  def api_export_logs_native
 21161  def api_logs_tail
 21201  def api_debug_session_status
 21207  def api_debug_session_enable
 21220  def api_get_settings
 21255  def api_undo_settings
 21269  def api_save_settings
 21389  def load_changelog
 21409  def api_get_suggestions
 21470  def api_onboarding_status
 21504  def api_onboarding_dismiss
 21517  def api_changelog_latest
 21543  def api_changelog_recent
 21564  def api_changelog_seen
 21578  def _fetch_expected_sha256
 21609  def _extract_release_notes_for_lang
 21629  def get_current_app_language
 21637  def get_current_version
 21643  def _release_age_minutes
 21652  def check_for_updates
 21743  def _find_real_content_dir
 21755  def install_update
 22018  def download_update
 22072  def _check_for_updates_cached
 22087  def api_check_update
 22111  def api_get_version
 22120  def api_download_update
 22145  def api_install_update
 22161  def api_get_printers
 22182  def _extract_bed_config
 22201  def api_add_printer
 22263  def api_discover_printers
 22306  def _klipper_fetch_job_thumbnail
 22326  def api_printer_job_thumb
 22354  def api_printer_status
 22409  def api_printer_upload
 22440  def api_printer_set_brand
 22464  def api_printer_set_power
 22493  def api_printer_camera_stream
 22538  def api_edit_printer
 22625  def api_delete_printer
 22648  def _bambuddy_base
 22662  def _bambuddy_get
 22669  def _bambuddy_clean_config
 22686  def _bambuddy_printer_id
 22693  def _bambuddy_status
 22747  def api_bambuddy_printers
 22780  def api_printer_camera_bambuddy
 22812  def _resolve_printer_camera
 22952  def _ensure_v086_tables
 22995  def _printer_status_cached
 23013  def _extract_jpeg
 23022  def _grab_mjpeg_frame
 23045  def _timelapse_grab_frame
 23115  def _compute_quality_drift
 23169  def api_printer_camera
 23186  def _fetch_moonraker_total_print_hours
 23200  def _serialize_maintenance_task
 23237  def api_printer_maintenance_list
 23294  def api_printer_maintenance_create
 23333  def api_printer_maintenance_reset
 23373  def api_printer_maintenance_update
 23412  def api_printer_maintenance_delete
 23430  def api_printer_add_hours
 23456  def api_printer_maintenance_due
 23505  def _ensure_workshop_tables
 23548  def _least_loaded_printer
 23562  def _num
 23587  def _cleanup_before_exit
 23616  def api_quit_app
 23635  def api_save_cache
 23681  def _visual_ollama_opts
 23686  def _visual_local_check
 23691  def _material_ref_block
 23696  def _autofill_actual_print_time
 23724  def api_ollama_sos_print_questions
 23823  def api_ollama_sos_print_next_question
 23988  def _prepare_sosprint_photo_b64
 24000  def _save_sosprint_conversation_photo
 24018  def api_ollama_sos_print
 24242  def _sosprint_serialize_conversation
 24280  def api_sos_print_conversations_list
 24303  def api_sos_print_conversation_get
 24312  def api_sos_print_conversation_delete
 24340  def api_sos_print_conversation_photo
 24362  def api_sos_print_conversation_add_photo
 24387  def api_sos_print_conversation_resolve
 24419  def api_sos_print_conversation_reopen
 24429  def api_ollama_semantic_search
 24549  def _analyze_mesh_for_recommendation
 24583  def _get_profile_success_stats
 24625  def _build_slim_profiles_with_history
 24637  def _resolve_recommended_profile_id
 24647  def _profile_matches_printer
 24653  def _filter_profiles_by_selection
 24665  def _find_selected_filament_profile
 24676  def _build_filament_context_note
 24694  def _format_duration_fr
 24700  def _estimate_print_seconds
 24738  def _build_process_filament_note
 24757  def api_ollama_recommend_profile
 24878  def _pack_footprints_shelf
 24913  def _pack_footprints
 24941  def _get_polygon_footprint
 24950  def _pack_polygons
 25008  def api_nesting_arrange
 25111  def api_ollama_recommend_profile_batch
 25201  def _get_spoolman_slots
 25206  def _get_spool_remaining_g
 25223  def _check_restock_for_files
 25264  def api_ai_restock_check
 25276  def _get_required_weight_for_file
 25312  def _compute_estimated_cost
 25389  def _get_material_for_file
 25410  def _compute_eco_estimate
 25452  def api_eco_estimate
 25463  def _get_bambu_ams_slots
 25502  def _get_manual_filament_slots
 25558  def _tigertag_lookup_email
 25593  def _tigertag_login_throttled
 25607  def tigertag_password_login
 25673  def _tigertag_server_extra_roots
 25697  def _tigertag_studio_platform_bases
 25707  def _tigertag_studio_candidate_roots
 25735  def _tigertag_studio_scan_tokens
 25808  def tigertag_auto_detect_studio
 25875  def api_filament_spools
 25934  def _shop_site_key
 25946  def _load_ofd_shops
 25960  def _merge_ofd_shops
 25984  def load_useful_links
 25988  def _load_useful_links_base
 26009  def api_links
 26028  def _low_stock_thresholds
 26042  def _is_low_stock
 26051  def _spool_search_query
 26062  def _brand_key
 26067  def _shop_brand_aliases
 26084  def _shop_matches_brand
 26102  def _brand_shop_query
 26117  def _spool_buy_info
 26152  def api_filament_buy_links
 26193  def _prev_month
 26201  def _report_period_bounds
 26219  def _monthly_report_data
 26227  def _report_data_range
 26290  def api_report_monthly
 26309  def api_report_period
 26335  def build_report_pdf_bytes
 26417  def api_report_export
 26430  def api_report_export_native
 26464  def api_spool_report
 26521  def _model_ref_from_url
 26536  def _parse_remote_dt
 26553  def _fingerprint
 26558  def _printables_fetch_state
 26592  def _makerworld_fetch_state
 26617  def _thingiverse_fetch_state
 26637  def _insert_notification_once
 26653  def _model_updates_collect
 26673  def _thingiverse_token_for
 26687  def _check_one_model_update
 26753  def _model_updates_run
 26784  def api_model_updates_check
 26798  def api_model_updates_list
 26825  def api_model_updates_dismiss
 26846  def _append_stock_aware_warnings
 26927  def _filament_info_for_file
 26992  def _shop_norm
 26997  def _shop_tokens
 27001  def _hex_to_color_group
 27033  def _build_spool_spec
 27062  def _eval_product
 27083  def _shop_http_get
 27094  def _shop_platform
 27108  def _shop_origin
 27114  def _shop_base
 27124  def _price_str
 27132  def _shop_search_shopify
 27165  def _html_text
 27170  def _prestashop_parse_html
 27192  def _page_availability
 27204  def _shop_search_prestashop
 27252  def _shop_search_woocommerce
 27277  def _check_shop
 27309  def load_filament_shops
 27322  def _search_spool_in_shops
 27451  def api_filament_shop_availability
 27465  def api_filament_low_stock
 27523  def _restock_threshold_g
 27531  def _restock_key
 27535  def _restock_collect_spools
 27580  def _restock_forecast_days
 27588  def _forecast_daily_use
 27627  def api_filament_restock
 27696  def api_filament_restock_flag
 27723  def api_filament_restock_snooze
 27750  def _bed_fit
 27768  def _append_bed_fit_warnings
 27822  def api_pre_print_check
 27904  def api_filament_compatibility
 27972  def _slot_matches_material
 27984  def api_filament_printable_files
 28034  def api_filament_printable_now
 28107  def api_list_tigertag_spools
 28147  def _spool_import_norm
 28153  def _spool_import_color_hex
 28178  def _spool_import_read_table
 28216  def _spool_import_to_float
 28229  def _spool_import_cell_text
 28239  def _spool_import_parse
 28306  def api_manual_spools_import_preview
 28328  def api_manual_spools_import
 28371  def _consume_filament_slot
 28394  def get_local_ip
 28444  def api_slicers_installed
 28458  def api_slicers_discover
 28492  def api_slicers_discover_decline
 28500  def pwa_manifest
 28535  def api_network_info
 28545  def api_ping
 28573  def get_remote_state
 28578  def _set_remote_state
 28583  def _get_cloudflared_path
 28616  def start_remote_access
 28719  def restart_remote_access
 28725  def _kill_orphan_cloudflared
 28748  def stop_remote_access
 28768  def api_qrcode
 28838  def api_remote_access
 28848  def api_remote_access_toggle
 28870  def _remote_start_kwargs
 28878  def _normalize_custom_remote_url
 28906  def api_remote_access_custom
 28928  def api_remote_access_disable_custom
 28945  def api_remote_access_configure
 28973  def api_remote_access_disable_fixed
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
| `modules/slicer_profiles.py` | 413 | Stellio — profils de slicer (import, affectation, détection automatique, synchronisation) | `/api/slicer-profiles`, `/api/slicer-profiles/import`, `/api/slicer-profiles/import-json`, `/api/slicer-profiles/<profile_id>/printer` … (+4) |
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
| `interface/index.html` | 5919 |
| `interface/loginlog.js` | 38 |
| `interface/management.js` | 371 |
| `interface/paged.js` | 217 |
| `interface/planning.js` | 248 |
| `interface/script.js` | 29429 |
| `interface/style.css` | 11142 |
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
 17766  setPluginUpdatesBadge
 17778  refreshPluginUpdatesBadge
 17795  applyLibraryView
 17855  _uploadDroppedFiles
 17892  window.__stellioHandleDroppedPaths
 18046  handleFilePicker
 18081  rebuildFilteredFiles
 18112  _photoErr
 18123  _photoResize
 18131  _photoRefreshIndex
 18153  window._photoIndexCtl
 18158  window.openPhotoSearch
 18219  cancelSemanticSearch
 18241  isSemanticQuery
 18249  setSearchMode
 18274  runSemanticSearch
 18351  handleSearchInput
 18400  clearSearchInput
 18412  getRecentSearches
 18420  saveRecentSearch
 18429  removeRecentSearch
 18434  clearRecentSearches
 18438  renderRecentSearchesDropdown
 18476  setupRecentSearches
 18505  openMobileSearch
 18510  closeMobileSearch
 18518  toggleNavItem
 18609  _openInPcSlicer
 18631  _confirmSendToSlicer
 18792  window.selectFolderFiles
 18809  updateFolderSelectionBar
 18830  window.sendFolderSelectionToSlicer
 18840  window.clearFolderSelection
 18851  window.testFolderFiles
 18852  window.testBatchSend
 18853  window.testBatchPreview
 18871  loadRepairFiles
 18892  _repairCountLabel
 18896  updateRepairHero
 18913  renderRepairFiles
 18931  scanUnanalyzedFiles
 18981  updateRepairBadge
 18989  showRepairDiff
 19034  window.repairFile
 19079  window.repairAndRegenThumb
 19128  loadConverterFiles
 19143  getConverterFilteredList
 19158  renderConverterFiles
 19190  window.toggleConverterFileSelection
 19198  updateConverterActionState
 19220  window.convertSingleFile
 19603  checkPrinterCompatibility
 19639  displayCompatibilityIndicator
 19689  window.addPrinter
 19783  window.loadBambuddyPrinters
 19804  window.editPrinter
 19871  window.loadStats
 19990  _getRatingReasonLabels
 20002  _renderHistoryCostBadge
 20016  toggleCostEditor
 20039  saveHistoryCost
 20075  _renderHistoryRatingBlock
 20098  _resetHistoryRating
 20113  toggleFailureReasonPicker
 20127  _onFailureReasonChange
 20140  confirmFailureRating
 20150  rateHistoryEntry
 20172  _populateHistoryPlatformFilter
 20185  window.applyHistoryFilters
 20189  window.resetHistoryFilters
 20201  _historyFilterParams
 20214  _historyWeekLabel
 20225  _renderHistoryPager
 20238  window.historyGoToWeek
 20244  window.loadHistory
 20359  _refreshHistoryDay
 20368  _historyTraceChip
 20376  _historyTraceButton
 20384  window.toggleHistoryDay
 20392  _checkHistoryFileExists
 20402  window.viewHistoryFile
 20410  window.reprintHistoryFile
 20419  loadDownloadHistory
 20465  window.goToFileInLibrary
 20525  window.clearDownloadHistory
 20537  window.deleteHistoryEntry
 20551  window.clearAllHistory
 20568  loadPrinters
 20579  formatDuration
 20589  renderPrinters
 20643  _setupPrinterCardCameras
 20661  _startPrinterCardCamera
 20678  _stopPrinterCardCamera
 20691  _isResin
 20692  _printerOfflineLogoHtml
 20698  _setPrinterCardOffline
 20719  stopAllPrinterCardCameras
 20725  _costElecLabel
 20727  getPrinterIcon
 20735  _renderSpoolChips
 20762  _miniWidgetSuppressed
 20766  _applyMiniWidgetVisibility
 20778  _updateMiniPrinterWidget
 20805  window.dismissMiniPrinterWidget
 20811  window._openMiniWidgetTarget
 20821  _normalizePrintJobName
 20831  _findLibraryFileForPrintJob
 20846  _printJobThumbError
 20852  _updatePrinterCardJob
 20883  initAccountCardsCollapsible
 20912  refreshAllPrinters
 20999  _checkMaintenanceBadge
 21022  openMaintenanceModal
 21171  renderMaintenanceBrandRecommendations
 21194  onMaintenanceBrandChange
 21210  quickAddRecommendedTask
 21227  loadMaintenanceTasks
 21255  renderMaintenanceTasks
 21298  toggleEditMaintenanceTask
 21322  saveMaintenanceTaskEdit
 21346  addMaintenanceTask
 21370  resetMaintenanceTask
 21384  deleteMaintenanceTask
 21398  addManualHours
 21420  startMaintenanceDueChecker
 21426  checkMaintenanceDueGlobal
 21443  showMaintenanceAlertPopup
 21467  checkLowStockOnStartup
 21479  showLowStockToast
 21515  showLowStockListPopup
 21549  _openShopUrl
 21553  showLowStockShopPopup
 21691  openPrinterMonitor
 21715  initMonitorUI
 21777  fetchAndUpdateMonitor
 21784  updateMonitorUI
 21859  _formatPrinterFinishedAt
 21872  loadPrinterCamera
 21906  closePrinterMonitor
 21920  renderTempRow
 21929  refreshPrinterStatus
 21934  deletePrinter
 21952  window.openAddPrinterModal
 21969  _printerTypeLabel
 21974  window.discoverPrinters
 22014  window.applyDiscoveredPrinter
 22040  window.togglePrinterFields
 22089  window.manualCheckUpdate
 22415  window.showQuitConfirmation
 22462  loadAppVersion
 22488  onDiagnosticAccordToggle
 22503  refreshDebugSessionStatus
 22517  enableDebugSessionAndRestart
 22545  startDiagnosticConsolePoll
 22555  stopDiagnosticConsolePoll
 22561  pollDiagnosticConsole
 22596  _journalFolder
 22602  openJournalModal
 22608  loadJournal
 22639  undoJournalEntry
 22651  _loadDashboardHealth
 22672  openHealthAlertsPopup
 22706  _trashKindLabel
 22710  _trashLeft
 22716  _trashSub
 22725  _fetchTrashItems
 22734  _updateTrashBadge
 22740  refreshTrashBadge
 22746  showTrashedToast
 22761  _loadDashboardTrash
 22781  _trashRefreshViews
 22790  restoreTrashItem
 22806  window.restoreTrashBatch
 22808  purgeTrashItem
 22821  emptyTrash
 22834  saveTrashRetention
 22842  openTrashModal
 22848  loadTrashModal
 22877  _loadDashboardChangelog
 22898  _healthDuration
 22903  _healthRows
 22925  refreshDiagnosticHealth
 22946  copyDiagnosticHealth
 22964  cancelIntegrityCheck
 22970  cancelThumbQueue
 22982  clearDiagnosticConsole
 22988  exportDiagnosticLogs
 24901  _applyCostSpoolSelection
 24913  _applyCostPrinterSelection
 25806  _isHiddenPlatePath
 25810  projectFileThumb
 25821  window.openProjectFile3D
 25836  window.openProjectFileInSlicer
 25842  refreshProjectsViews
 25851  _pickerShowError
 25857  _pickerClearError
 25869  renderProjectsGrid
 25905  window.setProjectsFilter
 25912  loadProjects
 25932  renderProjectCard
 25966  window.openProjectFormModal
 26010  window.saveProjectForm
 26048  window.deleteProjectConfirm
 26062  window.openProjectDetailModal
 26086  _gcodeItemHtml
 26116  window.openProjectGcodeInSlicer
 26129  window.downloadProjectGcode
 26155  _projectGcodeSectionHtml
 26168  window.uploadProjectGcodes
 26189  window.openFileGcodesModal
 26211  _renderFileGcodes
 26229  window.uploadFileGcodes
 26250  window.deleteFileGcode
 26260  window.saveProjectGcodeNotes
 26268  window.deleteProjectGcode
 26277  refreshProjectDetail
 26331  _scheduleProjectDetailRefresh
 26360  window.updateProjectFileQty
 26380  window.setProjectFileNeeded
 26395  window.removeProjectFile
 26409  window.openProjectFilePicker
 26416  window.openAddToProjectModal
 26495  window.openProjectFormForFile
 26502  window.confirmAddFileToProjects
 26522  window.confirmAddFilesToProject
 26543  window.openSelectionProjectModal
 26576  window.selectionOpenNewProject
 26583  window.selectionOpenExistingProjectList
 26612  window.confirmSendSelectionToProjects
 26634  _detectMobileBrowserContext
 26649  _renderPwaBrowserHint
 26681  window.openRemoteQRModal
 26687  window.openApkQRModal
 26709  window.copyApkDownloadUrl
 26720  window.setQrFormat
 26732  _loadQrCode
 26765  window.toggleRemoteAccessEnabled
 26792  window.loadRemoteAccess
 26871  window.saveFixedRemoteAccess
 26903  window.disableFixedRemoteAccess
 26924  window.saveCustomRemoteAccess
 26957  window.disableCustomRemoteAccess
 26978  window.copyRemoteUrl
 27121  suggestBedSize
 27131  applyBedSizeSuggestion
 27158  _reportRoundRect
 27162  _reportFit
 27168  _reportLoadImage
 27176  _renderPrintReportCanvas
 27268  window.openPrintReport
 27328  _workshopStatusInfo
 27335  _workshopTileHtml
 27362  _workshopRefresh
 27384  _workshopTick
 27388  _workshopKeepAwake
 27391  window.openWorkshopMode
 27448  window.onPrinterMeterKindChange
 27461  _collectMeterConfig
 27474  _fillMeterFields
 27487  window.testPrinterMeter
 27518  _refreshMeters
 27535  _startMeterPolling
 27540  window.openEnergyModal
 27560  _renderEnergy
 27593  window.deleteEnergySession
 27602  _fmtBytes
 27603  window.openTimelapseModal
 27623  _renderTimelapseList
 27658  window.saveTimelapseInterval
 27666  window.deleteTimelapse
 27674  loadTimelapsesPage
 27703  window.openStatusLinksModal
 27772  _acctCollapsedState
 27773  _acctSaveCollapsed
 27774  _acctResetOpen
 27776  refreshAcctModelsNav
 27803  _acctDate
 27809  _acctCard
 27837  loadAcctModels
 27883  _acctDestPopup
 27960  _acctDownloadUrls
 28020  runAcctDiagnostic
 28044  loadPrintablesAccount
 28056  savePrintablesAccount
 28069  disconnectPrintables
 28079  exportSpoolTag
 28092  _ofdLoadStatus
 28116  _ofdSearch
 28142  _ofdAdd
 28157  _ofdRefresh
 28169  _ofdImportFile
 28184  _optPick
 28203  _optImport
 28218  _ofdTab
 28229  openFilamentCatalogModal
 28405  _fetchPrintedFiles
 28411  _printedBaseName
 28412  _printedBadges
 28419  _printedWhen
 28424  removePrintedFile
 28440  loadPrintedPage
 28447  renderPrintedPage
 28491  _loadDashboardPrinted
 28582  runMerge3mf
 28658  _refreshLicenseBadge
 28672  _initLicenseBadge
 28748  _getUsageProfile
 28749  applyUsageProfile
 28933  window.StellioServerSlice
 29079  window.StellioExt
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
   186  start
```

## 7. Langues

| Langue | Clés |
|---|---|
| `de.json` | 4208 |
| `en.json` | 4208 |
| `es.json` | 4208 |
| `fr.json` | 4208 |
| `it.json` | 4208 |
| `ja.json` | 4208 |
| `pt.json` | 4208 |
| `zh.json` | 4208 |

## 8. Autres dossiers

| Dossier | Contenu | Fichiers |
|---|---|---|
| `tests/` | tests Pytest (API, navigateur avec Playwright) et vérifications du relais en Node (`*.mjs`) | 108 |
| `tools/` | outils de maintenance (génération de cartes, signature de plugins, notes de version, démarrage à blanc) | 446 |
| `sdk/` | SDK Python et JavaScript de l'API publique | 15 |
| `browser-extension/` | extension « Envoyer vers Stellio » (Chrome, Edge, Firefox) | 9 |
| `relay/` | relais Cloudflare Worker des signalements (issues GitHub) et nettoyage des pièces jointes | 5 |
| `apk-src/` | application Android compagnon (Java) | 22 |
| `packaging/` | lanceur et fichiers de construction des installateurs | 3 |
| `docs/` | documentation (architecture, sécurité, API, plugins, confidentialité, traductions du README) | 266 |
| `.github/` | workflows de construction, de signature et de publication | 11 |

Tests : 99 fichiers `tests/test_*.py`. Instantané des routes : `docs/routes.json` (`python tests/route_contract.py --update` après un ajout de route).
