# CODEMAP — Stellio v1.5.0

Carte de navigation du code, **générée** par `tools/gen_codemap.py` (numéros de ligne exacts pour cette version). Ne pas la modifier à la main : relancer le script. L'ancienne carte rédigée à la main (jusqu'à la 1.0.7, numéros de ligne périmés) est conservée dans `docs/CODEMAP-historique.md`.

## 1. Vue d'ensemble

| Élément | Fichier | Lignes |
|---|---|---|
| Serveur Flask (routes, base SQLite, services) | `main.py` | 31796 |
| Interface (une seule page) | `interface/index.html` | 6121 |
| Logique de l'interface | `interface/script.js` | 30514 |
| Styles | `interface/style.css` | 11619 |

- Version : `CURRENT_VERSION = "1.5.0"` (`main.py` l.2246).
- Pas de framework front : les pages sont des `<div class="page" id="page-*">` affichées/masquées, les fenêtres ont l'id `modal-*`.
- Toutes les chaînes de l'interface passent par l'i18n (`languages/*.json`, `data-i18n` / `I18N.t`).

## 2. `main.py` — routes

| Ligne | Méthodes | Chemin | Fonction |
|---|---|---|---|
| 6322 | POST | `/api/csp-report` | `api_csp_report` |
| 9806 | POST | `/api/files/analyze` | `api_analyze_file` |
| 9898 | GET | `/` | `index` |
| 9898 | GET | `/index.html` | `index` |
| 9903 | GET | `/script.js` | `ui_script` |
| 9908 | GET | `/paged.js` | `ui_paged_script` |
| 9913 | GET | `/v113.js` | `ui_v113_script` |
| 9919 | GET | `/planning.js` | `ui_planning_script` |
| 9926 | GET | `/suite.js` | `suite_js` |
| 9931 | GET | `/assistant.js` | `ui_assistant_script` |
| 9936 | GET | `/api_tokens.js` | `ui_api_tokens_script` |
| 9941 | GET | `/loginlog.js` | `ui_loginlog_script` |
| 9946 | GET | `/trace.js` | `ui_trace_script` |
| 9950 | GET | `/management.js` | `ui_management_script` |
| 9954 | GET | `/filament_tags.js` | `ui_filament_tags_script` |
| 9959 | GET | `/style.css` | `ui_style` |
| 9964 | GET | `/sw.js` | `ui_service_worker` |
| 10024 | GET | `/api/auth/first-launch` | `api_first_launch` |
| 10080 | POST | `/api/auth/register` | `api_register` |
| 10136 | POST | `/api/auth/login` | `api_login` |
| 10185 | POST | `/api/auth/logout` | `api_logout` |
| 10201 | GET | `/api/auth/me` | `api_me` |
| 10221 | POST | `/api/auth/first-login` | `api_first_login` |
| 10259 | GET | `/api/auth/accounts` | `api_accounts_list` |
| 10275 | POST | `/api/auth/accounts` | `api_accounts_create` |
| 10312 | GET | `/api/auth/guests` | `api_guests_list` |
| 10327 | POST | `/api/auth/guests` | `api_guests_create` |
| 10351 | PUT | `/api/auth/guests/<int:guest_id>` | `api_guests_update` |
| 10372 | DELETE | `/api/auth/guests/<int:guest_id>` | `api_guests_delete` |
| 10388 | GET | `/api/auth/security-question` | `api_get_security_question` |
| 10420 | POST | `/api/auth/recovery-code/regenerate` | `api_regenerate_recovery_code` |
| 10440 | POST | `/api/auth/reset-with-recovery` | `api_reset_with_recovery` |
| 10487 | GET | `/api/app-config` | `api_app_config` |
| 10497 | GET | `/api/sources` | `api_get_sources` |
| 10576 | GET | `/api/sources/status` | `api_sources_status` |
| 10630 | GET | `/api/sources/suggestions` | `api_source_suggestions` |
| 10682 | POST | `/api/sources` | `api_add_source` |
| 10726 | POST | `/api/sources/drop` | `api_add_sources_from_drop` |
| 10797 | POST | `/api/files/upload-drop` | `api_upload_dropped_files` |
| 10877 | PUT | `/api/sources/<int:source_id>` | `api_update_source` |
| 10930 | DELETE | `/api/sources/<int:source_id>` | `api_delete_source` |
| 11004 | GET | `/api/accounts` | `api_get_accounts` |
| 11022 | GET | `/api/accounts/<platform>` | `api_get_account` |
| 11045 | GET | `/api/accounts/<platform>/key` | `api_get_account_key` |
| 11069 | POST | `/api/accounts/thingiverse/validate` | `validate_thingiverse_account` |
| 11156 | POST | `/api/accounts` | `api_save_account` |
| 11334 | POST | `/api/accounts/nexprint/browser-login` | `api_nexprint_browser_login` |
| 11417 | GET | `/api/accounts/nexprint/browser-login/status` | `api_nexprint_browser_login_status` |
| 11589 | POST | `/api/accounts/<platform>/browser-login` | `api_platform_browser_login` |
| 11696 | GET | `/api/accounts/<platform>/browser-login/status` | `api_platform_browser_login_status` |
| 11705 | POST | `/api/accounts/printables` | `api_save_printables_account` |
| 11729 | DELETE | `/api/accounts/<platform>` | `api_delete_account` |
| 11803 | GET | `/api/file/mesh` | `api_file_mesh` |
| 11942 | GET | `/api/file/plate-count` | `api_file_plate_count` |
| 12179 | POST | `/api/files/split-plates` | `api_split_plates` |
| 12258 | GET | `/api/files/split-plates/<job_id>` | `api_split_plates_status` |
| 12269 | POST | `/api/files/split-plates/<job_id>/cancel` | `api_split_plates_cancel` |
| 12427 | POST | `/api/ui/activity` | `api_ui_activity` |
| 12436 | GET | `/api/thumb` | `api_get_thumb` |
| 12611 | GET | `/api/thumb/failures` | `api_thumb_failures` |
| 12623 | POST | `/api/thumb/check` | `api_check_thumb` |
| 12766 | GET | `/api/journal` | `api_journal_list` |
| 12796 | POST | `/api/journal/undo` | `api_journal_undo` |
| 12839 | POST | `/api/thumb/cancel` | `api_thumb_cancel` |
| 12865 | GET | `/api/thumb/progress` | `api_thumb_progress` |
| 12904 | POST | `/api/thumb/pause` | `api_thumb_pause` |
| 12915 | GET | `/api/thumb/summary` | `api_thumb_summary` |
| 12925 | POST | `/api/thumb/generate-now` | `api_generate_thumb_now` |
| 12964 | POST | `/api/thumb/regen-batch` | `api_regen_thumb_batch` |
| 13005 | POST | `/api/analysis/run` | `api_analysis_run` |
| 13013 | POST | `/api/files/analyze-now` | `api_analyze_now` |
| 13025 | GET | `/api/tags` | `api_get_tags` |
| 13037 | POST | `/api/tags` | `api_create_tag` |
| 13061 | PUT | `/api/tags/<int:tag_id>` | `api_update_tag` |
| 13086 | DELETE | `/api/tags/<int:tag_id>` | `api_delete_tag` |
| 13104 | POST | `/api/tags/restore` | `api_restore_tag` |
| 13129 | POST | `/api/files/tags` | `api_assign_tags` |
| 13157 | POST | `/api/files/tags/bulk-add` | `api_assign_tags_bulk_add` |
| 13912 | GET | `/api/files/print-columns` | `api_file_print_columns` |
| 14034 | GET | `/api/files/summary` | `api_files_summary` |
| 14063 | POST | `/api/files/lookup` | `api_files_lookup` |
| 14095 | GET | `/api/files` | `api_get_files` |
| 14299 | GET | `/api/files/changes` | `api_check_changes` |
| 14339 | POST | `/api/files/invalidate-cache` | `api_invalidate_cache_route` |
| 14345 | GET | `/api/scan/status` | `api_scan_status` |
| 14351 | GET | `/api/scan/delta` | `scan_delta` |
| 14373 | POST | `/api/files/share` | `api_create_share_link` |
| 14409 | GET | `/api/slicer-fetch/<token>/<path:fname>` | `slicer_fetch_file` |
| 14441 | GET | `/share/<token>` | `download_shared_file` |
| 14488 | GET | `/api/peer/handshake` | `api_peer_handshake` |
| 14498 | POST | `/api/peer/receive-file` | `api_peer_receive_file` |
| 14737 | POST | `/api/files/open-with` | `api_open_file_with` |
| 14776 | GET | `/api/files/exists` | `api_file_exists` |
| 14834 | POST | `/api/files/restore-batch` | `api_restore_trash_batch` |
| 14915 | POST | `/api/files/rename` | `api_rename_file` |
| 14984 | GET | `/api/files/duplicates` | `api_find_duplicates` |
| 15098 | GET | `/api/files/duplicates/similar` | `api_find_similar_duplicates` |
| 15195 | GET | `/api/stats` | `api_get_stats` |
| 15337 | GET | `/api/print-history` | `api_get_print_history` |
| 15442 | DELETE | `/api/print-history/<int:entry_id>` | `api_delete_print_history` |
| 15460 | DELETE | `/api/print-history/clear` | `api_clear_print_history` |
| 15500 | POST | `/api/print-history/manual` | `api_manual_print_history` |
| 15600 | GET | `/api/printed-files` | `api_printed_files` |
| 15624 | DELETE | `/api/print-history/by-file` | `api_print_history_delete_by_file` |
| 15689 | POST | `/api/print-history/sent` | `api_print_history_mark_sent` |
| 15718 | GET | `/api/print-history/by-file` | `api_print_history_by_file` |
| 15750 | POST | `/api/print-history/<int:entry_id>/rate` | `api_rate_print_history` |
| 15791 | POST | `/api/print-history/<int:entry_id>/cost` | `api_set_print_history_cost` |
| 15835 | GET | `/api/print-photos` | `api_get_print_photos` |
| 15865 | POST | `/api/print-photos` | `api_add_print_photo` |
| 15917 | GET | `/api/print-photos/<int:photo_id>/image` | `api_get_print_photo_image` |
| 15936 | PATCH | `/api/print-photos/<int:photo_id>` | `api_update_print_photo` |
| 15954 | DELETE | `/api/print-photos/<int:photo_id>` | `api_delete_print_photo` |
| 15975 | POST | `/api/browse-folder` | `api_browse_folder` |
| 15997 | POST | `/api/files/move` | `api_move_file` |
| 16091 | POST | `/api/files/decompress` | `api_decompress_archive` |
| 16156 | POST | `/api/archive/extract-entry` | `api_archive_extract_entry` |
| 16195 | POST | `/api/files/cleanup-archive` | `api_cleanup_archive` |
| 17191 | POST | `/api/slicer/pre-slice-estimate` | `api_request_slice_estimate` |
| 17236 | GET | `/api/slicer/pre-slice-estimate` | `api_get_slice_estimate` |
| 17635 | GET | `/api/slicer/process-profiles` | `api_slicer_process_profiles` |
| 17690 | POST | `/api/slicer/send` | `api_send_to_slicer` |
| 17918 | POST | `/api/slicer/send-batch` | `api_slicer_send_batch` |
| 18033 | POST | `/api/picker/folder` | `api_pick_folder` |
| 18053 | POST | `/api/picker/file` | `api_pick_file` |
| 18078 | POST | `/api/test-connection` | `api_test_connection` |
| 18176 | POST | `/api/download/create-folder` | `api_create_download_folder` |
| 18338 | GET | `/api/download/progress/<int:download_id>` | `api_download_progress` |
| 18353 | POST | `/api/download/cancel/<int:download_id>` | `api_download_cancel` |
| 18893 | POST | `/api/accounts/makerworld/login` | `makerworld_login_step1` |
| 18926 | POST | `/api/accounts/makerworld/verify` | `makerworld_login_step2` |
| 18955 | DELETE | `/api/accounts/makerworld/disconnect` | `makerworld_disconnect` |
| 19491 | POST | `/api/download/preview` | `api_download_preview` |
| 19536 | POST | `/api/download` | `api_download_file` |
| 20288 | GET | `/api/download-history` | `api_get_download_history` |
| 20307 | DELETE | `/api/download-history/clear` | `api_clear_download_history` |
| 20323 | GET | `/api/file/data` | `api_get_file_data` |
| 20379 | GET | `/api/model-notes` | `api_model_notes_get` |
| 20394 | PUT | `/api/model-notes` | `api_model_notes_put` |
| 20419 | GET | `/api/favorites` | `api_get_favorites` |
| 20439 | POST | `/api/favorites` | `api_toggle_favorite` |
| 20477 | GET | `/api/print-queue` | `api_get_print_queue` |
| 20495 | POST | `/api/print-queue` | `api_add_to_print_queue` |
| 20530 | DELETE | `/api/print-queue` | `api_remove_from_print_queue` |
| 20553 | POST | `/api/print-queue/reorder` | `api_reorder_print_queue` |
| 20577 | POST | `/api/presence/heartbeat` | `api_presence_heartbeat` |
| 20603 | GET | `/api/presence/active` | `api_presence_active` |
| 20631 | GET | `/api/notifications` | `api_get_notifications` |
| 20859 | POST | `/api/notifications` | `api_create_notification` |
| 20901 | POST | `/api/notifications/<int:notif_id>/read` | `api_mark_notification_read` |
| 20967 | GET | `/api/notifications/all` | `api_notifications_all` |
| 21000 | POST | `/api/notifications/clear-read` | `api_notifications_clear_read` |
| 21012 | POST | `/api/notifications/read-all` | `api_mark_all_notifications_read` |
| 21031 | DELETE | `/api/notifications/<int:notif_id>` | `api_delete_notification` |
| 21060 | GET | `/api/projects` | `api_get_projects` |
| 21102 | POST | `/api/projects` | `api_create_project` |
| 21135 | GET | `/api/projects/<int:project_id>` | `api_get_project` |
| 21181 | PUT | `/api/projects/<int:project_id>` | `api_update_project` |
| 21212 | DELETE | `/api/projects/<int:project_id>` | `api_delete_project` |
| 21248 | POST | `/api/projects/restore` | `api_restore_project` |
| 21281 | POST | `/api/projects/<int:project_id>/files` | `api_add_project_files` |
| 21315 | PUT | `/api/projects/<int:project_id>/files` | `api_update_project_file` |
| 21914 | GET | `/api/feedback/config` | `api_feedback_config` |
| 21925 | GET | `/api/system/modules` | `api_system_modules` |
| 22212 | GET | `/api/diagnostic/health` | `api_diagnostic_health` |
| 22235 | GET,PUT,DELETE | `/api/work/draft/<kind>` | `api_work_draft` |
| 22284 | GET | `/api/diagnostic/files` | `api_diagnostic_files` |
| 22310 | POST | `/api/diagnostic/files/repair` | `api_diagnostic_files_repair` |
| 22335 | GET | `/api/logs/export` | `api_export_logs` |
| 22347 | POST | `/api/logs/export-native` | `api_export_logs_native` |
| 22380 | GET | `/api/logs/tail` | `api_logs_tail` |
| 22420 | GET | `/api/debug/session` | `api_debug_session_status` |
| 22426 | POST | `/api/debug/enable` | `api_debug_session_enable` |
| 22439 | GET | `/api/settings` | `api_get_settings` |
| 22476 | POST | `/api/settings/undo` | `api_undo_settings` |
| 22490 | POST | `/api/settings` | `api_save_settings` |
| 22629 | GET | `/api/suggestions` | `api_get_suggestions` |
| 22690 | GET | `/api/onboarding/status` | `api_onboarding_status` |
| 22724 | POST | `/api/onboarding/dismiss` | `api_onboarding_dismiss` |
| 22737 | GET | `/api/changelog/latest` | `api_changelog_latest` |
| 22763 | GET | `/api/changelog/recent` | `api_changelog_recent` |
| 22784 | POST | `/api/changelog/seen` | `api_changelog_seen` |
| 23686 | GET | `/api/update/check` | `api_check_update` |
| 23710 | GET | `/api/update/version` | `api_get_version` |
| 23719 | POST | `/api/update/download` | `api_download_update` |
| 23750 | POST | `/api/update/install` | `api_install_update` |
| 23779 | GET | `/api/update/last-failure` | `api_update_last_failure` |
| 23788 | POST | `/api/update/last-failure/dismiss` | `api_update_last_failure_dismiss` |
| 23795 | GET | `/api/printers` | `api_get_printers` |
| 23835 | POST | `/api/printers` | `api_add_printer` |
| 23897 | GET | `/api/printers/discover` | `api_discover_printers` |
| 23960 | GET | `/api/printers/<int:pid>/job-thumb` | `api_printer_job_thumb` |
| 23988 | GET | `/api/printers/<int:pid>/status` | `api_printer_status` |
| 24043 | POST | `/api/printers/<int:pid>/upload` | `api_printer_upload` |
| 24074 | PUT | `/api/printers/<int:pid>/brand` | `api_printer_set_brand` |
| 24098 | PUT | `/api/printers/<int:pid>/power` | `api_printer_set_power` |
| 24127 | GET | `/api/printers/<int:pid>/camera/stream` | `api_printer_camera_stream` |
| 24172 | PUT | `/api/printers/<int:pid>` | `api_edit_printer` |
| 24259 | DELETE | `/api/printers/<int:pid>` | `api_delete_printer` |
| 24381 | POST | `/api/bambuddy/printers` | `api_bambuddy_printers` |
| 24414 | GET | `/api/printers/<int:pid>/camera/bambuddy` | `api_printer_camera_bambuddy` |
| 24817 | GET | `/api/printers/<int:pid>/camera` | `api_printer_camera` |
| 24885 | GET | `/api/printers/<int:pid>/maintenance` | `api_printer_maintenance_list` |
| 24942 | POST | `/api/printers/<int:pid>/maintenance` | `api_printer_maintenance_create` |
| 24981 | POST | `/api/printers/maintenance/<int:task_id>/reset` | `api_printer_maintenance_reset` |
| 25021 | PUT | `/api/printers/maintenance/<int:task_id>` | `api_printer_maintenance_update` |
| 25060 | DELETE | `/api/printers/maintenance/<int:task_id>` | `api_printer_maintenance_delete` |
| 25078 | POST | `/api/printers/<int:pid>/hours/add` | `api_printer_add_hours` |
| 25104 | GET | `/api/printers/maintenance/due` | `api_printer_maintenance_due` |
| 25342 | POST | `/api/app/quit` | `api_quit_app` |
| 25370 | POST | `/api/app/save-cache` | `api_save_cache` |
| 25606 | POST | `/api/sos-print/gcode/analyze` | `api_sos_print_gcode_analyze` |
| 25644 | POST | `/api/ollama/sos-print/questions` | `api_ollama_sos_print_questions` |
| 25760 | POST | `/api/ollama/sos-print/next-question` | `api_ollama_sos_print_next_question` |
| 26013 | POST | `/api/ollama/sos-print` | `api_ollama_sos_print` |
| 26280 | GET | `/api/sos-print/conversations` | `api_sos_print_conversations_list` |
| 26303 | GET | `/api/sos-print/conversations/<int:conv_id>` | `api_sos_print_conversation_get` |
| 26312 | DELETE | `/api/sos-print/conversations/<int:conv_id>` | `api_sos_print_conversation_delete` |
| 26340 | GET | `/api/sos-print/conversations/photo/<path:filename>` | `api_sos_print_conversation_photo` |
| 26362 | POST | `/api/sos-print/conversations/<int:conv_id>/photo` | `api_sos_print_conversation_add_photo` |
| 26387 | POST | `/api/sos-print/conversations/<int:conv_id>/resolve` | `api_sos_print_conversation_resolve` |
| 26419 | POST | `/api/sos-print/conversations/<int:conv_id>/reopen` | `api_sos_print_conversation_reopen` |
| 26429 | POST | `/api/ollama/semantic-search` | `api_ollama_semantic_search` |
| 26757 | POST | `/api/ollama/recommend-profile` | `api_ollama_recommend_profile` |
| 27008 | POST | `/api/nesting/arrange` | `api_nesting_arrange` |
| 27111 | POST | `/api/ollama/recommend-profile-batch` | `api_ollama_recommend_profile_batch` |
| 27286 | GET | `/api/ai/restock-check` | `api_ai_restock_check` |
| 27474 | GET | `/api/eco/estimate` | `api_eco_estimate` |
| 27640 | POST | `/api/accounts/tigertag/login` | `tigertag_password_login` |
| 27849 | POST | `/api/accounts/tigertag/auto-detect-studio` | `tigertag_auto_detect_studio` |
| 27931 | GET | `/api/filament/spools` | `api_filament_spools` |
| 28065 | GET | `/api/links` | `api_links` |
| 28208 | GET | `/api/filament/buy-links` | `api_filament_buy_links` |
| 28346 | GET | `/api/reports/monthly` | `api_report_monthly` |
| 28365 | GET | `/api/reports/period` | `api_report_period` |
| 28473 | POST | `/api/reports/export` | `api_report_export` |
| 28486 | POST | `/api/reports/export-native` | `api_report_export_native` |
| 28520 | GET | `/api/filament/spool-report` | `api_spool_report` |
| 28840 | POST | `/api/model-updates/check` | `api_model_updates_check` |
| 28854 | GET | `/api/model-updates` | `api_model_updates_list` |
| 28881 | POST | `/api/model-updates/<int:item_id>/dismiss` | `api_model_updates_dismiss` |
| 29507 | GET | `/api/filament/shop-availability` | `api_filament_shop_availability` |
| 29521 | GET | `/api/filament/low-stock` | `api_filament_low_stock` |
| 29685 | GET | `/api/filament/restock` | `api_filament_restock` |
| 29754 | POST | `/api/filament/restock/flag` | `api_filament_restock_flag` |
| 29781 | POST | `/api/filament/restock/snooze` | `api_filament_restock_snooze` |
| 29880 | POST | `/api/files/pre-print-check` | `api_pre_print_check` |
| 29973 | GET | `/api/filament/compatibility` | `api_filament_compatibility` |
| 30055 | GET | `/api/filament/printable-files` | `api_filament_printable_files` |
| 30105 | GET | `/api/filament/printable-now` | `api_filament_printable_now` |
| 30178 | GET | `/api/filament/tigertag` | `api_list_tigertag_spools` |
| 30385 | POST | `/api/filament/manual/import/preview` | `api_manual_spools_import_preview` |
| 30407 | POST | `/api/filament/manual/import` | `api_manual_spools_import` |
| 30524 | GET | `/api/slicers/installed` | `api_slicers_installed` |
| 30538 | GET | `/api/slicers/discover` | `api_slicers_discover` |
| 30572 | POST | `/api/slicers/discover/decline` | `api_slicers_discover_decline` |
| 30580 | GET | `/manifest.json` | `pwa_manifest` |
| 30615 | GET | `/api/network-info` | `api_network_info` |
| 30628 | GET | `/api/ping` | `api_ping` |
| 30851 | GET | `/api/qrcode` | `api_qrcode` |
| 30921 | GET | `/api/remote-access` | `api_remote_access` |
| 30931 | POST | `/api/remote-access/toggle` | `api_remote_access_toggle` |
| 30989 | POST | `/api/remote-access/custom` | `api_remote_access_custom` |
| 31011 | POST | `/api/remote-access/disable-custom` | `api_remote_access_disable_custom` |
| 31028 | POST | `/api/remote-access/configure` | `api_remote_access_configure` |
| 31056 | POST | `/api/remote-access/disable-fixed` | `api_remote_access_disable_fixed` |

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
  1062  def _user_is_active
  1074  def _queue_thumb_task
  1090  def _release_thumb_inflight
  1095  def _is_ignored_recently
  1104  def _load_repair_ignored
  1113  def _save_repair_ignored
  1122  def mark_repair_attempted
  1131  def _release_persistent_renderer
  1141  def _effective_cpu_count
  1167  def _smb_host_of
  1176  def _smb_register_for_path
  1201  def _smb_register_all_sources
  1214  def _smb_host_is_paused
  1218  def _smb_host_mark_down
  1231  def _machine_is_modest
  1242  def _rss_cap_bytes
  1252  def _process_rss
  1263  def _trim_memory
  1287  def _trim_memory_if_needed
  1296  def _low_memory
  1322  def _thumb_resources_line
  1339  def _machine_saturated
  1347  def _thumb_floor_workers
  1351  def _thumb_allowed_workers
  1396  def _thumb_session_note_start
  1409  def _thumb_session_note_result
  1417  def _thumb_session_maybe_finish
  1433  def get_thumb_timeout
  1446  def _wv_dialog
  1452  def _wv_save_dialog
  1469  def _webview2_runtime_version
  1540  def _find_chromium_app_browser
  1555  def _open_app_window_fallback
  1576  def _tell_window_fallback
  1599  def _start_tray_icon
  1749  def _lower_thread_priority
  1771  def _prevent_system_sleep
  1811  def _lan_access_enabled
  1827  def _server_bind_host
  1836  def get_base_path
  1839  def get_data_path
  1854  def _detect_server_edition
  1871  def _port_is_free
  1883  def _port_held_by_stellio
  1893  def _resolve_server_port
  1918  def _local_port
  1974  def _trash_retention_seconds
  1983  def _trash_save_manifest
  1996  def _trash_load_registry
  2014  def _purge_expired_trash
  2036  def journal_log
  2059  def _journal_convert_results
  2066  def _move_file_to_trash
  2110  class _SafeConsoleHandler
  2128  def setup_logging
  2230  def _update_guard_restart
  2256  def _install_sync_fetch_zip
  2272  def _install_sync_repair_async
  2321  def _check_required_modules
  2387  def _modules_report_get
  2397  def _modules_report_background
  2412  def formatSize
  2423  def _setup_rar_tool
  2453  def _setup_ffmpeg_tool
  2502  def load_settings
  2512  def save_settings
  2523  def _get_startup_launch_command
  2534  def _get_startup_launch_args
  2545  def _macos_launch_agent_path
  2548  def _linux_autostart_desktop_path
  2551  def _read_startup_registry_command
  2565  def is_startup_enabled
  2573  def is_startup_minimized
  2587  def set_startup_enabled
  2671  def save_cache_on_exit
  2703  def _cleanup_expired_shares
  2715  def _cleanup_slicer_fetch_links
  2722  def _smb_kwargs_for_path
  2746  def encrypt_password
  2757  def _decrypt_v2
  2765  def decrypt_password
  2813  def _is_encrypted_format
  2816  def _is_legacy_encrypted
  2819  def decrypt_account_secret
  2827  def _safe_int
  2835  def migrate_account_passwords_to_random_iv
  2876  def upgrade_legacy_secrets_to_gcm
  2920  def migrate_printer_api_keys
  2942  def get_db
  2951  def _tags_for_paths
  2967  def init_db
  3356  def migrate_print_history
  3400  def migrate_printer_maintenance
  3433  def migrate_stellio_extras
  3550  def migrate_print_photos
  3564  def migrate_manual_filament_spools
  3596  def migrate_users_recovery_code
  3621  def stamp_schema_version
  3687  def _bambu_ams_trays
  3745  def _build_bambu_result_from_state
  3790  class BambuPersistentConnection
  3878  def _ensure_bambu_connection
  3898  def _stop_bambu_connection
  3905  def _generate_bambu_mjpeg_stream
  3970  def _generate_bambu_auto_stream
  3981  def _generate_bambu_rtsp_mjpeg_stream
  4035  def _elegoo_sdcp_discover
  4056  def _elegoo_cc2_serial_from_http
  4071  def _elegoo_cc2_deep_merge
  4079  def _elegoo_cc2_register_ok
  4086  def _elegoo_cc2_discover
  4105  def _hosted
  4115  def _safe_quote_pdf_filename
  4124  def _ensure_quote_columns
  4131  def _migrate_legacy_quote_logo
  4137  def _discover_usb_if_loaded
  4142  def _discover_bambu_ssdp
  4189  def _sdcp_is_resin
  4199  def _discover_photon
  4242  def _discover_elegoo_broadcast
  4315  def _discover_flashforge
  4354  def _get_all_lan_prefixes
  4373  def _scan_lan_for_printers
  4460  def _build_elegoo_sdcp_result
  4484  class ElegooSDCPConnection
  4621  def _ensure_elegoo_sdcp_connection
  4641  def _stop_elegoo_sdcp_connection
  4648  def _build_creality_result
  4683  class CrealityConnection
  4768  def _ensure_creality_connection
  4783  def _stop_creality_connection
  4790  def _build_flashforge_result
  4813  class FlashForgePersistentConnection
  4888  def _ensure_flashforge_connection
  4908  def _stop_flashforge_connection
  4925  def _klipper_gcode_meta
  4951  def _klipper_gcode_bounds
  4958  def _build_elegoo_cc2_result
  4986  class ElegooCC2Connection
  5129  def _ensure_elegoo_cc2_connection
  5154  def _fetch_klipper_spoolman_active_spool
  5190  def _stop_elegoo_cc2_connection
  5204  def _clean_external_url
  5220  def _printers_ext_reload
  5247  def _local_printer_reachable
  5262  def _pbase
  5273  def _pbase_is_external
  5277  def _extra_printer_port
  5285  class PrinterManager
  5771  def parse_printer_config
  5790  def is_first_launch
  5798  def hash_pw
  5803  def _scrypt_hex
  5806  def hash_pw_strong
  5810  def verify_pw_strong
  5831  def _is_legacy_hash
  5840  def generate_recovery_code
  5847  def normalize_answer
  5850  def hash_answer
  5853  def verify_answer
  5856  def login_required
  5874  def _block_source_files
  5892  def _session_days_from_env
  5908  def _zip_read_capped
  5917  def _request_is_https
  5931  class _AutoSecureSessionInterface
  5944  def _desktop_url
  5951  def _own_ip_addresses
  5976  def _browser_blocked_response
  5995  def _is_extension_origin
  6000  def _extension_cors_preflight
  6013  def _extension_cors_headers
  6027  def _json_field_type_error
  6043  def _reject_invalid_json_body
  6066  def _desktop_only_guard
  6090  def _desktop_only_cookie
  6097  def _csrf_protect
  6142  def _is_viewer
  6145  def _viewer_sanitize
  6154  def _viewer_guard
  6194  def _gzip_big_json
  6222  def _gzip_static_files
  6261  def _csp_strict
  6266  def _set_security_headers
  6322  def api_csp_report
  6335  def _handle_payload_too_large
  6339  def _handle_internal_error
  6349  def _step_to_trimesh
  6378  def _amf_to_trimesh
  6453  def _stl_huge_limit
  6468  class ModelTooLargeError
  6472  def _stl_is_huge
  6482  def _stl_binary_count
  6499  def _stl_looks_ascii
  6504  def _stl_is_ascii
  6517  def _stl_ascii_chunks
  6561  def _stl_iter_chunks
  6580  def stl_stream_stats
  6601  def stl_cluster_decimate
  6639  def _check_mesh_fits_in_memory
  6654  def load_model_mesh
  6693  class UnsafeArchiveError
  6696  def _assert_safe_member_path
  6713  def _assert_archive_limits
  6719  def _assert_member_sizes
  6726  def safe_extract_zip
  6734  def safe_extract_tar
  6752  def safe_extract_rar
  6762  def safe_extract_7z
  6776  def is_virtual_archive_path
  6779  def split_virtual_archive_path
  6783  def read_archive_entry_bytes
  6804  def get_cache_key
  6808  def load_file_cache
  6835  def _read_cache_json_safe
  6856  def _atomic_replace
  6874  def save_file_cache
  6902  def note_deleted_paths
  6914  def drop_recently_deleted
  6934  def invalidate_cache
  6942  def _migrate_file_cache_schema
  7014  def _backfill_multiplate_tags
  7076  def _norm_source_path
  7080  def _cache_add_downloaded_file
  7144  def _invalidate_cache_after_download
  7156  def mark_download_complete_and_refresh_thumbnail
  7174  def process_generation_queue
  7379  def _get_transformed_scene_geometries
  7399  def _concatenate_filtering_outliers
  7437  def _parse_3mf_plate_object_ids
  7469  def get_3mf_plate_count
  7478  def _plate_count_memoized
  7491  def _hex_to_rgb
  7502  def _decode_paint_state
  7536  def _read_3mf_color_context
  7583  def _read_3mf_material_groups
  7601  def _export_colored_stl
  7625  def _fast_parse_mesh_block
  7688  def _resolve_3mf_plate_mesh
  8025  def load_3mf_mesh
  8167  def _build_multiplate_overview_mesh
  8232  def create_fallback_thumbnail
  8270  def _draw_fallback_cube
  8285  def _thumb_base_rgb
  8296  def _clean_preview_background
  8330  def _prusa_mono_filament_rgb
  8350  def _extract_3mf_embedded_preview
  8400  def _extract_3mf_plate_montage
  8467  def _consume_thumb_timeout
  8476  def _live_thumb_ghosts
  8483  def _render_cancelled
  8488  def _wait_for_thumb_ghosts
  8512  def _thumb_sig
  8520  def _thumb_json_load
  8529  def _thumb_json_save
  8539  def _thumb_crash_init
  8559  def _thumb_crashed_before
  8568  def _thumb_inflight_mark
  8583  def _thumb_isolate_all_default
  8598  def _thumb_ui_gate_open
  8602  def _thumb_ui_gate_open_later
  8614  def _thumb_ui_gate_wait
  8619  def _thumb_worker_cmd
  8625  def _thumb_crash_record
  8633  def _render_thumb_isolated
  8682  def generate_thumbnail_pyrender
  8762  def _thumb_tmp_path
  8772  def _thumb_tmp_dir
  8783  def _sweep_thumb_tmp
  8806  def _thumb_tmp_space_ok
  8815  def _generate_thumbnail_pyrender_impl
  9100  def _raster_zbuffer
  9171  def _generate_thumbnail_raster
  9278  def _mesh_open_edge_count
  9305  def mesh_really_needs_repair
  9324  def _analysis_hash
  9328  def _analysis_stat
  9336  def analysis_db_get
  9357  def analysis_db_put
  9377  def analyze_3d_file_stored
  9392  def analysis_background_worker
  9455  def thumb_render_migration_worker
  9566  def _record_integrity_hint
  9582  def _take_integrity_hint
  9591  def _analyze_huge_stl
  9612  def _unc_host_unavailable
  9626  def _smb_kwargs_for_any_path
  9644  def analyze_3d_file
  9713  def _flush_analysis_pending
  9737  def _queue_analysis_for_cache
  9758  def get_cached_3d_analysis
  9806  def api_analyze_file
  9890  def _ui_file
  9898  def index
  9903  def ui_script
  9908  def ui_paged_script
  9913  def ui_v113_script
  9919  def ui_planning_script
  9926  def suite_js
  9931  def ui_assistant_script
  9936  def ui_api_tokens_script
  9941  def ui_loginlog_script
  9946  def ui_trace_script
  9950  def ui_management_script
  9954  def ui_filament_tags_script
  9959  def ui_style
  9964  def ui_service_worker
  9975  def _macos_ui_lang
  9987  def _system_ui_lang
 10024  def api_first_launch
 10035  def _check_rate_limit
 10049  def _record_failed_attempt
 10054  def _client_ip
 10057  def _check_ip_rate_limit
 10070  def _record_ip_failure
 10074  def _clear_attempts
 10080  def api_register
 10136  def api_login
 10185  def api_logout
 10191  def _accounts_count
 10201  def api_me
 10211  def _first_login_guard
 10221  def api_first_login
 10245  def _first_account_id
 10250  def _is_account_owner
 10259  def api_accounts_list
 10275  def api_accounts_create
 10312  def api_guests_list
 10327  def api_guests_create
 10351  def api_guests_update
 10372  def api_guests_delete
 10388  def api_get_security_question
 10411  def _decoy_security_question_key
 10420  def api_regenerate_recovery_code
 10440  def api_reset_with_recovery
 10487  def api_app_config
 10497  def api_get_sources
 10513  def _network_up
 10537  def _smb_host_reachable
 10549  def _check_one_source_available
 10576  def api_sources_status
 10611  def _count_3d_files
 10630  def api_source_suggestions
 10682  def api_add_source
 10726  def api_add_sources_from_drop
 10797  def api_upload_dropped_files
 10877  def api_update_source
 10930  def api_delete_source
 11004  def api_get_accounts
 11022  def api_get_account
 11045  def api_get_account_key
 11069  def validate_thingiverse_account
 11156  def api_save_account
 11227  def _nexprint_save_token
 11242  def _nexprint_save_credentials
 11258  def _nexprint_load_credentials
 11276  def _nexprint_autofill_js
 11316  def _nexprint_cookie_from_window
 11334  def api_nexprint_browser_login
 11417  def api_nexprint_browser_login_status
 11445  def _host_matches
 11450  def _clean_cookie_header
 11457  def _bl_save_token
 11472  def _bl_save_credentials
 11487  def _bl_load_credentials
 11504  def _bl_autofill_js
 11557  def _bl_scan_jwt
 11567  def _bl_cookies_from_window
 11589  def api_platform_browser_login
 11696  def api_platform_browser_login_status
 11705  def api_save_printables_account
 11729  def api_delete_account
 11744  def _viewer_cache_file
 11757  def _viewer_cache_store
 11789  def _viewer_build_3mf
 11803  def api_file_mesh
 11942  def api_file_plate_count
 11977  def _unique_file_path
 11987  def _rewrite_3mf_model_settings
 12028  def _rewrite_3mf_build_items
 12048  def _rewrite_3mf_xml_parts
 12075  def _split_3mf_plate_to_3mf
 12116  def _split_3mf_plate_to_stl
 12128  class _JobCancelled
 12135  def _purge_split_jobs
 12143  def _run_split_plates
 12179  def api_split_plates
 12258  def api_split_plates_status
 12269  def api_split_plates_cancel
 12283  def _is_hidden_plate_path
 12287  def _thumb_base_path
 12292  def _has_thumb_on_disk
 12297  def _write_thumb_from_3mf_preview
 12317  def _hide_dir_on_windows
 12326  def _rescan_sources_in_background
 12347  def _expand_multiplate_3mf_for_project
 12406  def _expand_project_file_items
 12427  def api_ui_activity
 12436  def api_get_thumb
 12465  def update_cache_thumb_status
 12485  def _schedule_trailing_thumb_flush
 12497  def _run_trailing_thumb_flush
 12507  def flush_pending_thumb_updates
 12544  def pregenerate_thumbnails_on_startup
 12611  def api_thumb_failures
 12623  def api_check_thumb
 12666  def reconcile_thumbnails_with_disk
 12751  def _journal_entry_can_undo
 12766  def api_journal_list
 12796  def api_journal_undo
 12839  def api_thumb_cancel
 12865  def api_thumb_progress
 12904  def api_thumb_pause
 12915  def api_thumb_summary
 12925  def api_generate_thumb_now
 12964  def api_regen_thumb_batch
 13005  def api_analysis_run
 13013  def api_analyze_now
 13025  def api_get_tags
 13037  def api_create_tag
 13061  def api_update_tag
 13086  def api_delete_tag
 13104  def api_restore_tag
 13129  def api_assign_tags
 13157  def api_assign_tags_bulk_add
 13187  def extract_archive_to_disk
 13259  def scan_local_folder
 13322  def scan_smb_folder_recursive
 13410  def _get_or_create_tag
 13424  def _auto_tag_new_files
 13476  def _source_allowed_exts
 13493  def _filter_files_for_source
 13500  def _drop_disabled_type_files
 13522  def _do_background_scan
 13747  def _auto_scan_scheduler
 13781  def _md5_path
 13791  def _cache_listing_shared
 13817  def _read_cache_for_listing
 13831  def _fold
 13836  def _dir_of
 13848  def _listing_sort_spec
 13854  def _listing_sorted
 13868  def _file_print_columns
 13912  def api_file_print_columns
 13926  def _enrich_listing_page
 13975  def _listing_visible
 13980  def _is_bigprint_entry
 13987  def _listing_bp_paths
 13998  def _files_page_fast
 14034  def api_files_summary
 14063  def api_files_lookup
 14095  def api_get_files
 14299  def api_check_changes
 14339  def api_invalidate_cache_route
 14345  def api_scan_status
 14351  def scan_delta
 14373  def api_create_share_link
 14409  def slicer_fetch_file
 14441  def download_shared_file
 14458  def _get_or_create_local_peer_key
 14465  def _get_primary_user_id
 14473  def require_peer_key
 14488  def api_peer_handshake
 14498  def api_peer_receive_file
 14573  class _bulk_source_scope
 14586  def _get_all_source_paths
 14607  def _is_path_within_sources
 14663  def _get_source_root_paths
 14676  def _cleanup_empty_parent_dirs
 14698  def _show_open_with_dialog_windows
 14737  def api_open_file_with
 14776  def api_file_exists
 14834  def api_restore_trash_batch
 14842  def api_restore_trash_batch_core
 14915  def api_rename_file
 14984  def api_find_duplicates
 15031  def _analysis_db_get_many
 15056  def _similar_signature
 15060  def _group_similar
 15079  def _geometric_signatures_match
 15098  def api_find_similar_duplicates
 15195  def api_get_stats
 15337  def api_get_print_history
 15442  def api_delete_print_history
 15460  def api_clear_print_history
 15475  def _sync_print_success_links
 15500  def api_manual_print_history
 15600  def api_printed_files
 15624  def api_print_history_delete_by_file
 15666  def _multiplate_sent_from_parts
 15689  def api_print_history_mark_sent
 15718  def api_print_history_by_file
 15750  def api_rate_print_history
 15791  def api_set_print_history_cost
 15835  def api_get_print_photos
 15865  def api_add_print_photo
 15917  def api_get_print_photo_image
 15936  def api_update_print_photo
 15954  def api_delete_print_photo
 15975  def api_browse_folder
 15997  def api_move_file
 16091  def api_decompress_archive
 16156  def api_archive_extract_entry
 16195  def api_cleanup_archive
 16210  def get_slice_temp_dir
 16224  def _export_reoriented_mesh
 16256  def _slicer_reads_cad_natively
 16264  def _prepare_model_for_slicer
 16296  def _popen_kwargs_silent
 16302  def _slicer_search_roots
 16315  def _find_exe_by_glob
 16326  def _find_exe_in_registry
 16345  def _locate_slicer
 16351  def _macos_search_roots
 16356  def _macos_bundle_executable
 16385  def _find_app_bundle
 16398  def _locate_slicer_macos
 16593  def locate_slicer_by_id
 16619  def _detect_cura
 16657  def detect_installed_slicers
 16693  def get_cached_installed_slicers
 16700  def _parse_duration_to_seconds
 16715  def _seconds_to_result
 16732  def _extract_gcode_from_gcode3mf
 16762  def _filament_length_m_to_weight_g
 16767  def _extract_weight_time_from_gcode_text
 16804  def parse_bambu_orca_gcode3mf
 16811  def parse_slic3r_derived_gcode
 16827  def parse_cura_gcode
 16838  def parse_generic_output
 16848  def _json_profile_type
 16856  def run_silent_slice
 16988  def _slice_cache_set
 16994  def process_slice_estimate_queue
 17099  def detect_platform_from_path
 17111  def _cura_launch_path
 17145  def find_slicer_by_name
 17156  def _clean_scale_pct
 17164  def _slice_estimate_key
 17172  def _attached_gcode_estimate
 17191  def api_request_slice_estimate
 17227  def _get_cached_slice_estimate_seconds
 17236  def api_get_slice_estimate
 17280  def _resolve_slicer_family
 17300  def _profile_fits_family
 17309  def _normalize_hex_colour
 17316  def _assigned_spool_for_files
 17333  def _filament_profiles_with_colour
 17381  def _load_template_3mf_cfg
 17400  def _embed_profiles_for_slicer
 17447  def _build_3mf_with_settings
 17521  def _resolve_slicer_profile_paths
 17590  def _is_resin_printer_row
 17595  def _installed_resin_slicer_value
 17608  def _slicer_for_printer
 17635  def api_slicer_process_profiles
 17666  def _launch_slicer
 17690  def api_send_to_slicer
 17918  def api_slicer_send_batch
 18033  def api_pick_folder
 18053  def api_pick_file
 18078  def api_test_connection
 18145  def _find_covering_source
 18176  def api_create_download_folder
 18338  def api_download_progress
 18353  def api_download_cancel
 18371  def printables_get_model_files
 18409  def printables_get_download_link
 18459  class NexprintError
 18465  def _nexprint_clean_token
 18475  def _nexprint_json
 18499  def _nexprint_auth_strategies
 18509  def nexprint_get_model_files
 18663  def makerworld_get_model_files
 18874  def _makerworld_save_token
 18893  def makerworld_login_step1
 18926  def makerworld_login_step2
 18955  def makerworld_disconnect
 18973  class ModelPageError
 18979  def _is_public_http_url
 18997  def model_page_get_files
 19060  def _cookie_header_to_dict
 19069  def crealitycloud_get_model_files
 19141  def snapmaker_get_model_files
 19212  def _download_model_page_platform
 19318  def _makerworld_token_for_user
 19330  def _makerworld_url_parts
 19345  def _dl_tag
 19353  def _dl_select
 19358  def _dl_target_dir
 19380  def _dl_existing_names
 19388  def _dl_file_name
 19392  def _dl_choices
 19416  def _thingiverse_list_files
 19436  def _dl_account_secret
 19448  def _dl_listing
 19481  def _normalize_download_url
 19491  def api_download_preview
 19536  def api_download_file
 20237  def _ensure_download_folder_registered
 20272  def save_download_history
 20288  def api_get_download_history
 20307  def api_clear_download_history
 20323  def api_get_file_data
 20356  def _follow_model_notes
 20379  def api_model_notes_get
 20394  def api_model_notes_put
 20419  def api_get_favorites
 20439  def api_toggle_favorite
 20477  def api_get_print_queue
 20495  def api_add_to_print_queue
 20530  def api_remove_from_print_queue
 20553  def api_reorder_print_queue
 20577  def api_presence_heartbeat
 20603  def api_presence_active
 20623  def _notif_kind
 20631  def api_get_notifications
 20659  def _register_toast_identity
 20677  def _send_windows_toast
 20702  def _toast_worker
 20712  def _send_native_notification
 20728  def _send_native_notification_now
 20757  def _server_t
 20772  def _webhook_emit
 20793  def _webhook_active
 20804  def _push_notify_async
 20811  def _push_wanted
 20825  def _normalize_dedup_key
 20830  def _dedupe_notifications_once
 20859  def api_create_notification
 20901  def api_mark_notification_read
 20921  def _notif_category
 20943  def _notif_source
 20967  def api_notifications_all
 21000  def api_notifications_clear_read
 21012  def api_mark_all_notifications_read
 21031  def api_delete_notification
 21048  def _project_effective_status
 21060  def api_get_projects
 21102  def api_create_project
 21135  def api_get_project
 21181  def api_update_project
 21212  def api_delete_project
 21248  def api_restore_project
 21281  def api_add_project_files
 21315  def api_update_project_file
 21388  def _acct_redact
 21397  def _acct_log
 21403  def _acct_json_shape
 21411  def _is_latin1
 21419  def _acct_probe
 21456  def _acct_extract_list
 21474  def _acct_deep_items
 21496  def _acct_ts
 21501  def _acct_first
 21509  def _acct_norm_thingiverse
 21527  def _acct_norm_makerworld
 21554  def _acct_norm_generic
 21605  def _acct_token_for
 21626  def _acct_run_candidates
 21664  def _acct_cands
 21712  def _load_mesh_for_conversion
 21810  def _feedback_repo
 21814  def _feedback_relay
 21820  def _feedback_load
 21832  def _feedback_save
 21839  def _feedback_status
 21852  def _feedback_public
 21866  def _gh_headers
 21874  def _feedback_refresh
 21908  def _feedback_find
 21914  def api_feedback_config
 21925  def api_system_modules
 21954  def _redact_secrets
 21968  def _get_ram_info
 21994  def _printers_tech_summary
 22017  def _collect_diagnostic_info
 22101  def build_diagnostic_zip_bytes
 22117  def _log_tail_counts
 22140  def _collect_health_info
 22212  def api_diagnostic_health
 22226  def _work_draft_path
 22235  def api_work_draft
 22277  def _files_manifest
 22284  def api_diagnostic_files
 22310  def api_diagnostic_files_repair
 22335  def api_export_logs
 22347  def api_export_logs_native
 22380  def api_logs_tail
 22420  def api_debug_session_status
 22426  def api_debug_session_enable
 22439  def api_get_settings
 22476  def api_undo_settings
 22490  def api_save_settings
 22609  def load_changelog
 22629  def api_get_suggestions
 22690  def api_onboarding_status
 22724  def api_onboarding_dismiss
 22737  def api_changelog_latest
 22763  def api_changelog_recent
 22784  def api_changelog_seen
 22798  def _fetch_expected_sha256
 22829  def _extract_release_notes_for_lang
 22849  def get_current_app_language
 22857  def get_current_version
 22863  def _release_age_minutes
 22872  def check_for_updates
 22971  def _find_real_content_dir
 22983  def _ps_quote
 22987  def _build_windows_relay_batch
 23049  def _unix_guard_prepare
 23061  def _sh_quote
 23065  def _unix_guard_check_block
 23095  def _version_from_name
 23106  def _git_binary
 23117  def _is_git_install
 23124  def _git_env
 23133  def _git_run
 23138  def _git_permission_hint
 23155  def _write_git_update_marker
 23162  def _git_self_update
 23240  def install_update
 23549  def _update_private_dir
 23559  def _update_url_allowed
 23567  def _update_forbidden
 23581  def _update_file_sha256
 23589  def download_update
 23648  def _check_for_updates_cached
 23661  def _repair_smb_sources
 23677  def _prewarm_update_check
 23686  def api_check_update
 23710  def api_get_version
 23719  def api_download_update
 23750  def api_install_update
 23779  def api_update_last_failure
 23788  def api_update_last_failure_dismiss
 23795  def api_get_printers
 23816  def _extract_bed_config
 23835  def api_add_printer
 23897  def api_discover_printers
 23940  def _klipper_fetch_job_thumbnail
 23960  def api_printer_job_thumb
 23988  def api_printer_status
 24043  def api_printer_upload
 24074  def api_printer_set_brand
 24098  def api_printer_set_power
 24127  def api_printer_camera_stream
 24172  def api_edit_printer
 24259  def api_delete_printer
 24282  def _bambuddy_base
 24296  def _bambuddy_get
 24303  def _bambuddy_clean_config
 24320  def _bambuddy_printer_id
 24327  def _bambuddy_status
 24381  def api_bambuddy_printers
 24414  def api_printer_camera_bambuddy
 24446  def _resolve_printer_camera
 24600  def _ensure_v086_tables
 24643  def _printer_status_cached
 24661  def _extract_jpeg
 24670  def _grab_mjpeg_frame
 24693  def _timelapse_grab_frame
 24763  def _compute_quality_drift
 24817  def api_printer_camera
 24834  def _fetch_moonraker_total_print_hours
 24848  def _serialize_maintenance_task
 24885  def api_printer_maintenance_list
 24942  def api_printer_maintenance_create
 24981  def api_printer_maintenance_reset
 25021  def api_printer_maintenance_update
 25060  def api_printer_maintenance_delete
 25078  def api_printer_add_hours
 25104  def api_printer_maintenance_due
 25153  def _ensure_workshop_tables
 25196  def _least_loaded_printer
 25210  def _num
 25235  def _cleanup_before_exit
 25263  def _desktop_relaunch_command
 25280  def _windows_relaunch_batch
 25296  def _spawn_windows_relay
 25319  def _spawn_delayed_relaunch
 25342  def api_quit_app
 25370  def api_save_cache
 25416  def _visual_ollama_opts
 25421  def _visual_local_check
 25426  def _material_ref_block
 25431  def _autofill_actual_print_time
 25469  def _sosprint_status_with_timeout
 25483  def _sosprint_printer_env_block
 25606  def api_sos_print_gcode_analyze
 25644  def api_ollama_sos_print_questions
 25760  def api_ollama_sos_print_next_question
 25983  def _prepare_sosprint_photo_b64
 25995  def _save_sosprint_conversation_photo
 26013  def api_ollama_sos_print
 26241  def _sosprint_serialize_conversation
 26280  def api_sos_print_conversations_list
 26303  def api_sos_print_conversation_get
 26312  def api_sos_print_conversation_delete
 26340  def api_sos_print_conversation_photo
 26362  def api_sos_print_conversation_add_photo
 26387  def api_sos_print_conversation_resolve
 26419  def api_sos_print_conversation_reopen
 26429  def api_ollama_semantic_search
 26549  def _analyze_mesh_for_recommendation
 26583  def _get_profile_success_stats
 26625  def _build_slim_profiles_with_history
 26637  def _resolve_recommended_profile_id
 26647  def _profile_matches_printer
 26653  def _filter_profiles_by_selection
 26665  def _find_selected_filament_profile
 26676  def _build_filament_context_note
 26694  def _format_duration_fr
 26700  def _estimate_print_seconds
 26738  def _build_process_filament_note
 26757  def api_ollama_recommend_profile
 26878  def _pack_footprints_shelf
 26913  def _pack_footprints
 26941  def _get_polygon_footprint
 26950  def _pack_polygons
 27008  def api_nesting_arrange
 27111  def api_ollama_recommend_profile_batch
 27201  def _get_spoolman_slots
 27206  def _slot_usable_g
 27215  def _slot_needs_spool_change
 27221  def _get_spool_remaining_g
 27245  def _check_restock_for_files
 27286  def api_ai_restock_check
 27298  def _get_required_weight_for_file
 27334  def _compute_estimated_cost
 27411  def _get_material_for_file
 27432  def _compute_eco_estimate
 27474  def api_eco_estimate
 27485  def _get_bambu_ams_slots
 27524  def _get_manual_filament_slots
 27584  def _tigertag_lookup_email
 27626  def _tigertag_login_throttled
 27640  def tigertag_password_login
 27706  def _tigertag_server_extra_roots
 27730  def _tigertag_studio_platform_bases
 27740  def _tigertag_studio_candidate_roots
 27768  def _tigertag_studio_scan_tokens
 27849  def tigertag_auto_detect_studio
 27931  def api_filament_spools
 27990  def _shop_site_key
 28002  def _load_ofd_shops
 28016  def _merge_ofd_shops
 28040  def load_useful_links
 28044  def _load_useful_links_base
 28065  def api_links
 28084  def _low_stock_thresholds
 28098  def _is_low_stock
 28107  def _spool_search_query
 28118  def _brand_key
 28123  def _shop_brand_aliases
 28140  def _shop_matches_brand
 28158  def _brand_shop_query
 28173  def _spool_buy_info
 28208  def api_filament_buy_links
 28249  def _prev_month
 28257  def _report_period_bounds
 28275  def _monthly_report_data
 28283  def _report_data_range
 28346  def api_report_monthly
 28365  def api_report_period
 28391  def build_report_pdf_bytes
 28473  def api_report_export
 28486  def api_report_export_native
 28520  def api_spool_report
 28577  def _model_ref_from_url
 28592  def _parse_remote_dt
 28609  def _fingerprint
 28614  def _printables_fetch_state
 28648  def _makerworld_fetch_state
 28673  def _thingiverse_fetch_state
 28693  def _insert_notification_once
 28709  def _model_updates_collect
 28729  def _thingiverse_token_for
 28743  def _check_one_model_update
 28809  def _model_updates_run
 28840  def api_model_updates_check
 28854  def api_model_updates_list
 28881  def api_model_updates_dismiss
 28902  def _append_stock_aware_warnings
 28983  def _filament_info_for_file
 29048  def _shop_norm
 29053  def _shop_tokens
 29057  def _hex_to_color_group
 29089  def _build_spool_spec
 29118  def _eval_product
 29139  def _shop_http_get
 29150  def _shop_platform
 29164  def _shop_origin
 29170  def _shop_base
 29180  def _price_str
 29188  def _shop_search_shopify
 29221  def _html_text
 29226  def _prestashop_parse_html
 29248  def _page_availability
 29260  def _shop_search_prestashop
 29308  def _shop_search_woocommerce
 29333  def _check_shop
 29365  def load_filament_shops
 29378  def _search_spool_in_shops
 29507  def api_filament_shop_availability
 29521  def api_filament_low_stock
 29581  def _restock_threshold_g
 29589  def _restock_key
 29593  def _restock_collect_spools
 29638  def _restock_forecast_days
 29646  def _forecast_daily_use
 29685  def api_filament_restock
 29754  def api_filament_restock_flag
 29781  def api_filament_restock_snooze
 29808  def _bed_fit
 29826  def _append_bed_fit_warnings
 29880  def api_pre_print_check
 29973  def api_filament_compatibility
 30043  def _slot_matches_material
 30055  def api_filament_printable_files
 30105  def api_filament_printable_now
 30178  def api_list_tigertag_spools
 30226  def _spool_import_norm
 30232  def _spool_import_color_hex
 30257  def _spool_import_read_table
 30295  def _spool_import_to_float
 30308  def _spool_import_cell_text
 30318  def _spool_import_parse
 30385  def api_manual_spools_import_preview
 30407  def api_manual_spools_import
 30450  def _consume_filament_slot
 30473  def get_local_ip
 30524  def api_slicers_installed
 30538  def api_slicers_discover
 30572  def api_slicers_discover_decline
 30580  def pwa_manifest
 30615  def api_network_info
 30628  def api_ping
 30656  def get_remote_state
 30661  def _set_remote_state
 30666  def _get_cloudflared_path
 30699  def start_remote_access
 30802  def restart_remote_access
 30808  def _kill_orphan_cloudflared
 30831  def stop_remote_access
 30851  def api_qrcode
 30921  def api_remote_access
 30931  def api_remote_access_toggle
 30953  def _remote_start_kwargs
 30961  def _normalize_custom_remote_url
 30989  def api_remote_access_custom
 31011  def api_remote_access_disable_custom
 31028  def api_remote_access_configure
 31056  def api_remote_access_disable_fixed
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
| `interface/script.js` | 30514 |
| `interface/style.css` | 11619 |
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
 23293  window.showQuitConfirmation
 23340  loadAppVersion
 23366  onDiagnosticAccordToggle
 23381  refreshDebugSessionStatus
 23395  enableDebugSessionAndRestart
 23423  startDiagnosticConsolePoll
 23433  stopDiagnosticConsolePoll
 23439  pollDiagnosticConsole
 23474  _journalFolder
 23480  openJournalModal
 23486  loadJournal
 23517  undoJournalEntry
 23529  _loadDashboardHealth
 23550  openHealthAlertsPopup
 23584  _trashKindLabel
 23588  _trashLeft
 23594  _trashSub
 23603  _fetchTrashItems
 23612  _updateTrashBadge
 23618  refreshTrashBadge
 23624  showTrashedToast
 23639  _loadDashboardTrash
 23659  _trashRefreshViews
 23668  restoreTrashItem
 23684  window.restoreTrashBatch
 23686  purgeTrashItem
 23699  emptyTrash
 23712  saveTrashRetention
 23720  openTrashModal
 23726  loadTrashModal
 23755  _loadDashboardChangelog
 23775  _healthDuration
 23780  _healthRows
 23802  refreshDiagnosticHealth
 23825  _diagFileStatusLabel
 23829  renderDiagnosticFiles
 23859  scanDiagnosticFiles
 23872  repairDiagnosticFiles
 23889  copyDiagnosticHealth
 23907  cancelIntegrityCheck
 23913  cancelThumbQueue
 23925  clearDiagnosticConsole
 23931  exportDiagnosticLogs
 25890  _applyCostSpoolSelection
 25902  _applyCostPrinterSelection
 26795  _isHiddenPlatePath
 26799  projectFileThumb
 26810  window.openProjectFile3D
 26825  window.openProjectFileInSlicer
 26831  refreshProjectsViews
 26840  _pickerShowError
 26846  _pickerClearError
 26858  renderProjectsGrid
 26894  window.setProjectsFilter
 26901  loadProjects
 26921  renderProjectCard
 26955  window.openProjectFormModal
 26999  window.saveProjectForm
 27037  window.deleteProjectConfirm
 27051  window.openProjectDetailModal
 27075  _gcodeItemHtml
 27105  window.openProjectGcodeInSlicer
 27118  window.downloadProjectGcode
 27144  _projectGcodeSectionHtml
 27157  window.uploadProjectGcodes
 27178  window.openFileGcodesModal
 27200  _renderFileGcodes
 27218  window.uploadFileGcodes
 27239  window.deleteFileGcode
 27249  window.saveProjectGcodeNotes
 27257  window.deleteProjectGcode
 27266  refreshProjectDetail
 27320  _scheduleProjectDetailRefresh
 27349  window.updateProjectFileQty
 27369  window.setProjectFileNeeded
 27384  window.removeProjectFile
 27398  window.openProjectFilePicker
 27405  window.openAddToProjectModal
 27484  window.openProjectFormForFile
 27491  window.confirmAddFileToProjects
 27511  window.confirmAddFilesToProject
 27532  window.openSelectionProjectModal
 27565  window.selectionOpenNewProject
 27572  window.selectionOpenExistingProjectList
 27601  window.confirmSendSelectionToProjects
 27623  _detectMobileBrowserContext
 27638  _renderPwaBrowserHint
 27670  window.openRemoteQRModal
 27676  window.openApkQRModal
 27698  window.copyApkDownloadUrl
 27709  window.setQrFormat
 27721  _loadQrCode
 27754  window.toggleRemoteAccessEnabled
 27781  window.loadRemoteAccess
 27860  window.saveFixedRemoteAccess
 27892  window.disableFixedRemoteAccess
 27913  window.saveCustomRemoteAccess
 27946  window.disableCustomRemoteAccess
 27967  window.copyRemoteUrl
 28110  suggestBedSize
 28120  applyBedSizeSuggestion
 28147  _reportRoundRect
 28151  _reportFit
 28157  _reportLoadImage
 28165  _renderPrintReportCanvas
 28257  window.openPrintReport
 28317  _workshopStatusInfo
 28324  _workshopTileHtml
 28351  _workshopRefresh
 28373  _workshopTick
 28377  _workshopKeepAwake
 28380  window.openWorkshopMode
 28437  window.onPrinterMeterKindChange
 28450  _collectMeterConfig
 28463  _fillMeterFields
 28476  window.testPrinterMeter
 28507  _refreshMeters
 28524  _startMeterPolling
 28529  window.openEnergyModal
 28549  _renderEnergy
 28582  window.deleteEnergySession
 28591  _fmtBytes
 28592  window.openTimelapseModal
 28612  _renderTimelapseList
 28647  window.saveTimelapseInterval
 28655  window.deleteTimelapse
 28663  loadTimelapsesPage
 28692  window.openStatusLinksModal
 28761  _acctCollapsedState
 28762  _acctSaveCollapsed
 28763  _acctResetOpen
 28765  refreshAcctModelsNav
 28792  _acctDate
 28798  _acctCard
 28826  loadAcctModels
 28872  _acctDestPopup
 28949  _acctDownloadUrls
 29011  runAcctDiagnostic
 29035  loadPrintablesAccount
 29047  savePrintablesAccount
 29060  disconnectPrintables
 29070  exportSpoolTag
 29083  _ofdLoadStatus
 29107  _ofdSearch
 29133  _ofdAdd
 29148  _ofdRefresh
 29160  _ofdImportFile
 29175  _optPick
 29194  _optImport
 29209  _ofdTab
 29220  openFilamentCatalogModal
 29408  _fetchPrintedFiles
 29414  _printedBaseName
 29415  _printedBadges
 29422  _printedWhen
 29427  removePrintedFile
 29443  loadPrintedPage
 29450  renderPrintedPage
 29494  _loadDashboardPrinted
 29585  runMerge3mf
 29661  _refreshLicenseBadge
 29675  _initLicenseBadge
 29772  _getUsageProfile
 29773  applyUsageProfile
 29957  window.StellioServerSlice
 30103  window.StellioExt
 30455  _collapseAllSections
 30495  _slicerFillTemplates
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
| `de.json` | 4424 |
| `en.json` | 4424 |
| `es.json` | 4424 |
| `fr.json` | 4424 |
| `it.json` | 4424 |
| `ja.json` | 4424 |
| `pt.json` | 4424 |
| `zh.json` | 4424 |

## 8. Autres dossiers

| Dossier | Contenu | Fichiers |
|---|---|---|
| `tests/` | tests Pytest (API, navigateur avec Playwright) et vérifications du relais en Node (`*.mjs`) | 158 |
| `tools/` | outils de maintenance (génération de cartes, signature de plugins, notes de version, démarrage à blanc) | 453 |
| `sdk/` | SDK Python et JavaScript de l'API publique | 15 |
| `browser-extension/` | extension « Envoyer vers Stellio » (Chrome, Edge, Firefox) | 9 |
| `relay/` | relais Cloudflare Worker des signalements (issues GitHub) et nettoyage des pièces jointes | 5 |
| `apk-src/` | application Android compagnon (Java) | 22 |
| `packaging/` | lanceur et fichiers de construction des installateurs | 3 |
| `docs/` | documentation (architecture, sécurité, API, plugins, confidentialité, traductions du README) | 265 |
| `.github/` | workflows de construction, de signature et de publication | 14 |

Tests : 147 fichiers `tests/test_*.py`. Instantané des routes : `docs/routes.json` (`python tests/route_contract.py --update` après un ajout de route).
