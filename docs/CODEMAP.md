# CODEMAP — Stellio v1.3.6

Carte de navigation du code, **générée** par `tools/gen_codemap.py` (numéros de ligne exacts pour cette version). Ne pas la modifier à la main : relancer le script. L'ancienne carte rédigée à la main (jusqu'à la 1.0.7, numéros de ligne périmés) est conservée dans `docs/CODEMAP-historique.md`.

## 1. Vue d'ensemble

| Élément | Fichier | Lignes |
|---|---|---|
| Serveur Flask (routes, base SQLite, services) | `main.py` | 30194 |
| Interface (une seule page) | `interface/index.html` | 5974 |
| Logique de l'interface | `interface/script.js` | 29903 |
| Styles | `interface/style.css` | 11265 |

- Version : `CURRENT_VERSION = "1.3.6"` (`main.py` l.21635).
- Pas de framework front : les pages sont des `<div class="page" id="page-*">` affichées/masquées, les fenêtres ont l'id `modal-*`.
- Toutes les chaînes de l'interface passent par l'i18n (`languages/*.json`, `data-i18n` / `I18N.t`).

## 2. `main.py` — routes

| Ligne | Méthodes | Chemin | Fonction |
|---|---|---|---|
| 9377 | POST | `/api/files/analyze` | `api_analyze_file` |
| 9469 | GET | `/` | `index` |
| 9469 | GET | `/index.html` | `index` |
| 9474 | GET | `/script.js` | `ui_script` |
| 9479 | GET | `/paged.js` | `ui_paged_script` |
| 9484 | GET | `/v113.js` | `ui_v113_script` |
| 9490 | GET | `/planning.js` | `ui_planning_script` |
| 9497 | GET | `/suite.js` | `suite_js` |
| 9502 | GET | `/assistant.js` | `ui_assistant_script` |
| 9507 | GET | `/api_tokens.js` | `ui_api_tokens_script` |
| 9512 | GET | `/loginlog.js` | `ui_loginlog_script` |
| 9517 | GET | `/trace.js` | `ui_trace_script` |
| 9521 | GET | `/management.js` | `ui_management_script` |
| 9525 | GET | `/filament_tags.js` | `ui_filament_tags_script` |
| 9530 | GET | `/style.css` | `ui_style` |
| 9535 | GET | `/sw.js` | `ui_service_worker` |
| 9595 | GET | `/api/auth/first-launch` | `api_first_launch` |
| 9651 | POST | `/api/auth/register` | `api_register` |
| 9699 | POST | `/api/auth/login` | `api_login` |
| 9744 | POST | `/api/auth/logout` | `api_logout` |
| 9751 | GET | `/api/auth/me` | `api_me` |
| 9758 | GET | `/api/auth/guests` | `api_guests_list` |
| 9773 | POST | `/api/auth/guests` | `api_guests_create` |
| 9797 | PUT | `/api/auth/guests/<int:guest_id>` | `api_guests_update` |
| 9818 | DELETE | `/api/auth/guests/<int:guest_id>` | `api_guests_delete` |
| 9834 | GET | `/api/auth/security-question` | `api_get_security_question` |
| 9852 | POST | `/api/auth/recovery-code/regenerate` | `api_regenerate_recovery_code` |
| 9872 | POST | `/api/auth/reset-with-recovery` | `api_reset_with_recovery` |
| 9919 | GET | `/api/app-config` | `api_app_config` |
| 9929 | GET | `/api/sources` | `api_get_sources` |
| 10008 | GET | `/api/sources/status` | `api_sources_status` |
| 10062 | GET | `/api/sources/suggestions` | `api_source_suggestions` |
| 10114 | POST | `/api/sources` | `api_add_source` |
| 10156 | POST | `/api/sources/drop` | `api_add_sources_from_drop` |
| 10227 | POST | `/api/files/upload-drop` | `api_upload_dropped_files` |
| 10307 | PUT | `/api/sources/<int:source_id>` | `api_update_source` |
| 10360 | DELETE | `/api/sources/<int:source_id>` | `api_delete_source` |
| 10434 | GET | `/api/accounts` | `api_get_accounts` |
| 10452 | GET | `/api/accounts/<platform>` | `api_get_account` |
| 10475 | GET | `/api/accounts/<platform>/key` | `api_get_account_key` |
| 10499 | POST | `/api/accounts/thingiverse/validate` | `validate_thingiverse_account` |
| 10586 | POST | `/api/accounts` | `api_save_account` |
| 10764 | POST | `/api/accounts/nexprint/browser-login` | `api_nexprint_browser_login` |
| 10847 | GET | `/api/accounts/nexprint/browser-login/status` | `api_nexprint_browser_login_status` |
| 11019 | POST | `/api/accounts/<platform>/browser-login` | `api_platform_browser_login` |
| 11126 | GET | `/api/accounts/<platform>/browser-login/status` | `api_platform_browser_login_status` |
| 11135 | POST | `/api/accounts/printables` | `api_save_printables_account` |
| 11159 | DELETE | `/api/accounts/<platform>` | `api_delete_account` |
| 11233 | GET | `/api/file/mesh` | `api_file_mesh` |
| 11372 | GET | `/api/file/plate-count` | `api_file_plate_count` |
| 11609 | POST | `/api/files/split-plates` | `api_split_plates` |
| 11688 | GET | `/api/files/split-plates/<job_id>` | `api_split_plates_status` |
| 11699 | POST | `/api/files/split-plates/<job_id>/cancel` | `api_split_plates_cancel` |
| 11857 | POST | `/api/ui/activity` | `api_ui_activity` |
| 11866 | GET | `/api/thumb` | `api_get_thumb` |
| 12041 | GET | `/api/thumb/failures` | `api_thumb_failures` |
| 12053 | POST | `/api/thumb/check` | `api_check_thumb` |
| 12196 | GET | `/api/journal` | `api_journal_list` |
| 12226 | POST | `/api/journal/undo` | `api_journal_undo` |
| 12269 | POST | `/api/thumb/cancel` | `api_thumb_cancel` |
| 12295 | GET | `/api/thumb/progress` | `api_thumb_progress` |
| 12334 | POST | `/api/thumb/pause` | `api_thumb_pause` |
| 12345 | GET | `/api/thumb/summary` | `api_thumb_summary` |
| 12355 | POST | `/api/thumb/generate-now` | `api_generate_thumb_now` |
| 12394 | POST | `/api/thumb/regen-batch` | `api_regen_thumb_batch` |
| 12435 | POST | `/api/analysis/run` | `api_analysis_run` |
| 12443 | POST | `/api/files/analyze-now` | `api_analyze_now` |
| 12455 | GET | `/api/tags` | `api_get_tags` |
| 12467 | POST | `/api/tags` | `api_create_tag` |
| 12491 | PUT | `/api/tags/<int:tag_id>` | `api_update_tag` |
| 12516 | DELETE | `/api/tags/<int:tag_id>` | `api_delete_tag` |
| 12534 | POST | `/api/tags/restore` | `api_restore_tag` |
| 12559 | POST | `/api/files/tags` | `api_assign_tags` |
| 12587 | POST | `/api/files/tags/bulk-add` | `api_assign_tags_bulk_add` |
| 13334 | GET | `/api/files/print-columns` | `api_file_print_columns` |
| 13455 | GET | `/api/files/summary` | `api_files_summary` |
| 13484 | POST | `/api/files/lookup` | `api_files_lookup` |
| 13516 | GET | `/api/files` | `api_get_files` |
| 13719 | GET | `/api/files/changes` | `api_check_changes` |
| 13759 | POST | `/api/files/invalidate-cache` | `api_invalidate_cache_route` |
| 13765 | GET | `/api/scan/status` | `api_scan_status` |
| 13771 | GET | `/api/scan/delta` | `scan_delta` |
| 13792 | POST | `/api/files/share` | `api_create_share_link` |
| 13828 | GET | `/api/slicer-fetch/<token>/<path:fname>` | `slicer_fetch_file` |
| 13860 | GET | `/share/<token>` | `download_shared_file` |
| 13907 | GET | `/api/peer/handshake` | `api_peer_handshake` |
| 13917 | POST | `/api/peer/receive-file` | `api_peer_receive_file` |
| 14150 | POST | `/api/files/open-with` | `api_open_file_with` |
| 14189 | GET | `/api/files/exists` | `api_file_exists` |
| 14247 | POST | `/api/files/restore-batch` | `api_restore_trash_batch` |
| 14328 | POST | `/api/files/rename` | `api_rename_file` |
| 14397 | GET | `/api/files/duplicates` | `api_find_duplicates` |
| 14511 | GET | `/api/files/duplicates/similar` | `api_find_similar_duplicates` |
| 14608 | GET | `/api/stats` | `api_get_stats` |
| 14750 | GET | `/api/print-history` | `api_get_print_history` |
| 14855 | DELETE | `/api/print-history/<int:entry_id>` | `api_delete_print_history` |
| 14873 | DELETE | `/api/print-history/clear` | `api_clear_print_history` |
| 14913 | POST | `/api/print-history/manual` | `api_manual_print_history` |
| 15013 | GET | `/api/printed-files` | `api_printed_files` |
| 15037 | DELETE | `/api/print-history/by-file` | `api_print_history_delete_by_file` |
| 15102 | POST | `/api/print-history/sent` | `api_print_history_mark_sent` |
| 15131 | GET | `/api/print-history/by-file` | `api_print_history_by_file` |
| 15163 | POST | `/api/print-history/<int:entry_id>/rate` | `api_rate_print_history` |
| 15204 | POST | `/api/print-history/<int:entry_id>/cost` | `api_set_print_history_cost` |
| 15248 | GET | `/api/print-photos` | `api_get_print_photos` |
| 15278 | POST | `/api/print-photos` | `api_add_print_photo` |
| 15330 | GET | `/api/print-photos/<int:photo_id>/image` | `api_get_print_photo_image` |
| 15349 | PATCH | `/api/print-photos/<int:photo_id>` | `api_update_print_photo` |
| 15367 | DELETE | `/api/print-photos/<int:photo_id>` | `api_delete_print_photo` |
| 15388 | POST | `/api/browse-folder` | `api_browse_folder` |
| 15410 | POST | `/api/files/move` | `api_move_file` |
| 15504 | POST | `/api/files/decompress` | `api_decompress_archive` |
| 15569 | POST | `/api/archive/extract-entry` | `api_archive_extract_entry` |
| 15608 | POST | `/api/files/cleanup-archive` | `api_cleanup_archive` |
| 16562 | POST | `/api/slicer/pre-slice-estimate` | `api_request_slice_estimate` |
| 16607 | GET | `/api/slicer/pre-slice-estimate` | `api_get_slice_estimate` |
| 16854 | GET | `/api/slicer/process-profiles` | `api_slicer_process_profiles` |
| 16887 | POST | `/api/slicer/send` | `api_send_to_slicer` |
| 17085 | POST | `/api/slicer/send-batch` | `api_slicer_send_batch` |
| 17192 | POST | `/api/picker/folder` | `api_pick_folder` |
| 17212 | POST | `/api/picker/file` | `api_pick_file` |
| 17237 | POST | `/api/test-connection` | `api_test_connection` |
| 17333 | POST | `/api/download/create-folder` | `api_create_download_folder` |
| 17495 | GET | `/api/download/progress/<int:download_id>` | `api_download_progress` |
| 17510 | POST | `/api/download/cancel/<int:download_id>` | `api_download_cancel` |
| 18050 | POST | `/api/accounts/makerworld/login` | `makerworld_login_step1` |
| 18083 | POST | `/api/accounts/makerworld/verify` | `makerworld_login_step2` |
| 18112 | DELETE | `/api/accounts/makerworld/disconnect` | `makerworld_disconnect` |
| 18646 | POST | `/api/download/preview` | `api_download_preview` |
| 18691 | POST | `/api/download` | `api_download_file` |
| 19443 | GET | `/api/download-history` | `api_get_download_history` |
| 19462 | DELETE | `/api/download-history/clear` | `api_clear_download_history` |
| 19478 | GET | `/api/file/data` | `api_get_file_data` |
| 19534 | GET | `/api/model-notes` | `api_model_notes_get` |
| 19549 | PUT | `/api/model-notes` | `api_model_notes_put` |
| 19574 | GET | `/api/favorites` | `api_get_favorites` |
| 19594 | POST | `/api/favorites` | `api_toggle_favorite` |
| 19632 | GET | `/api/print-queue` | `api_get_print_queue` |
| 19650 | POST | `/api/print-queue` | `api_add_to_print_queue` |
| 19685 | DELETE | `/api/print-queue` | `api_remove_from_print_queue` |
| 19708 | POST | `/api/print-queue/reorder` | `api_reorder_print_queue` |
| 19732 | POST | `/api/presence/heartbeat` | `api_presence_heartbeat` |
| 19758 | GET | `/api/presence/active` | `api_presence_active` |
| 19786 | GET | `/api/notifications` | `api_get_notifications` |
| 20014 | POST | `/api/notifications` | `api_create_notification` |
| 20056 | POST | `/api/notifications/<int:notif_id>/read` | `api_mark_notification_read` |
| 20122 | GET | `/api/notifications/all` | `api_notifications_all` |
| 20155 | POST | `/api/notifications/clear-read` | `api_notifications_clear_read` |
| 20167 | POST | `/api/notifications/read-all` | `api_mark_all_notifications_read` |
| 20186 | DELETE | `/api/notifications/<int:notif_id>` | `api_delete_notification` |
| 20215 | GET | `/api/projects` | `api_get_projects` |
| 20257 | POST | `/api/projects` | `api_create_project` |
| 20290 | GET | `/api/projects/<int:project_id>` | `api_get_project` |
| 20336 | PUT | `/api/projects/<int:project_id>` | `api_update_project` |
| 20367 | DELETE | `/api/projects/<int:project_id>` | `api_delete_project` |
| 20403 | POST | `/api/projects/restore` | `api_restore_project` |
| 20436 | POST | `/api/projects/<int:project_id>/files` | `api_add_project_files` |
| 20470 | PUT | `/api/projects/<int:project_id>/files` | `api_update_project_file` |
| 21056 | GET | `/api/feedback/config` | `api_feedback_config` |
| 21067 | GET | `/api/system/modules` | `api_system_modules` |
| 21354 | GET | `/api/diagnostic/health` | `api_diagnostic_health` |
| 21366 | GET | `/api/logs/export` | `api_export_logs` |
| 21378 | POST | `/api/logs/export-native` | `api_export_logs_native` |
| 21411 | GET | `/api/logs/tail` | `api_logs_tail` |
| 21451 | GET | `/api/debug/session` | `api_debug_session_status` |
| 21457 | POST | `/api/debug/enable` | `api_debug_session_enable` |
| 21470 | GET | `/api/settings` | `api_get_settings` |
| 21505 | POST | `/api/settings/undo` | `api_undo_settings` |
| 21519 | POST | `/api/settings` | `api_save_settings` |
| 21659 | GET | `/api/suggestions` | `api_get_suggestions` |
| 21720 | GET | `/api/onboarding/status` | `api_onboarding_status` |
| 21754 | POST | `/api/onboarding/dismiss` | `api_onboarding_dismiss` |
| 21767 | GET | `/api/changelog/latest` | `api_changelog_latest` |
| 21793 | GET | `/api/changelog/recent` | `api_changelog_recent` |
| 21814 | POST | `/api/changelog/seen` | `api_changelog_seen` |
| 22490 | GET | `/api/update/check` | `api_check_update` |
| 22514 | GET | `/api/update/version` | `api_get_version` |
| 22523 | POST | `/api/update/download` | `api_download_update` |
| 22548 | POST | `/api/update/install` | `api_install_update` |
| 22564 | GET | `/api/update/last-failure` | `api_update_last_failure` |
| 22573 | POST | `/api/update/last-failure/dismiss` | `api_update_last_failure_dismiss` |
| 22580 | GET | `/api/printers` | `api_get_printers` |
| 22620 | POST | `/api/printers` | `api_add_printer` |
| 22682 | GET | `/api/printers/discover` | `api_discover_printers` |
| 22745 | GET | `/api/printers/<int:pid>/job-thumb` | `api_printer_job_thumb` |
| 22773 | GET | `/api/printers/<int:pid>/status` | `api_printer_status` |
| 22828 | POST | `/api/printers/<int:pid>/upload` | `api_printer_upload` |
| 22859 | PUT | `/api/printers/<int:pid>/brand` | `api_printer_set_brand` |
| 22883 | PUT | `/api/printers/<int:pid>/power` | `api_printer_set_power` |
| 22912 | GET | `/api/printers/<int:pid>/camera/stream` | `api_printer_camera_stream` |
| 22957 | PUT | `/api/printers/<int:pid>` | `api_edit_printer` |
| 23044 | DELETE | `/api/printers/<int:pid>` | `api_delete_printer` |
| 23166 | POST | `/api/bambuddy/printers` | `api_bambuddy_printers` |
| 23199 | GET | `/api/printers/<int:pid>/camera/bambuddy` | `api_printer_camera_bambuddy` |
| 23588 | GET | `/api/printers/<int:pid>/camera` | `api_printer_camera` |
| 23656 | GET | `/api/printers/<int:pid>/maintenance` | `api_printer_maintenance_list` |
| 23713 | POST | `/api/printers/<int:pid>/maintenance` | `api_printer_maintenance_create` |
| 23752 | POST | `/api/printers/maintenance/<int:task_id>/reset` | `api_printer_maintenance_reset` |
| 23792 | PUT | `/api/printers/maintenance/<int:task_id>` | `api_printer_maintenance_update` |
| 23831 | DELETE | `/api/printers/maintenance/<int:task_id>` | `api_printer_maintenance_delete` |
| 23849 | POST | `/api/printers/<int:pid>/hours/add` | `api_printer_add_hours` |
| 23875 | GET | `/api/printers/maintenance/due` | `api_printer_maintenance_due` |
| 24035 | POST | `/api/app/quit` | `api_quit_app` |
| 24054 | POST | `/api/app/save-cache` | `api_save_cache` |
| 24143 | POST | `/api/ollama/sos-print/questions` | `api_ollama_sos_print_questions` |
| 24242 | POST | `/api/ollama/sos-print/next-question` | `api_ollama_sos_print_next_question` |
| 24437 | POST | `/api/ollama/sos-print` | `api_ollama_sos_print` |
| 24699 | GET | `/api/sos-print/conversations` | `api_sos_print_conversations_list` |
| 24722 | GET | `/api/sos-print/conversations/<int:conv_id>` | `api_sos_print_conversation_get` |
| 24731 | DELETE | `/api/sos-print/conversations/<int:conv_id>` | `api_sos_print_conversation_delete` |
| 24759 | GET | `/api/sos-print/conversations/photo/<path:filename>` | `api_sos_print_conversation_photo` |
| 24781 | POST | `/api/sos-print/conversations/<int:conv_id>/photo` | `api_sos_print_conversation_add_photo` |
| 24806 | POST | `/api/sos-print/conversations/<int:conv_id>/resolve` | `api_sos_print_conversation_resolve` |
| 24838 | POST | `/api/sos-print/conversations/<int:conv_id>/reopen` | `api_sos_print_conversation_reopen` |
| 24848 | POST | `/api/ollama/semantic-search` | `api_ollama_semantic_search` |
| 25176 | POST | `/api/ollama/recommend-profile` | `api_ollama_recommend_profile` |
| 25427 | POST | `/api/nesting/arrange` | `api_nesting_arrange` |
| 25530 | POST | `/api/ollama/recommend-profile-batch` | `api_ollama_recommend_profile_batch` |
| 25705 | GET | `/api/ai/restock-check` | `api_ai_restock_check` |
| 25893 | GET | `/api/eco/estimate` | `api_eco_estimate` |
| 26059 | POST | `/api/accounts/tigertag/login` | `tigertag_password_login` |
| 26268 | POST | `/api/accounts/tigertag/auto-detect-studio` | `tigertag_auto_detect_studio` |
| 26350 | GET | `/api/filament/spools` | `api_filament_spools` |
| 26484 | GET | `/api/links` | `api_links` |
| 26627 | GET | `/api/filament/buy-links` | `api_filament_buy_links` |
| 26765 | GET | `/api/reports/monthly` | `api_report_monthly` |
| 26784 | GET | `/api/reports/period` | `api_report_period` |
| 26892 | POST | `/api/reports/export` | `api_report_export` |
| 26905 | POST | `/api/reports/export-native` | `api_report_export_native` |
| 26939 | GET | `/api/filament/spool-report` | `api_spool_report` |
| 27259 | POST | `/api/model-updates/check` | `api_model_updates_check` |
| 27273 | GET | `/api/model-updates` | `api_model_updates_list` |
| 27300 | POST | `/api/model-updates/<int:item_id>/dismiss` | `api_model_updates_dismiss` |
| 27926 | GET | `/api/filament/shop-availability` | `api_filament_shop_availability` |
| 27940 | GET | `/api/filament/low-stock` | `api_filament_low_stock` |
| 28104 | GET | `/api/filament/restock` | `api_filament_restock` |
| 28173 | POST | `/api/filament/restock/flag` | `api_filament_restock_flag` |
| 28200 | POST | `/api/filament/restock/snooze` | `api_filament_restock_snooze` |
| 28299 | POST | `/api/files/pre-print-check` | `api_pre_print_check` |
| 28392 | GET | `/api/filament/compatibility` | `api_filament_compatibility` |
| 28474 | GET | `/api/filament/printable-files` | `api_filament_printable_files` |
| 28524 | GET | `/api/filament/printable-now` | `api_filament_printable_now` |
| 28597 | GET | `/api/filament/tigertag` | `api_list_tigertag_spools` |
| 28804 | POST | `/api/filament/manual/import/preview` | `api_manual_spools_import_preview` |
| 28826 | POST | `/api/filament/manual/import` | `api_manual_spools_import` |
| 28942 | GET | `/api/slicers/installed` | `api_slicers_installed` |
| 28956 | GET | `/api/slicers/discover` | `api_slicers_discover` |
| 28990 | POST | `/api/slicers/discover/decline` | `api_slicers_discover_decline` |
| 28998 | GET | `/manifest.json` | `pwa_manifest` |
| 29033 | GET | `/api/network-info` | `api_network_info` |
| 29043 | GET | `/api/ping` | `api_ping` |
| 29266 | GET | `/api/qrcode` | `api_qrcode` |
| 29336 | GET | `/api/remote-access` | `api_remote_access` |
| 29346 | POST | `/api/remote-access/toggle` | `api_remote_access_toggle` |
| 29404 | POST | `/api/remote-access/custom` | `api_remote_access_custom` |
| 29426 | POST | `/api/remote-access/disable-custom` | `api_remote_access_disable_custom` |
| 29443 | POST | `/api/remote-access/configure` | `api_remote_access_configure` |
| 29471 | POST | `/api/remote-access/disable-fixed` | `api_remote_access_disable_fixed` |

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
  2092  def _update_guard_restart
  2122  def _check_required_modules
  2188  def _modules_report_get
  2198  def _modules_report_background
  2213  def formatSize
  2224  def _setup_rar_tool
  2254  def _setup_ffmpeg_tool
  2303  def load_settings
  2313  def save_settings
  2324  def _get_startup_launch_command
  2335  def _get_startup_launch_args
  2346  def _macos_launch_agent_path
  2349  def _linux_autostart_desktop_path
  2352  def _read_startup_registry_command
  2366  def is_startup_enabled
  2374  def is_startup_minimized
  2388  def set_startup_enabled
  2472  def save_cache_on_exit
  2504  def _cleanup_expired_shares
  2516  def _cleanup_slicer_fetch_links
  2523  def _smb_kwargs_for_path
  2547  def encrypt_password
  2558  def _decrypt_v2
  2566  def decrypt_password
  2614  def _is_encrypted_format
  2617  def _is_legacy_encrypted
  2620  def decrypt_account_secret
  2628  def _safe_int
  2636  def migrate_account_passwords_to_random_iv
  2677  def upgrade_legacy_secrets_to_gcm
  2721  def migrate_printer_api_keys
  2743  def get_db
  2752  def _tags_for_paths
  2768  def init_db
  3155  def migrate_print_history
  3199  def migrate_printer_maintenance
  3232  def migrate_stellio_extras
  3349  def migrate_print_photos
  3363  def migrate_manual_filament_spools
  3395  def migrate_users_recovery_code
  3418  def stamp_schema_version
  3484  def _build_bambu_result_from_state
  3552  class BambuPersistentConnection
  3640  def _ensure_bambu_connection
  3660  def _stop_bambu_connection
  3667  def _generate_bambu_mjpeg_stream
  3732  def _generate_bambu_auto_stream
  3743  def _generate_bambu_rtsp_mjpeg_stream
  3797  def _elegoo_sdcp_discover
  3818  def _elegoo_cc2_serial_from_http
  3833  def _elegoo_cc2_deep_merge
  3841  def _elegoo_cc2_register_ok
  3848  def _elegoo_cc2_discover
  3867  def _hosted
  3877  def _safe_quote_pdf_filename
  3886  def _ensure_quote_columns
  3893  def _migrate_legacy_quote_logo
  3899  def _discover_usb_if_loaded
  3904  def _discover_bambu_ssdp
  3951  def _sdcp_is_resin
  3961  def _discover_photon
  4004  def _discover_elegoo_broadcast
  4077  def _discover_flashforge
  4116  def _get_all_lan_prefixes
  4135  def _scan_lan_for_printers
  4222  def _build_elegoo_sdcp_result
  4246  class ElegooSDCPConnection
  4383  def _ensure_elegoo_sdcp_connection
  4403  def _stop_elegoo_sdcp_connection
  4410  def _build_creality_result
  4445  class CrealityConnection
  4530  def _ensure_creality_connection
  4545  def _stop_creality_connection
  4552  def _build_flashforge_result
  4575  class FlashForgePersistentConnection
  4650  def _ensure_flashforge_connection
  4670  def _stop_flashforge_connection
  4687  def _klipper_gcode_meta
  4713  def _klipper_gcode_bounds
  4720  def _build_elegoo_cc2_result
  4748  class ElegooCC2Connection
  4891  def _ensure_elegoo_cc2_connection
  4916  def _fetch_klipper_spoolman_active_spool
  4952  def _stop_elegoo_cc2_connection
  4966  def _clean_external_url
  4982  def _printers_ext_reload
  5009  def _local_printer_reachable
  5024  def _pbase
  5035  def _pbase_is_external
  5039  def _extra_printer_port
  5047  class PrinterManager
  5533  def parse_printer_config
  5552  def is_first_launch
  5560  def hash_pw
  5565  def _scrypt_hex
  5568  def hash_pw_strong
  5572  def verify_pw_strong
  5593  def _is_legacy_hash
  5602  def generate_recovery_code
  5609  def normalize_answer
  5612  def hash_answer
  5615  def verify_answer
  5618  def login_required
  5636  def _block_source_files
  5660  def _request_is_https
  5670  class _AutoSecureSessionInterface
  5683  def _desktop_url
  5690  def _own_ip_addresses
  5715  def _browser_blocked_response
  5734  def _is_extension_origin
  5739  def _extension_cors_preflight
  5752  def _extension_cors_headers
  5760  def _desktop_only_guard
  5782  def _desktop_only_cookie
  5789  def _csrf_protect
  5833  def _is_viewer
  5836  def _viewer_sanitize
  5845  def _viewer_guard
  5885  def _gzip_big_json
  5913  def _gzip_static_files
  5953  def _set_security_headers
  5983  def _handle_payload_too_large
  5987  def _handle_internal_error
  5997  def _step_to_trimesh
  6026  def _amf_to_trimesh
  6101  def _stl_huge_limit
  6116  class ModelTooLargeError
  6120  def _stl_is_huge
  6130  def _stl_binary_count
  6147  def _stl_looks_ascii
  6152  def _stl_is_ascii
  6165  def _stl_ascii_chunks
  6209  def _stl_iter_chunks
  6228  def stl_stream_stats
  6249  def stl_cluster_decimate
  6287  def _check_mesh_fits_in_memory
  6302  def load_model_mesh
  6341  class UnsafeArchiveError
  6344  def _assert_safe_member_path
  6358  def _assert_archive_limits
  6364  def safe_extract_zip
  6371  def safe_extract_tar
  6386  def safe_extract_rar
  6396  def safe_extract_7z
  6410  def is_virtual_archive_path
  6413  def split_virtual_archive_path
  6417  def read_archive_entry_bytes
  6438  def get_cache_key
  6442  def load_file_cache
  6469  def _read_cache_json_safe
  6490  def _atomic_replace
  6508  def save_file_cache
  6536  def note_deleted_paths
  6548  def drop_recently_deleted
  6568  def invalidate_cache
  6576  def _migrate_file_cache_schema
  6648  def _backfill_multiplate_tags
  6710  def _norm_source_path
  6714  def _cache_add_downloaded_file
  6778  def _invalidate_cache_after_download
  6790  def mark_download_complete_and_refresh_thumbnail
  6808  def process_generation_queue
  7012  def _get_transformed_scene_geometries
  7032  def _concatenate_filtering_outliers
  7070  def _parse_3mf_plate_object_ids
  7102  def get_3mf_plate_count
  7111  def _plate_count_memoized
  7124  def _hex_to_rgb
  7135  def _decode_paint_state
  7169  def _read_3mf_color_context
  7216  def _read_3mf_material_groups
  7234  def _export_colored_stl
  7258  def _fast_parse_mesh_block
  7321  def _resolve_3mf_plate_mesh
  7658  def load_3mf_mesh
  7800  def _build_multiplate_overview_mesh
  7865  def create_fallback_thumbnail
  7903  def _draw_fallback_cube
  7918  def _thumb_base_rgb
  7929  def _clean_preview_background
  7963  def _prusa_mono_filament_rgb
  7983  def _extract_3mf_embedded_preview
  8033  def _extract_3mf_plate_montage
  8100  def _consume_thumb_timeout
  8109  def _live_thumb_ghosts
  8116  def _render_cancelled
  8121  def _wait_for_thumb_ghosts
  8145  def _thumb_sig
  8153  def _thumb_json_load
  8162  def _thumb_json_save
  8172  def _thumb_crash_init
  8192  def _thumb_crashed_before
  8201  def _thumb_inflight_mark
  8216  def _thumb_isolate_all_default
  8228  def _thumb_worker_cmd
  8234  def _thumb_crash_record
  8242  def _render_thumb_isolated
  8291  def generate_thumbnail_pyrender
  8370  def _thumb_tmp_path
  8380  def _thumb_tmp_dir
  8391  def _sweep_thumb_tmp
  8414  def _thumb_tmp_space_ok
  8423  def _generate_thumbnail_pyrender_impl
  8705  def _raster_zbuffer
  8776  def _generate_thumbnail_raster
  8883  def _mesh_open_edge_count
  8910  def mesh_really_needs_repair
  8929  def _analysis_hash
  8933  def _analysis_stat
  8941  def analysis_db_get
  8962  def analysis_db_put
  8982  def analyze_3d_file_stored
  8995  def analysis_background_worker
  9058  def thumb_render_migration_worker
  9169  def _record_integrity_hint
  9185  def _take_integrity_hint
  9194  def _analyze_huge_stl
  9215  def analyze_3d_file
  9284  def _flush_analysis_pending
  9308  def _queue_analysis_for_cache
  9329  def get_cached_3d_analysis
  9377  def api_analyze_file
  9461  def _ui_file
  9469  def index
  9474  def ui_script
  9479  def ui_paged_script
  9484  def ui_v113_script
  9490  def ui_planning_script
  9497  def suite_js
  9502  def ui_assistant_script
  9507  def ui_api_tokens_script
  9512  def ui_loginlog_script
  9517  def ui_trace_script
  9521  def ui_management_script
  9525  def ui_filament_tags_script
  9530  def ui_style
  9535  def ui_service_worker
  9546  def _macos_ui_lang
  9558  def _system_ui_lang
  9595  def api_first_launch
  9606  def _check_rate_limit
  9620  def _record_failed_attempt
  9625  def _client_ip
  9628  def _check_ip_rate_limit
  9641  def _record_ip_failure
  9645  def _clear_attempts
  9651  def api_register
  9699  def api_login
  9744  def api_logout
  9751  def api_me
  9758  def api_guests_list
  9773  def api_guests_create
  9797  def api_guests_update
  9818  def api_guests_delete
  9834  def api_get_security_question
  9852  def api_regenerate_recovery_code
  9872  def api_reset_with_recovery
  9919  def api_app_config
  9929  def api_get_sources
  9945  def _network_up
  9969  def _smb_host_reachable
  9981  def _check_one_source_available
 10008  def api_sources_status
 10043  def _count_3d_files
 10062  def api_source_suggestions
 10114  def api_add_source
 10156  def api_add_sources_from_drop
 10227  def api_upload_dropped_files
 10307  def api_update_source
 10360  def api_delete_source
 10434  def api_get_accounts
 10452  def api_get_account
 10475  def api_get_account_key
 10499  def validate_thingiverse_account
 10586  def api_save_account
 10657  def _nexprint_save_token
 10672  def _nexprint_save_credentials
 10688  def _nexprint_load_credentials
 10706  def _nexprint_autofill_js
 10746  def _nexprint_cookie_from_window
 10764  def api_nexprint_browser_login
 10847  def api_nexprint_browser_login_status
 10875  def _host_matches
 10880  def _clean_cookie_header
 10887  def _bl_save_token
 10902  def _bl_save_credentials
 10917  def _bl_load_credentials
 10934  def _bl_autofill_js
 10987  def _bl_scan_jwt
 10997  def _bl_cookies_from_window
 11019  def api_platform_browser_login
 11126  def api_platform_browser_login_status
 11135  def api_save_printables_account
 11159  def api_delete_account
 11174  def _viewer_cache_file
 11187  def _viewer_cache_store
 11219  def _viewer_build_3mf
 11233  def api_file_mesh
 11372  def api_file_plate_count
 11407  def _unique_file_path
 11417  def _rewrite_3mf_model_settings
 11458  def _rewrite_3mf_build_items
 11478  def _rewrite_3mf_xml_parts
 11505  def _split_3mf_plate_to_3mf
 11546  def _split_3mf_plate_to_stl
 11558  class _JobCancelled
 11565  def _purge_split_jobs
 11573  def _run_split_plates
 11609  def api_split_plates
 11688  def api_split_plates_status
 11699  def api_split_plates_cancel
 11713  def _is_hidden_plate_path
 11717  def _thumb_base_path
 11722  def _has_thumb_on_disk
 11727  def _write_thumb_from_3mf_preview
 11747  def _hide_dir_on_windows
 11756  def _rescan_sources_in_background
 11777  def _expand_multiplate_3mf_for_project
 11836  def _expand_project_file_items
 11857  def api_ui_activity
 11866  def api_get_thumb
 11895  def update_cache_thumb_status
 11915  def _schedule_trailing_thumb_flush
 11927  def _run_trailing_thumb_flush
 11937  def flush_pending_thumb_updates
 11974  def pregenerate_thumbnails_on_startup
 12041  def api_thumb_failures
 12053  def api_check_thumb
 12096  def reconcile_thumbnails_with_disk
 12181  def _journal_entry_can_undo
 12196  def api_journal_list
 12226  def api_journal_undo
 12269  def api_thumb_cancel
 12295  def api_thumb_progress
 12334  def api_thumb_pause
 12345  def api_thumb_summary
 12355  def api_generate_thumb_now
 12394  def api_regen_thumb_batch
 12435  def api_analysis_run
 12443  def api_analyze_now
 12455  def api_get_tags
 12467  def api_create_tag
 12491  def api_update_tag
 12516  def api_delete_tag
 12534  def api_restore_tag
 12559  def api_assign_tags
 12587  def api_assign_tags_bulk_add
 12617  def extract_archive_to_disk
 12689  def scan_local_folder
 12750  def scan_smb_folder_recursive
 12838  def _get_or_create_tag
 12852  def _auto_tag_new_files
 12904  def _source_allowed_exts
 12921  def _filter_files_for_source
 12928  def _drop_disabled_type_files
 12950  def _do_background_scan
 13169  def _auto_scan_scheduler
 13203  def _md5_path
 13213  def _cache_listing_shared
 13239  def _read_cache_for_listing
 13253  def _fold
 13258  def _dir_of
 13270  def _listing_sort_spec
 13276  def _listing_sorted
 13290  def _file_print_columns
 13334  def api_file_print_columns
 13348  def _enrich_listing_page
 13396  def _listing_visible
 13401  def _is_bigprint_entry
 13408  def _listing_bp_paths
 13419  def _files_page_fast
 13455  def api_files_summary
 13484  def api_files_lookup
 13516  def api_get_files
 13719  def api_check_changes
 13759  def api_invalidate_cache_route
 13765  def api_scan_status
 13771  def scan_delta
 13792  def api_create_share_link
 13828  def slicer_fetch_file
 13860  def download_shared_file
 13877  def _get_or_create_local_peer_key
 13884  def _get_primary_user_id
 13892  def require_peer_key
 13907  def api_peer_handshake
 13917  def api_peer_receive_file
 13992  class _bulk_source_scope
 14005  def _get_all_source_paths
 14026  def _is_path_within_sources
 14076  def _get_source_root_paths
 14089  def _cleanup_empty_parent_dirs
 14111  def _show_open_with_dialog_windows
 14150  def api_open_file_with
 14189  def api_file_exists
 14247  def api_restore_trash_batch
 14255  def api_restore_trash_batch_core
 14328  def api_rename_file
 14397  def api_find_duplicates
 14444  def _analysis_db_get_many
 14469  def _similar_signature
 14473  def _group_similar
 14492  def _geometric_signatures_match
 14511  def api_find_similar_duplicates
 14608  def api_get_stats
 14750  def api_get_print_history
 14855  def api_delete_print_history
 14873  def api_clear_print_history
 14888  def _sync_print_success_links
 14913  def api_manual_print_history
 15013  def api_printed_files
 15037  def api_print_history_delete_by_file
 15079  def _multiplate_sent_from_parts
 15102  def api_print_history_mark_sent
 15131  def api_print_history_by_file
 15163  def api_rate_print_history
 15204  def api_set_print_history_cost
 15248  def api_get_print_photos
 15278  def api_add_print_photo
 15330  def api_get_print_photo_image
 15349  def api_update_print_photo
 15367  def api_delete_print_photo
 15388  def api_browse_folder
 15410  def api_move_file
 15504  def api_decompress_archive
 15569  def api_archive_extract_entry
 15608  def api_cleanup_archive
 15623  def get_slice_temp_dir
 15637  def _export_reoriented_mesh
 15669  def _slicer_reads_cad_natively
 15677  def _prepare_model_for_slicer
 15709  def _popen_kwargs_silent
 15715  def _slicer_search_roots
 15728  def _find_exe_by_glob
 15739  def _find_exe_in_registry
 15758  def _locate_slicer
 15764  def _macos_search_roots
 15769  def _macos_bundle_executable
 15798  def _find_app_bundle
 15811  def _locate_slicer_macos
 15997  def locate_slicer_by_id
 16023  def _detect_cura
 16061  def detect_installed_slicers
 16097  def get_cached_installed_slicers
 16104  def _parse_duration_to_seconds
 16119  def _seconds_to_result
 16136  def _extract_gcode_from_gcode3mf
 16166  def _filament_length_m_to_weight_g
 16171  def _extract_weight_time_from_gcode_text
 16208  def parse_bambu_orca_gcode3mf
 16215  def parse_slic3r_derived_gcode
 16231  def parse_cura_gcode
 16242  def parse_generic_output
 16252  def _json_profile_type
 16260  def run_silent_slice
 16392  def _slice_cache_set
 16398  def process_slice_estimate_queue
 16503  def detect_platform_from_path
 16515  def find_slicer_by_name
 16527  def _clean_scale_pct
 16535  def _slice_estimate_key
 16543  def _attached_gcode_estimate
 16562  def api_request_slice_estimate
 16598  def _get_cached_slice_estimate_seconds
 16607  def api_get_slice_estimate
 16645  def _resolve_slicer_family
 16663  def _profile_fits_family
 16672  def _normalize_hex_colour
 16679  def _assigned_spool_for_files
 16696  def _filament_profiles_with_colour
 16744  def _resolve_slicer_profile_paths
 16809  def _is_resin_printer_row
 16814  def _installed_resin_slicer_value
 16827  def _slicer_for_printer
 16854  def api_slicer_process_profiles
 16887  def api_send_to_slicer
 17085  def api_slicer_send_batch
 17192  def api_pick_folder
 17212  def api_pick_file
 17237  def api_test_connection
 17302  def _find_covering_source
 17333  def api_create_download_folder
 17495  def api_download_progress
 17510  def api_download_cancel
 17528  def printables_get_model_files
 17566  def printables_get_download_link
 17616  class NexprintError
 17622  def _nexprint_clean_token
 17632  def _nexprint_json
 17656  def _nexprint_auth_strategies
 17666  def nexprint_get_model_files
 17820  def makerworld_get_model_files
 18031  def _makerworld_save_token
 18050  def makerworld_login_step1
 18083  def makerworld_login_step2
 18112  def makerworld_disconnect
 18130  class ModelPageError
 18136  def _is_public_http_url
 18152  def model_page_get_files
 18215  def _cookie_header_to_dict
 18224  def crealitycloud_get_model_files
 18296  def snapmaker_get_model_files
 18367  def _download_model_page_platform
 18473  def _makerworld_token_for_user
 18485  def _makerworld_url_parts
 18500  def _dl_tag
 18508  def _dl_select
 18513  def _dl_target_dir
 18535  def _dl_existing_names
 18543  def _dl_file_name
 18547  def _dl_choices
 18571  def _thingiverse_list_files
 18591  def _dl_account_secret
 18603  def _dl_listing
 18636  def _normalize_download_url
 18646  def api_download_preview
 18691  def api_download_file
 19392  def _ensure_download_folder_registered
 19427  def save_download_history
 19443  def api_get_download_history
 19462  def api_clear_download_history
 19478  def api_get_file_data
 19511  def _follow_model_notes
 19534  def api_model_notes_get
 19549  def api_model_notes_put
 19574  def api_get_favorites
 19594  def api_toggle_favorite
 19632  def api_get_print_queue
 19650  def api_add_to_print_queue
 19685  def api_remove_from_print_queue
 19708  def api_reorder_print_queue
 19732  def api_presence_heartbeat
 19758  def api_presence_active
 19778  def _notif_kind
 19786  def api_get_notifications
 19814  def _register_toast_identity
 19832  def _send_windows_toast
 19857  def _toast_worker
 19867  def _send_native_notification
 19883  def _send_native_notification_now
 19912  def _server_t
 19927  def _webhook_emit
 19948  def _webhook_active
 19959  def _push_notify_async
 19966  def _push_wanted
 19980  def _normalize_dedup_key
 19985  def _dedupe_notifications_once
 20014  def api_create_notification
 20056  def api_mark_notification_read
 20076  def _notif_category
 20098  def _notif_source
 20122  def api_notifications_all
 20155  def api_notifications_clear_read
 20167  def api_mark_all_notifications_read
 20186  def api_delete_notification
 20203  def _project_effective_status
 20215  def api_get_projects
 20257  def api_create_project
 20290  def api_get_project
 20336  def api_update_project
 20367  def api_delete_project
 20403  def api_restore_project
 20436  def api_add_project_files
 20470  def api_update_project_file
 20543  def _acct_redact
 20552  def _acct_log
 20558  def _acct_json_shape
 20566  def _acct_probe
 20598  def _acct_extract_list
 20616  def _acct_deep_items
 20638  def _acct_ts
 20643  def _acct_first
 20651  def _acct_norm_thingiverse
 20669  def _acct_norm_makerworld
 20696  def _acct_norm_generic
 20747  def _acct_token_for
 20768  def _acct_run_candidates
 20806  def _acct_cands
 20854  def _load_mesh_for_conversion
 20952  def _feedback_repo
 20956  def _feedback_relay
 20962  def _feedback_load
 20974  def _feedback_save
 20981  def _feedback_status
 20994  def _feedback_public
 21008  def _gh_headers
 21016  def _feedback_refresh
 21050  def _feedback_find
 21056  def api_feedback_config
 21067  def api_system_modules
 21096  def _redact_secrets
 21110  def _get_ram_info
 21136  def _printers_tech_summary
 21159  def _collect_diagnostic_info
 21243  def build_diagnostic_zip_bytes
 21259  def _log_tail_counts
 21282  def _collect_health_info
 21354  def api_diagnostic_health
 21366  def api_export_logs
 21378  def api_export_logs_native
 21411  def api_logs_tail
 21451  def api_debug_session_status
 21457  def api_debug_session_enable
 21470  def api_get_settings
 21505  def api_undo_settings
 21519  def api_save_settings
 21639  def load_changelog
 21659  def api_get_suggestions
 21720  def api_onboarding_status
 21754  def api_onboarding_dismiss
 21767  def api_changelog_latest
 21793  def api_changelog_recent
 21814  def api_changelog_seen
 21828  def _fetch_expected_sha256
 21859  def _extract_release_notes_for_lang
 21879  def get_current_app_language
 21887  def get_current_version
 21893  def _release_age_minutes
 21902  def check_for_updates
 21993  def _find_real_content_dir
 22005  def _ps_quote
 22009  def _build_windows_relay_batch
 22071  def _unix_guard_prepare
 22083  def _sh_quote
 22087  def _unix_guard_check_block
 22117  def _version_from_name
 22122  def install_update
 22421  def download_update
 22475  def _check_for_updates_cached
 22490  def api_check_update
 22514  def api_get_version
 22523  def api_download_update
 22548  def api_install_update
 22564  def api_update_last_failure
 22573  def api_update_last_failure_dismiss
 22580  def api_get_printers
 22601  def _extract_bed_config
 22620  def api_add_printer
 22682  def api_discover_printers
 22725  def _klipper_fetch_job_thumbnail
 22745  def api_printer_job_thumb
 22773  def api_printer_status
 22828  def api_printer_upload
 22859  def api_printer_set_brand
 22883  def api_printer_set_power
 22912  def api_printer_camera_stream
 22957  def api_edit_printer
 23044  def api_delete_printer
 23067  def _bambuddy_base
 23081  def _bambuddy_get
 23088  def _bambuddy_clean_config
 23105  def _bambuddy_printer_id
 23112  def _bambuddy_status
 23166  def api_bambuddy_printers
 23199  def api_printer_camera_bambuddy
 23231  def _resolve_printer_camera
 23371  def _ensure_v086_tables
 23414  def _printer_status_cached
 23432  def _extract_jpeg
 23441  def _grab_mjpeg_frame
 23464  def _timelapse_grab_frame
 23534  def _compute_quality_drift
 23588  def api_printer_camera
 23605  def _fetch_moonraker_total_print_hours
 23619  def _serialize_maintenance_task
 23656  def api_printer_maintenance_list
 23713  def api_printer_maintenance_create
 23752  def api_printer_maintenance_reset
 23792  def api_printer_maintenance_update
 23831  def api_printer_maintenance_delete
 23849  def api_printer_add_hours
 23875  def api_printer_maintenance_due
 23924  def _ensure_workshop_tables
 23967  def _least_loaded_printer
 23981  def _num
 24006  def _cleanup_before_exit
 24035  def api_quit_app
 24054  def api_save_cache
 24100  def _visual_ollama_opts
 24105  def _visual_local_check
 24110  def _material_ref_block
 24115  def _autofill_actual_print_time
 24143  def api_ollama_sos_print_questions
 24242  def api_ollama_sos_print_next_question
 24407  def _prepare_sosprint_photo_b64
 24419  def _save_sosprint_conversation_photo
 24437  def api_ollama_sos_print
 24661  def _sosprint_serialize_conversation
 24699  def api_sos_print_conversations_list
 24722  def api_sos_print_conversation_get
 24731  def api_sos_print_conversation_delete
 24759  def api_sos_print_conversation_photo
 24781  def api_sos_print_conversation_add_photo
 24806  def api_sos_print_conversation_resolve
 24838  def api_sos_print_conversation_reopen
 24848  def api_ollama_semantic_search
 24968  def _analyze_mesh_for_recommendation
 25002  def _get_profile_success_stats
 25044  def _build_slim_profiles_with_history
 25056  def _resolve_recommended_profile_id
 25066  def _profile_matches_printer
 25072  def _filter_profiles_by_selection
 25084  def _find_selected_filament_profile
 25095  def _build_filament_context_note
 25113  def _format_duration_fr
 25119  def _estimate_print_seconds
 25157  def _build_process_filament_note
 25176  def api_ollama_recommend_profile
 25297  def _pack_footprints_shelf
 25332  def _pack_footprints
 25360  def _get_polygon_footprint
 25369  def _pack_polygons
 25427  def api_nesting_arrange
 25530  def api_ollama_recommend_profile_batch
 25620  def _get_spoolman_slots
 25625  def _slot_usable_g
 25634  def _slot_needs_spool_change
 25640  def _get_spool_remaining_g
 25664  def _check_restock_for_files
 25705  def api_ai_restock_check
 25717  def _get_required_weight_for_file
 25753  def _compute_estimated_cost
 25830  def _get_material_for_file
 25851  def _compute_eco_estimate
 25893  def api_eco_estimate
 25904  def _get_bambu_ams_slots
 25943  def _get_manual_filament_slots
 26003  def _tigertag_lookup_email
 26045  def _tigertag_login_throttled
 26059  def tigertag_password_login
 26125  def _tigertag_server_extra_roots
 26149  def _tigertag_studio_platform_bases
 26159  def _tigertag_studio_candidate_roots
 26187  def _tigertag_studio_scan_tokens
 26268  def tigertag_auto_detect_studio
 26350  def api_filament_spools
 26409  def _shop_site_key
 26421  def _load_ofd_shops
 26435  def _merge_ofd_shops
 26459  def load_useful_links
 26463  def _load_useful_links_base
 26484  def api_links
 26503  def _low_stock_thresholds
 26517  def _is_low_stock
 26526  def _spool_search_query
 26537  def _brand_key
 26542  def _shop_brand_aliases
 26559  def _shop_matches_brand
 26577  def _brand_shop_query
 26592  def _spool_buy_info
 26627  def api_filament_buy_links
 26668  def _prev_month
 26676  def _report_period_bounds
 26694  def _monthly_report_data
 26702  def _report_data_range
 26765  def api_report_monthly
 26784  def api_report_period
 26810  def build_report_pdf_bytes
 26892  def api_report_export
 26905  def api_report_export_native
 26939  def api_spool_report
 26996  def _model_ref_from_url
 27011  def _parse_remote_dt
 27028  def _fingerprint
 27033  def _printables_fetch_state
 27067  def _makerworld_fetch_state
 27092  def _thingiverse_fetch_state
 27112  def _insert_notification_once
 27128  def _model_updates_collect
 27148  def _thingiverse_token_for
 27162  def _check_one_model_update
 27228  def _model_updates_run
 27259  def api_model_updates_check
 27273  def api_model_updates_list
 27300  def api_model_updates_dismiss
 27321  def _append_stock_aware_warnings
 27402  def _filament_info_for_file
 27467  def _shop_norm
 27472  def _shop_tokens
 27476  def _hex_to_color_group
 27508  def _build_spool_spec
 27537  def _eval_product
 27558  def _shop_http_get
 27569  def _shop_platform
 27583  def _shop_origin
 27589  def _shop_base
 27599  def _price_str
 27607  def _shop_search_shopify
 27640  def _html_text
 27645  def _prestashop_parse_html
 27667  def _page_availability
 27679  def _shop_search_prestashop
 27727  def _shop_search_woocommerce
 27752  def _check_shop
 27784  def load_filament_shops
 27797  def _search_spool_in_shops
 27926  def api_filament_shop_availability
 27940  def api_filament_low_stock
 28000  def _restock_threshold_g
 28008  def _restock_key
 28012  def _restock_collect_spools
 28057  def _restock_forecast_days
 28065  def _forecast_daily_use
 28104  def api_filament_restock
 28173  def api_filament_restock_flag
 28200  def api_filament_restock_snooze
 28227  def _bed_fit
 28245  def _append_bed_fit_warnings
 28299  def api_pre_print_check
 28392  def api_filament_compatibility
 28462  def _slot_matches_material
 28474  def api_filament_printable_files
 28524  def api_filament_printable_now
 28597  def api_list_tigertag_spools
 28645  def _spool_import_norm
 28651  def _spool_import_color_hex
 28676  def _spool_import_read_table
 28714  def _spool_import_to_float
 28727  def _spool_import_cell_text
 28737  def _spool_import_parse
 28804  def api_manual_spools_import_preview
 28826  def api_manual_spools_import
 28869  def _consume_filament_slot
 28892  def get_local_ip
 28942  def api_slicers_installed
 28956  def api_slicers_discover
 28990  def api_slicers_discover_decline
 28998  def pwa_manifest
 29033  def api_network_info
 29043  def api_ping
 29071  def get_remote_state
 29076  def _set_remote_state
 29081  def _get_cloudflared_path
 29114  def start_remote_access
 29217  def restart_remote_access
 29223  def _kill_orphan_cloudflared
 29246  def stop_remote_access
 29266  def api_qrcode
 29336  def api_remote_access
 29346  def api_remote_access_toggle
 29368  def _remote_start_kwargs
 29376  def _normalize_custom_remote_url
 29404  def api_remote_access_custom
 29426  def api_remote_access_disable_custom
 29443  def api_remote_access_configure
 29471  def api_remote_access_disable_fixed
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
| `interface/script.js` | 29903 |
| `interface/style.css` | 11265 |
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
  7658  renderSources
  7669  window.openSourceTypes
  7683  window.toggleAllSourceTypes
  7688  window.saveSourceTypes
  7713  window.editSourceName
  7724  showConfirmModal
  7737  deleteSource
  7768  _kickFileAnalysis
  7779  loadFiles
  7854  pollScanProgress
  7927  updateScanBadge
  7945  showScanBadge
  7965  hideScanBadge
  7977  updateFooterCounts
  8002  _detailSortFn
  8022  _folderFilesSort
  8027  _headerSortValue
  8031  refreshFilePrintColumns
  8054  _detailDate
  8059  _detailDuration
  8076  buildDetailsHeader
  8105  applySorting
  8141  _applyThumbPausedUI
  8155  toggleThumbPause
  8166  startThumbProgressMonitor
  8238  _applySourceMap
  8248  _markNetworkSourcesDown
  8254  loadSourceStatus
  8276  _sourceStateHtml
  8280  _refreshSourceBadges
  8290  _loadDashboardSources
  8298  _renderDashboardSources
  8344  _fileInfoFetchMeta
  8364  _fileInfoLoadCostSettings
  8385  window.openFileInfoModal
  8692  renderFileCard
  8785  window.toggleSelectionMode
  8800  window.toggleFileSelection
  8822  window.selectAllFiles
  8828  updateSelectionCount
  8834  _stockConfirmMessage
  8838  _batchSpoolStep
  8908  _slicerBatchPost
  8922  window.sendSelectedToSlicer
  8949  window.deleteSelectedFiles
  8992  _pollRegeneratedThumbs
  9036  window.regenSelectedThumbnails
  9069  buildLibraryEmptyStateHTML
  9099  _libFolderCollapsed
  9100  _libFolderSave
  9120  renderFiles
  9180  buildFolderBlock
  9204  armMoreSentinel
  9231  renderChunk
  9275  startPendingThumbPolling
  9321  startThumbnailGeneration
  9327  processBatch
  9368  updateFileThumbnail
  9392  startThumbAutoRefresh
  9428  startThumbFailureMonitor
  9449  showThumbSummaryModal
  9502  loadTags
  9513  renderTagFilters
  9524  updateSidebarCounts
  9538  openTagModal
  9541  openTagManagerModal
  9600  createGlobalTag
  9631  applyTagsToFile
  9660  openBulkTagModal
  9677  openBulkRenameModal
  9696  _toggleBulkRenameFields
  9702  _computeBulkRenameName
  9730  window.updateBulkRenamePreview
  9752  window.applyBulkRename
  9798  applyTagsToSelection
  9828  window.deleteTag
  9856  window.editTag
  9881  updateThingiverseFooterStatus
  9888  _fillDownloadSources
  9904  loadDownloadSources
  9927  openDownloadModal
  9940  chooseDownloadFiles
  9982  handleDownload
 10010  startDownload
 10061  createDownloadToast
 10074  updateDownloadToast
 10091  removeDownloadToast
 10101  reorganizeDownloadToasts
 10112  cancelDownload
 10125  window.openCreateFolderModal
 10266  window.browseDownloadLocation
 10280  _filterByAdvancedFilters
 10298  applyFilters
 10318  toggleAstuceSubmenu
 10331  openFiltersModal
 10351  applyFiltersFromModal
 10389  resetFilters
 10431  renderSmartCollections
 10447  window.toggleSmartCollection
 10454  _loadSavedFilters
 10462  _persistSavedFilters
 10466  renderSavedFiltersList
 10483  window.saveCurrentFilterSet
 10505  window.applySavedFilterSet
 10528  window.deleteSavedFilterSet
 10534  renderFilterTagsModal
 10555  openFileWith
 10581  _fillPrinterSlicerSelect
 10594  _slicerLabelFor
 10599  _refreshSlicerPrinterHint
 10621  sendToSlicer
 10640  _loadSlicerQuickEstimate
 10681  _runPrePrintCheck
 10705  _loadProcessProfileSelect
 10743  _spoolDotHex
 10747  _spoolDotGradient
 10754  _spoolDotStyle
 10761  _slicerSpoolRefresh
 10787  _slicerSpoolRenderOptions
 10796  window.filterSlicerSpools
 10799  _loadSlicerSpoolBox
 10832  window.onSlicerSpoolChange
 10859  recenterViewerCamera
 10868  disposeViewer3D
 10928  _sourceUnavailableReason
 10946  showSourceUnavailablePopup
 10969  open3DViewer
 10986  sendViewerFileToSlicer
 10994  updatePlateNavUI
 11011  goToPlate
 11019  close3DViewer
 11044  makeAxisLabelSprite
 11066  buildAxisGizmo
 11090  _getViewerOrientationMatrix
 11102  setViewerOrientation
 11132  computeOverhangVertexColors
 11175  _scoreMeshOrientation
 11225  computeOrientationSuggestions
 11257  suggestBestOrientation
 11294  _explainOrientationSuggestion
 11320  _applySuggestedOrientation
 11331  toggleOverhangView
 11343  _viewerLiftRGB
 11350  _viewerLiftColorArray
 11361  _syncViewerColorAttr
 11369  _createViewerRenderer
 11389  load3DModel
 11566  loadSlicerSettings
 11606  _profileTypeMeta
 11614  loadSlicerProfiles
 11629  showSlicerAutoImportPopup
 11675  filterSlicerProfiles
 11680  filterSlicerProfilesByType
 11685  _populatePrinterSelects
 11711  _populateMaterialSelects
 11746  renderSlicerProfiles
 11819  reassignSlicerProfilePrinter
 11833  confirmSlicerProfileMatch
 11837  reassignSlicerProfileType
 11852  importSlicerProfiles
 11877  _confirmSlicerImportWithoutPrinters
 11890  window.openSlicerProfileFilePicker
 11898  window.openSlicerImportAssignModal
 11922  confirmSlicerImportAssign
 11972  autoDetectSlicerProfiles
 12001  importSlicerProfileJson
 12029  saveSlicerProfilesWatchDir
 12063  refreshSlicerProfiles
 12087  deleteSlicerProfile
 12106  _t3
 12114  requestProfileRecommendation
 12152  _fmtDurationSec
 12160  renderProfileSuggestions
 12199  _useSuggestedProfile
 12218  _refineSuggestionTime
 12253  renderProfileRecommendation
 12283  openNestingModal
 12296  runNesting
 12329  renderNestingPreview
 12365  requestBatchProfileRecommendation
 12404  sendNestedPlateToSlicer
 12411  _hexToRgb
 12415  _shadeColor
 12422  applyCustomAccent
 12429  clearCustomAccent
 12435  _getPaletteId
 12440  _getCustomColors
 12448  _saveCustomColors
 12454  applyCustomColors
 12459  _syncThemeColorMeta
 12465  applyPalette
 12472  _rgb2hsl
 12483  _hsl2hex
 12489  _paletteFromPixels
 12514  _buildPalette
 12532  _getMatchedPalette
 12539  _isMatchedActive
 12544  _applyMatchedPalette
 12551  _syncMatchedCard
 12562  _matchColorsToBackground
 12585  _cssColorToHex
 12595  _currentBgUrl
 12601  _getBgOpts
 12609  _bgFocusX
 12619  applyBackgroundImage
 12642  _downscaleImageToDataUrl
 12658  setBackgroundImageFromFile
 12672  resetBackgroundImage
 12676  removeBackgroundImage
 12681  refreshBackgroundControls
 12693  _wireBackgroundControls
 12718  buildThemeEditor
 12842  refreshThemeEditor
 12860  applyTheme
 12870  applyFabricant
 12873  initSettings
 12957  _accordIsPopup
 12960  _accordPopupKey
 12961  _accordClosePopup
 12971  _accordOpenPopup
 12984  toggleAccord
 13011  normalizeSpoolmanUrl
 13026  saveSpoolmanUrl
 13052  loadSpoolmanSettings
 13076  deleteSpoolmanUrl
 13100  loadOllamaSettings
 13128  applyAiEnabledUI
 13158  applyOrientationSuggestAiState
 13167  applyProfileRecommendAiState
 13179  applySosprintAiState
 13192  toggleAiEnabled
 13211  applyAutoScanUI
 13219  toggleAutoScanEnabled
 13238  saveAutoScanInterval
 13261  loadAutoScanSettings
 13275  loadThumbColorSetting
 13286  loadThumbPerfSetting
 13296  window.applyThumbPerf
 13309  _syncSplashTheme
 13327  _thumbIsManual
 13328  _syncThumbColorControls
 13336  window.setThumbManual
 13348  _followThumbColor
 13360  resetThumbColor
 13367  applyThumbColor
 13400  loadManualInventorySettings
 13412  toggleManualInventoryEnabled
 13438  applyLaunchAtStartupUI
 13447  toggleLaunchAtStartup
 13473  toggleLaunchMinimized
 13495  loadStartupSettings
 13525  formatCost
 13531  applyCurrencySymbols
 13537  _sourceLabelFor
 13544  renderSpoolsList
 13575  loadCostSpoolsFromInventory
 13609  updateSpoolPrice
 13616  setDefaultSpool
 13623  applyCommercialFlag
 13636  window.onCommercialToggle
 13646  onSettingsPrinterPowerSelectChange
 13656  loadPrintCostSettings
 13692  savePrintCostSettings
 13758  _renderQuoteLogoPreview
 13781  _fillQuoteSettingsForm
 13797  onQuoteLogoSelected
 13826  removeQuoteLogo
 13832  window.fillQuoteTermsDefault
 13834  saveQuoteSettings
 13875  toggleOllamaGuide
 13882  copyOllamaCmd
 13893  copyOllamaGuideCmd
 13899  ollamaErrorMessage
 13913  _aiProviderInfo
 13917  loadAiProviderSettings
 13928  refreshAiProviderUI
 13960  onAiProviderChange
 13990  saveAiProviderKey
 14011  deleteAiProviderKey
 14025  saveAiProviderModel
 14038  _aiCloudStatus
 14048  listAiProviderModels
 14068  testAiProvider
 14092  testOllamaConnection
 14142  recommendOllamaModel
 14208  saveOllamaSettings
 14224  ollamaAutoTag
 14285  ollamaAddSuggestedTag
 14330  mergeSosprintHypotheses
 14340  getSosprintFormValues
 14351  _sosprintSettingsMode
 14356  _sosprintProfileState
 14360  updateSosprintSettingsVisibility
 14374  getSosprintPrintSettings
 14399  loadSosprintProfiles
 14423  onSosprintProfileChange
 14439  onSosprintProfileStateChange
 14443  setSosprintPrintSettings
 14475  setSosprintPhoto
 14501  clearSosprintPhoto
 14573  runSosprintDiagnosis
 14718  renderSosprintSuspects
 14747  renderSosprintQuestionStep
 14775  resetSosprintInvestigation
 14785  resetSosprintResolveBox
 14911  loadSosprintHistory
 14960  resumeSosprintConversation
 15024  deleteSosprintConversation
 15228  getSpoolmanUrl
 15239  loadSpoolmanPage
 15307  loadSpoolmanServer
 15343  loadManualSpoolInventory
 15377  _manualSpoolFilterValue
 15385  _manualSpoolFilterState
 15394  _populateManualSpoolFilterOptions
 15414  _applyManualSpoolFiltersAndSort
 15438  _bindManualSpoolFilterListeners
 15464  renderManualSpoolGrid
 15472  _renderManualSpoolCards
 15566  openSpoolInventoryModal
 15649  saveSpoolInventoryEntry
 15684  openSpoolImportModal
 15717  previewSpoolImport
 15753  confirmSpoolImport
 15775  toggleArchiveManualSpool
 15788  deleteManualSpoolFromInventory
 15805  _tf
 15811  applyRoleUI
 15831  _extrasGetPrinters
 15840  _extrasPrinterOptions
 15845  _extrasNumInput
 15849  _initSpoolDetailExtras
 15865  _extrasFmtDate
 15869  _loadSpoolDrying
 15880  _dryPost
 15894  _renderSpoolDrying
 15967  _calibSummary
 15979  _loadSpoolCalib
 15992  _renderSpoolCalib
 16052  _loadSlicerCalibBox
 16081  _partCatLabel
 16086  openPartsModal
 16116  loadParts
 16164  _partsShowForm
 16199  _maintenancePartOptions
 16208  _maintenancePartOptionsHtml
 16214  _refreshMaintenancePartSelect
 16220  _handleMaintenanceResetPart
 16230  checkPartsLowAlerts
 16244  checkDryingDueAlerts
 16259  checkStellioExtrasAlerts
 16266  loadGuests
 16304  createGuest
 16322  _prePrintWarningHtml
 16347  _pushShowProviderFields
 16352  loadPushSettings
 16367  _collectPushSettings
 16377  savePushSettings
 16385  testPush
 16395  _collectMqttSettings
 16411  loadMqttSettings
 16431  refreshMqttStatus
 16443  saveMqttSettings
 16451  testMqtt
 16469  _reportFmtGrams
 16470  _reportFmtHours
 16471  _reportDelta
 16483  _reportTitle
 16487  _reportLoadFreq
 16490  _reportSaveFreq
 16492  _reportIso
 16493  _reportParseIso
 16495  _reportModel
 16521  _reportPeriodLabel
 16537  openMonthlyReport
 16587  _reportShift
 16599  loadReport
 16636  exportReportCsv
 16649  exportReport
 16687  _loadSpoolReport
 16723  loadModelUpdates
 16743  _renderModelUpdates
 16795  autoCheckModelUpdates
 16811  _detailFromSpoolman
 16836  _detailFromManual
 16855  _detailFromTigerTag
 16877  _typicalTempsFor
 16882  showSpoolDetailPopup
 16992  renderSpoolmanGrid
 17045  updateAccountBadge
 17061  showAccountKeyConfigured
 17067  showAccountKeyInput
 17088  saveAccountKey
 17113  nexprintBrowserLogin
 17159  platformBrowserLogin
 17209  makerWorldStep1
 17239  makerWorldStep2
 17261  makerWorldReset
 17271  makerWorldShowLogin
 17279  makerWorldOnConnected
 17296  makerWorldDisconnect
 17312  tigerTagAutoDetectStudio
 17338  tigerTagPasswordLogin
 17367  loadTigerTagStudioDir
 17376  saveTigerTagStudioDir
 17407  tigerTagOnConnected
 17419  tigerTagShowLogin
 17427  tigerTagDisconnect
 17444  loadTigerTagSpools
 17463  startTigerTagAutoRefresh
 17478  _materialRank
 17493  _materialSections
 17515  _observeMaterialGrid
 17526  _fitMaterialBodies
 17560  _spoolGroupKey
 17564  _spoolGroupBadge
 17572  _openSpoolGroupPopup
 17598  _deleteSpoolFromGroup
 17614  renderTigerTagGrid
 17665  loadAccountBadges
 17712  setupNavDragAndDrop
 17749  getNavOrderFromList
 17752  applyNavOrderToSidebar
 17760  applyNavOrderToList
 17768  onNavOrderChanged
 17782  loadNavOrder
 17805  setupEventListeners
 17865  loadSecurityQuestionFor
 17946  showRecoveryCodeModal
 18006  updateHeaderVisibilityForPage
 18043  resetGlobalSearch
 18108  openMobileSidebar
 18113  closeMobileSidebar
 18118  toggleMobileSidebar
 18148  setPluginUpdatesBadge
 18160  refreshPluginUpdatesBadge
 18177  applyLibraryView
 18237  _uploadDroppedFiles
 18274  window.__stellioHandleDroppedPaths
 18428  handleFilePicker
 18463  rebuildFilteredFiles
 18494  _photoErr
 18505  _photoResize
 18513  _photoRefreshIndex
 18535  window._photoIndexCtl
 18540  window.openPhotoSearch
 18601  cancelSemanticSearch
 18623  isSemanticQuery
 18631  setSearchMode
 18656  runSemanticSearch
 18733  handleSearchInput
 18782  clearSearchInput
 18794  getRecentSearches
 18802  saveRecentSearch
 18811  removeRecentSearch
 18816  clearRecentSearches
 18820  renderRecentSearchesDropdown
 18858  setupRecentSearches
 18887  openMobileSearch
 18892  closeMobileSearch
 18900  toggleNavItem
 18991  _openInPcSlicer
 19013  _confirmSendToSlicer
 19174  window.selectFolderFiles
 19191  updateFolderSelectionBar
 19212  window.sendFolderSelectionToSlicer
 19222  window.clearFolderSelection
 19233  window.testFolderFiles
 19234  window.testBatchSend
 19235  window.testBatchPreview
 19253  loadRepairFiles
 19274  _repairCountLabel
 19278  updateRepairHero
 19295  renderRepairFiles
 19313  scanUnanalyzedFiles
 19363  updateRepairBadge
 19371  showRepairDiff
 19416  window.repairFile
 19461  window.repairAndRegenThumb
 19510  loadConverterFiles
 19525  getConverterFilteredList
 19540  renderConverterFiles
 19572  window.toggleConverterFileSelection
 19580  updateConverterActionState
 19602  window.convertSingleFile
 19985  checkPrinterCompatibility
 20021  displayCompatibilityIndicator
 20071  window.addPrinter
 20165  window.loadBambuddyPrinters
 20186  window.editPrinter
 20253  window.loadStats
 20372  _getRatingReasonLabels
 20384  _renderHistoryCostBadge
 20398  toggleCostEditor
 20421  saveHistoryCost
 20457  _renderHistoryRatingBlock
 20480  _resetHistoryRating
 20495  toggleFailureReasonPicker
 20509  _onFailureReasonChange
 20522  confirmFailureRating
 20532  rateHistoryEntry
 20554  _populateHistoryPlatformFilter
 20567  window.applyHistoryFilters
 20571  window.resetHistoryFilters
 20583  _historyFilterParams
 20596  _historyWeekLabel
 20607  _renderHistoryPager
 20620  window.historyGoToWeek
 20626  window.loadHistory
 20741  _refreshHistoryDay
 20750  _historyTraceChip
 20758  _historyTraceButton
 20766  window.toggleHistoryDay
 20774  _checkHistoryFileExists
 20784  window.viewHistoryFile
 20792  window.reprintHistoryFile
 20801  loadDownloadHistory
 20847  _blinkFileCard
 20867  _resolveLibraryPath
 20877  window.goToFileInLibrary
 20944  window.clearDownloadHistory
 20956  window.deleteHistoryEntry
 20970  window.clearAllHistory
 20987  loadPrinters
 20998  formatDuration
 21008  renderPrinters
 21062  _setupPrinterCardCameras
 21080  _startPrinterCardCamera
 21097  _stopPrinterCardCamera
 21110  _isResin
 21111  _printerOfflineLogoHtml
 21117  _setPrinterCardOffline
 21138  stopAllPrinterCardCameras
 21144  _costElecLabel
 21146  getPrinterIcon
 21154  _renderSpoolChips
 21181  _miniWidgetSuppressed
 21185  _applyMiniWidgetVisibility
 21197  _updateMiniPrinterWidget
 21224  window.dismissMiniPrinterWidget
 21230  window._openMiniWidgetTarget
 21240  _normalizePrintJobName
 21250  _findLibraryFileForPrintJob
 21265  _printJobThumbError
 21271  _updatePrinterCardJob
 21302  initAccountCardsCollapsible
 21331  refreshAllPrinters
 21418  _checkMaintenanceBadge
 21441  openMaintenanceModal
 21590  renderMaintenanceBrandRecommendations
 21613  onMaintenanceBrandChange
 21629  quickAddRecommendedTask
 21646  loadMaintenanceTasks
 21674  renderMaintenanceTasks
 21717  toggleEditMaintenanceTask
 21741  saveMaintenanceTaskEdit
 21765  addMaintenanceTask
 21789  resetMaintenanceTask
 21803  deleteMaintenanceTask
 21817  addManualHours
 21839  startMaintenanceDueChecker
 21845  checkMaintenanceDueGlobal
 21862  showMaintenanceAlertPopup
 21886  checkLowStockOnStartup
 21898  showLowStockToast
 21934  showLowStockListPopup
 21968  _openShopUrl
 21972  showLowStockShopPopup
 22110  openPrinterMonitor
 22134  initMonitorUI
 22196  fetchAndUpdateMonitor
 22203  updateMonitorUI
 22278  _formatPrinterFinishedAt
 22291  loadPrinterCamera
 22325  closePrinterMonitor
 22339  renderTempRow
 22348  refreshPrinterStatus
 22353  deletePrinter
 22371  window.openAddPrinterModal
 22388  _printerTypeLabel
 22393  window.discoverPrinters
 22433  window.applyDiscoveredPrinter
 22459  window.togglePrinterFields
 22508  window.manualCheckUpdate
 22844  window.showQuitConfirmation
 22891  loadAppVersion
 22917  onDiagnosticAccordToggle
 22932  refreshDebugSessionStatus
 22946  enableDebugSessionAndRestart
 22974  startDiagnosticConsolePoll
 22984  stopDiagnosticConsolePoll
 22990  pollDiagnosticConsole
 23025  _journalFolder
 23031  openJournalModal
 23037  loadJournal
 23068  undoJournalEntry
 23080  _loadDashboardHealth
 23101  openHealthAlertsPopup
 23135  _trashKindLabel
 23139  _trashLeft
 23145  _trashSub
 23154  _fetchTrashItems
 23163  _updateTrashBadge
 23169  refreshTrashBadge
 23175  showTrashedToast
 23190  _loadDashboardTrash
 23210  _trashRefreshViews
 23219  restoreTrashItem
 23235  window.restoreTrashBatch
 23237  purgeTrashItem
 23250  emptyTrash
 23263  saveTrashRetention
 23271  openTrashModal
 23277  loadTrashModal
 23306  _loadDashboardChangelog
 23327  _healthDuration
 23332  _healthRows
 23354  refreshDiagnosticHealth
 23375  copyDiagnosticHealth
 23393  cancelIntegrityCheck
 23399  cancelThumbQueue
 23411  clearDiagnosticConsole
 23417  exportDiagnosticLogs
 25333  _applyCostSpoolSelection
 25345  _applyCostPrinterSelection
 26238  _isHiddenPlatePath
 26242  projectFileThumb
 26253  window.openProjectFile3D
 26268  window.openProjectFileInSlicer
 26274  refreshProjectsViews
 26283  _pickerShowError
 26289  _pickerClearError
 26301  renderProjectsGrid
 26337  window.setProjectsFilter
 26344  loadProjects
 26364  renderProjectCard
 26398  window.openProjectFormModal
 26442  window.saveProjectForm
 26480  window.deleteProjectConfirm
 26494  window.openProjectDetailModal
 26518  _gcodeItemHtml
 26548  window.openProjectGcodeInSlicer
 26561  window.downloadProjectGcode
 26587  _projectGcodeSectionHtml
 26600  window.uploadProjectGcodes
 26621  window.openFileGcodesModal
 26643  _renderFileGcodes
 26661  window.uploadFileGcodes
 26682  window.deleteFileGcode
 26692  window.saveProjectGcodeNotes
 26700  window.deleteProjectGcode
 26709  refreshProjectDetail
 26763  _scheduleProjectDetailRefresh
 26792  window.updateProjectFileQty
 26812  window.setProjectFileNeeded
 26827  window.removeProjectFile
 26841  window.openProjectFilePicker
 26848  window.openAddToProjectModal
 26927  window.openProjectFormForFile
 26934  window.confirmAddFileToProjects
 26954  window.confirmAddFilesToProject
 26975  window.openSelectionProjectModal
 27008  window.selectionOpenNewProject
 27015  window.selectionOpenExistingProjectList
 27044  window.confirmSendSelectionToProjects
 27066  _detectMobileBrowserContext
 27081  _renderPwaBrowserHint
 27113  window.openRemoteQRModal
 27119  window.openApkQRModal
 27141  window.copyApkDownloadUrl
 27152  window.setQrFormat
 27164  _loadQrCode
 27197  window.toggleRemoteAccessEnabled
 27224  window.loadRemoteAccess
 27303  window.saveFixedRemoteAccess
 27335  window.disableFixedRemoteAccess
 27356  window.saveCustomRemoteAccess
 27389  window.disableCustomRemoteAccess
 27410  window.copyRemoteUrl
 27553  suggestBedSize
 27563  applyBedSizeSuggestion
 27590  _reportRoundRect
 27594  _reportFit
 27600  _reportLoadImage
 27608  _renderPrintReportCanvas
 27700  window.openPrintReport
 27760  _workshopStatusInfo
 27767  _workshopTileHtml
 27794  _workshopRefresh
 27816  _workshopTick
 27820  _workshopKeepAwake
 27823  window.openWorkshopMode
 27880  window.onPrinterMeterKindChange
 27893  _collectMeterConfig
 27906  _fillMeterFields
 27919  window.testPrinterMeter
 27950  _refreshMeters
 27967  _startMeterPolling
 27972  window.openEnergyModal
 27992  _renderEnergy
 28025  window.deleteEnergySession
 28034  _fmtBytes
 28035  window.openTimelapseModal
 28055  _renderTimelapseList
 28090  window.saveTimelapseInterval
 28098  window.deleteTimelapse
 28106  loadTimelapsesPage
 28135  window.openStatusLinksModal
 28204  _acctCollapsedState
 28205  _acctSaveCollapsed
 28206  _acctResetOpen
 28208  refreshAcctModelsNav
 28235  _acctDate
 28241  _acctCard
 28269  loadAcctModels
 28315  _acctDestPopup
 28392  _acctDownloadUrls
 28454  runAcctDiagnostic
 28478  loadPrintablesAccount
 28490  savePrintablesAccount
 28503  disconnectPrintables
 28513  exportSpoolTag
 28526  _ofdLoadStatus
 28550  _ofdSearch
 28576  _ofdAdd
 28591  _ofdRefresh
 28603  _ofdImportFile
 28618  _optPick
 28637  _optImport
 28652  _ofdTab
 28663  openFilamentCatalogModal
 28839  _fetchPrintedFiles
 28845  _printedBaseName
 28846  _printedBadges
 28853  _printedWhen
 28858  removePrintedFile
 28874  loadPrintedPage
 28881  renderPrintedPage
 28925  _loadDashboardPrinted
 29016  runMerge3mf
 29092  _refreshLicenseBadge
 29106  _initLicenseBadge
 29182  _getUsageProfile
 29183  applyUsageProfile
 29367  window.StellioServerSlice
 29513  window.StellioExt
 29865  _collapseAllSections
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
| `de.json` | 4263 |
| `en.json` | 4263 |
| `es.json` | 4263 |
| `fr.json` | 4263 |
| `it.json` | 4263 |
| `ja.json` | 4263 |
| `pt.json` | 4263 |
| `zh.json` | 4263 |

## 8. Autres dossiers

| Dossier | Contenu | Fichiers |
|---|---|---|
| `tests/` | tests Pytest (API, navigateur avec Playwright) et vérifications du relais en Node (`*.mjs`) | 127 |
| `tools/` | outils de maintenance (génération de cartes, signature de plugins, notes de version, démarrage à blanc) | 446 |
| `sdk/` | SDK Python et JavaScript de l'API publique | 15 |
| `browser-extension/` | extension « Envoyer vers Stellio » (Chrome, Edge, Firefox) | 9 |
| `relay/` | relais Cloudflare Worker des signalements (issues GitHub) et nettoyage des pièces jointes | 5 |
| `apk-src/` | application Android compagnon (Java) | 22 |
| `packaging/` | lanceur et fichiers de construction des installateurs | 3 |
| `docs/` | documentation (architecture, sécurité, API, plugins, confidentialité, traductions du README) | 266 |
| `.github/` | workflows de construction, de signature et de publication | 11 |

Tests : 116 fichiers `tests/test_*.py`. Instantané des routes : `docs/routes.json` (`python tests/route_contract.py --update` après un ajout de route).
