# CODEMAP — Stellio v1.3.8

Carte de navigation du code, **générée** par `tools/gen_codemap.py` (numéros de ligne exacts pour cette version). Ne pas la modifier à la main : relancer le script. L'ancienne carte rédigée à la main (jusqu'à la 1.0.7, numéros de ligne périmés) est conservée dans `docs/CODEMAP-historique.md`.

## 1. Vue d'ensemble

| Élément | Fichier | Lignes |
|---|---|---|
| Serveur Flask (routes, base SQLite, services) | `main.py` | 30556 |
| Interface (une seule page) | `interface/index.html` | 5994 |
| Logique de l'interface | `interface/script.js` | 29936 |
| Styles | `interface/style.css` | 11271 |

- Version : `CURRENT_VERSION = "1.3.8"` (`main.py` l.21886).
- Pas de framework front : les pages sont des `<div class="page" id="page-*">` affichées/masquées, les fenêtres ont l'id `modal-*`.
- Toutes les chaînes de l'interface passent par l'i18n (`languages/*.json`, `data-i18n` / `I18N.t`).

## 2. `main.py` — routes

| Ligne | Méthodes | Chemin | Fonction |
|---|---|---|---|
| 6042 | POST | `/api/csp-report` | `api_csp_report` |
| 9498 | POST | `/api/files/analyze` | `api_analyze_file` |
| 9590 | GET | `/` | `index` |
| 9590 | GET | `/index.html` | `index` |
| 9595 | GET | `/script.js` | `ui_script` |
| 9600 | GET | `/paged.js` | `ui_paged_script` |
| 9605 | GET | `/v113.js` | `ui_v113_script` |
| 9611 | GET | `/planning.js` | `ui_planning_script` |
| 9618 | GET | `/suite.js` | `suite_js` |
| 9623 | GET | `/assistant.js` | `ui_assistant_script` |
| 9628 | GET | `/api_tokens.js` | `ui_api_tokens_script` |
| 9633 | GET | `/loginlog.js` | `ui_loginlog_script` |
| 9638 | GET | `/trace.js` | `ui_trace_script` |
| 9642 | GET | `/management.js` | `ui_management_script` |
| 9646 | GET | `/filament_tags.js` | `ui_filament_tags_script` |
| 9651 | GET | `/style.css` | `ui_style` |
| 9656 | GET | `/sw.js` | `ui_service_worker` |
| 9716 | GET | `/api/auth/first-launch` | `api_first_launch` |
| 9772 | POST | `/api/auth/register` | `api_register` |
| 9828 | POST | `/api/auth/login` | `api_login` |
| 9876 | POST | `/api/auth/logout` | `api_logout` |
| 9883 | GET | `/api/auth/me` | `api_me` |
| 9903 | POST | `/api/auth/first-login` | `api_first_login` |
| 9941 | GET | `/api/auth/accounts` | `api_accounts_list` |
| 9957 | POST | `/api/auth/accounts` | `api_accounts_create` |
| 9994 | GET | `/api/auth/guests` | `api_guests_list` |
| 10009 | POST | `/api/auth/guests` | `api_guests_create` |
| 10033 | PUT | `/api/auth/guests/<int:guest_id>` | `api_guests_update` |
| 10054 | DELETE | `/api/auth/guests/<int:guest_id>` | `api_guests_delete` |
| 10070 | GET | `/api/auth/security-question` | `api_get_security_question` |
| 10088 | POST | `/api/auth/recovery-code/regenerate` | `api_regenerate_recovery_code` |
| 10108 | POST | `/api/auth/reset-with-recovery` | `api_reset_with_recovery` |
| 10155 | GET | `/api/app-config` | `api_app_config` |
| 10165 | GET | `/api/sources` | `api_get_sources` |
| 10244 | GET | `/api/sources/status` | `api_sources_status` |
| 10298 | GET | `/api/sources/suggestions` | `api_source_suggestions` |
| 10350 | POST | `/api/sources` | `api_add_source` |
| 10392 | POST | `/api/sources/drop` | `api_add_sources_from_drop` |
| 10463 | POST | `/api/files/upload-drop` | `api_upload_dropped_files` |
| 10543 | PUT | `/api/sources/<int:source_id>` | `api_update_source` |
| 10596 | DELETE | `/api/sources/<int:source_id>` | `api_delete_source` |
| 10670 | GET | `/api/accounts` | `api_get_accounts` |
| 10688 | GET | `/api/accounts/<platform>` | `api_get_account` |
| 10711 | GET | `/api/accounts/<platform>/key` | `api_get_account_key` |
| 10735 | POST | `/api/accounts/thingiverse/validate` | `validate_thingiverse_account` |
| 10822 | POST | `/api/accounts` | `api_save_account` |
| 11000 | POST | `/api/accounts/nexprint/browser-login` | `api_nexprint_browser_login` |
| 11083 | GET | `/api/accounts/nexprint/browser-login/status` | `api_nexprint_browser_login_status` |
| 11255 | POST | `/api/accounts/<platform>/browser-login` | `api_platform_browser_login` |
| 11362 | GET | `/api/accounts/<platform>/browser-login/status` | `api_platform_browser_login_status` |
| 11371 | POST | `/api/accounts/printables` | `api_save_printables_account` |
| 11395 | DELETE | `/api/accounts/<platform>` | `api_delete_account` |
| 11469 | GET | `/api/file/mesh` | `api_file_mesh` |
| 11608 | GET | `/api/file/plate-count` | `api_file_plate_count` |
| 11845 | POST | `/api/files/split-plates` | `api_split_plates` |
| 11924 | GET | `/api/files/split-plates/<job_id>` | `api_split_plates_status` |
| 11935 | POST | `/api/files/split-plates/<job_id>/cancel` | `api_split_plates_cancel` |
| 12093 | POST | `/api/ui/activity` | `api_ui_activity` |
| 12102 | GET | `/api/thumb` | `api_get_thumb` |
| 12277 | GET | `/api/thumb/failures` | `api_thumb_failures` |
| 12289 | POST | `/api/thumb/check` | `api_check_thumb` |
| 12432 | GET | `/api/journal` | `api_journal_list` |
| 12462 | POST | `/api/journal/undo` | `api_journal_undo` |
| 12505 | POST | `/api/thumb/cancel` | `api_thumb_cancel` |
| 12531 | GET | `/api/thumb/progress` | `api_thumb_progress` |
| 12570 | POST | `/api/thumb/pause` | `api_thumb_pause` |
| 12581 | GET | `/api/thumb/summary` | `api_thumb_summary` |
| 12591 | POST | `/api/thumb/generate-now` | `api_generate_thumb_now` |
| 12630 | POST | `/api/thumb/regen-batch` | `api_regen_thumb_batch` |
| 12671 | POST | `/api/analysis/run` | `api_analysis_run` |
| 12679 | POST | `/api/files/analyze-now` | `api_analyze_now` |
| 12691 | GET | `/api/tags` | `api_get_tags` |
| 12703 | POST | `/api/tags` | `api_create_tag` |
| 12727 | PUT | `/api/tags/<int:tag_id>` | `api_update_tag` |
| 12752 | DELETE | `/api/tags/<int:tag_id>` | `api_delete_tag` |
| 12770 | POST | `/api/tags/restore` | `api_restore_tag` |
| 12795 | POST | `/api/files/tags` | `api_assign_tags` |
| 12823 | POST | `/api/files/tags/bulk-add` | `api_assign_tags_bulk_add` |
| 13578 | GET | `/api/files/print-columns` | `api_file_print_columns` |
| 13699 | GET | `/api/files/summary` | `api_files_summary` |
| 13728 | POST | `/api/files/lookup` | `api_files_lookup` |
| 13760 | GET | `/api/files` | `api_get_files` |
| 13963 | GET | `/api/files/changes` | `api_check_changes` |
| 14003 | POST | `/api/files/invalidate-cache` | `api_invalidate_cache_route` |
| 14009 | GET | `/api/scan/status` | `api_scan_status` |
| 14015 | GET | `/api/scan/delta` | `scan_delta` |
| 14037 | POST | `/api/files/share` | `api_create_share_link` |
| 14073 | GET | `/api/slicer-fetch/<token>/<path:fname>` | `slicer_fetch_file` |
| 14105 | GET | `/share/<token>` | `download_shared_file` |
| 14152 | GET | `/api/peer/handshake` | `api_peer_handshake` |
| 14162 | POST | `/api/peer/receive-file` | `api_peer_receive_file` |
| 14401 | POST | `/api/files/open-with` | `api_open_file_with` |
| 14440 | GET | `/api/files/exists` | `api_file_exists` |
| 14498 | POST | `/api/files/restore-batch` | `api_restore_trash_batch` |
| 14579 | POST | `/api/files/rename` | `api_rename_file` |
| 14648 | GET | `/api/files/duplicates` | `api_find_duplicates` |
| 14762 | GET | `/api/files/duplicates/similar` | `api_find_similar_duplicates` |
| 14859 | GET | `/api/stats` | `api_get_stats` |
| 15001 | GET | `/api/print-history` | `api_get_print_history` |
| 15106 | DELETE | `/api/print-history/<int:entry_id>` | `api_delete_print_history` |
| 15124 | DELETE | `/api/print-history/clear` | `api_clear_print_history` |
| 15164 | POST | `/api/print-history/manual` | `api_manual_print_history` |
| 15264 | GET | `/api/printed-files` | `api_printed_files` |
| 15288 | DELETE | `/api/print-history/by-file` | `api_print_history_delete_by_file` |
| 15353 | POST | `/api/print-history/sent` | `api_print_history_mark_sent` |
| 15382 | GET | `/api/print-history/by-file` | `api_print_history_by_file` |
| 15414 | POST | `/api/print-history/<int:entry_id>/rate` | `api_rate_print_history` |
| 15455 | POST | `/api/print-history/<int:entry_id>/cost` | `api_set_print_history_cost` |
| 15499 | GET | `/api/print-photos` | `api_get_print_photos` |
| 15529 | POST | `/api/print-photos` | `api_add_print_photo` |
| 15581 | GET | `/api/print-photos/<int:photo_id>/image` | `api_get_print_photo_image` |
| 15600 | PATCH | `/api/print-photos/<int:photo_id>` | `api_update_print_photo` |
| 15618 | DELETE | `/api/print-photos/<int:photo_id>` | `api_delete_print_photo` |
| 15639 | POST | `/api/browse-folder` | `api_browse_folder` |
| 15661 | POST | `/api/files/move` | `api_move_file` |
| 15755 | POST | `/api/files/decompress` | `api_decompress_archive` |
| 15820 | POST | `/api/archive/extract-entry` | `api_archive_extract_entry` |
| 15859 | POST | `/api/files/cleanup-archive` | `api_cleanup_archive` |
| 16813 | POST | `/api/slicer/pre-slice-estimate` | `api_request_slice_estimate` |
| 16858 | GET | `/api/slicer/pre-slice-estimate` | `api_get_slice_estimate` |
| 17105 | GET | `/api/slicer/process-profiles` | `api_slicer_process_profiles` |
| 17138 | POST | `/api/slicer/send` | `api_send_to_slicer` |
| 17336 | POST | `/api/slicer/send-batch` | `api_slicer_send_batch` |
| 17443 | POST | `/api/picker/folder` | `api_pick_folder` |
| 17463 | POST | `/api/picker/file` | `api_pick_file` |
| 17488 | POST | `/api/test-connection` | `api_test_connection` |
| 17584 | POST | `/api/download/create-folder` | `api_create_download_folder` |
| 17746 | GET | `/api/download/progress/<int:download_id>` | `api_download_progress` |
| 17761 | POST | `/api/download/cancel/<int:download_id>` | `api_download_cancel` |
| 18301 | POST | `/api/accounts/makerworld/login` | `makerworld_login_step1` |
| 18334 | POST | `/api/accounts/makerworld/verify` | `makerworld_login_step2` |
| 18363 | DELETE | `/api/accounts/makerworld/disconnect` | `makerworld_disconnect` |
| 18897 | POST | `/api/download/preview` | `api_download_preview` |
| 18942 | POST | `/api/download` | `api_download_file` |
| 19694 | GET | `/api/download-history` | `api_get_download_history` |
| 19713 | DELETE | `/api/download-history/clear` | `api_clear_download_history` |
| 19729 | GET | `/api/file/data` | `api_get_file_data` |
| 19785 | GET | `/api/model-notes` | `api_model_notes_get` |
| 19800 | PUT | `/api/model-notes` | `api_model_notes_put` |
| 19825 | GET | `/api/favorites` | `api_get_favorites` |
| 19845 | POST | `/api/favorites` | `api_toggle_favorite` |
| 19883 | GET | `/api/print-queue` | `api_get_print_queue` |
| 19901 | POST | `/api/print-queue` | `api_add_to_print_queue` |
| 19936 | DELETE | `/api/print-queue` | `api_remove_from_print_queue` |
| 19959 | POST | `/api/print-queue/reorder` | `api_reorder_print_queue` |
| 19983 | POST | `/api/presence/heartbeat` | `api_presence_heartbeat` |
| 20009 | GET | `/api/presence/active` | `api_presence_active` |
| 20037 | GET | `/api/notifications` | `api_get_notifications` |
| 20265 | POST | `/api/notifications` | `api_create_notification` |
| 20307 | POST | `/api/notifications/<int:notif_id>/read` | `api_mark_notification_read` |
| 20373 | GET | `/api/notifications/all` | `api_notifications_all` |
| 20406 | POST | `/api/notifications/clear-read` | `api_notifications_clear_read` |
| 20418 | POST | `/api/notifications/read-all` | `api_mark_all_notifications_read` |
| 20437 | DELETE | `/api/notifications/<int:notif_id>` | `api_delete_notification` |
| 20466 | GET | `/api/projects` | `api_get_projects` |
| 20508 | POST | `/api/projects` | `api_create_project` |
| 20541 | GET | `/api/projects/<int:project_id>` | `api_get_project` |
| 20587 | PUT | `/api/projects/<int:project_id>` | `api_update_project` |
| 20618 | DELETE | `/api/projects/<int:project_id>` | `api_delete_project` |
| 20654 | POST | `/api/projects/restore` | `api_restore_project` |
| 20687 | POST | `/api/projects/<int:project_id>/files` | `api_add_project_files` |
| 20721 | PUT | `/api/projects/<int:project_id>/files` | `api_update_project_file` |
| 21307 | GET | `/api/feedback/config` | `api_feedback_config` |
| 21318 | GET | `/api/system/modules` | `api_system_modules` |
| 21605 | GET | `/api/diagnostic/health` | `api_diagnostic_health` |
| 21617 | GET | `/api/logs/export` | `api_export_logs` |
| 21629 | POST | `/api/logs/export-native` | `api_export_logs_native` |
| 21662 | GET | `/api/logs/tail` | `api_logs_tail` |
| 21702 | GET | `/api/debug/session` | `api_debug_session_status` |
| 21708 | POST | `/api/debug/enable` | `api_debug_session_enable` |
| 21721 | GET | `/api/settings` | `api_get_settings` |
| 21756 | POST | `/api/settings/undo` | `api_undo_settings` |
| 21770 | POST | `/api/settings` | `api_save_settings` |
| 21910 | GET | `/api/suggestions` | `api_get_suggestions` |
| 21971 | GET | `/api/onboarding/status` | `api_onboarding_status` |
| 22005 | POST | `/api/onboarding/dismiss` | `api_onboarding_dismiss` |
| 22018 | GET | `/api/changelog/latest` | `api_changelog_latest` |
| 22044 | GET | `/api/changelog/recent` | `api_changelog_recent` |
| 22065 | POST | `/api/changelog/seen` | `api_changelog_seen` |
| 22792 | GET | `/api/update/check` | `api_check_update` |
| 22816 | GET | `/api/update/version` | `api_get_version` |
| 22825 | POST | `/api/update/download` | `api_download_update` |
| 22853 | POST | `/api/update/install` | `api_install_update` |
| 22882 | GET | `/api/update/last-failure` | `api_update_last_failure` |
| 22891 | POST | `/api/update/last-failure/dismiss` | `api_update_last_failure_dismiss` |
| 22898 | GET | `/api/printers` | `api_get_printers` |
| 22938 | POST | `/api/printers` | `api_add_printer` |
| 23000 | GET | `/api/printers/discover` | `api_discover_printers` |
| 23063 | GET | `/api/printers/<int:pid>/job-thumb` | `api_printer_job_thumb` |
| 23091 | GET | `/api/printers/<int:pid>/status` | `api_printer_status` |
| 23146 | POST | `/api/printers/<int:pid>/upload` | `api_printer_upload` |
| 23177 | PUT | `/api/printers/<int:pid>/brand` | `api_printer_set_brand` |
| 23201 | PUT | `/api/printers/<int:pid>/power` | `api_printer_set_power` |
| 23230 | GET | `/api/printers/<int:pid>/camera/stream` | `api_printer_camera_stream` |
| 23275 | PUT | `/api/printers/<int:pid>` | `api_edit_printer` |
| 23362 | DELETE | `/api/printers/<int:pid>` | `api_delete_printer` |
| 23484 | POST | `/api/bambuddy/printers` | `api_bambuddy_printers` |
| 23517 | GET | `/api/printers/<int:pid>/camera/bambuddy` | `api_printer_camera_bambuddy` |
| 23920 | GET | `/api/printers/<int:pid>/camera` | `api_printer_camera` |
| 23988 | GET | `/api/printers/<int:pid>/maintenance` | `api_printer_maintenance_list` |
| 24045 | POST | `/api/printers/<int:pid>/maintenance` | `api_printer_maintenance_create` |
| 24084 | POST | `/api/printers/maintenance/<int:task_id>/reset` | `api_printer_maintenance_reset` |
| 24124 | PUT | `/api/printers/maintenance/<int:task_id>` | `api_printer_maintenance_update` |
| 24163 | DELETE | `/api/printers/maintenance/<int:task_id>` | `api_printer_maintenance_delete` |
| 24181 | POST | `/api/printers/<int:pid>/hours/add` | `api_printer_add_hours` |
| 24207 | GET | `/api/printers/maintenance/due` | `api_printer_maintenance_due` |
| 24392 | POST | `/api/app/quit` | `api_quit_app` |
| 24414 | POST | `/api/app/save-cache` | `api_save_cache` |
| 24503 | POST | `/api/ollama/sos-print/questions` | `api_ollama_sos_print_questions` |
| 24602 | POST | `/api/ollama/sos-print/next-question` | `api_ollama_sos_print_next_question` |
| 24797 | POST | `/api/ollama/sos-print` | `api_ollama_sos_print` |
| 25059 | GET | `/api/sos-print/conversations` | `api_sos_print_conversations_list` |
| 25082 | GET | `/api/sos-print/conversations/<int:conv_id>` | `api_sos_print_conversation_get` |
| 25091 | DELETE | `/api/sos-print/conversations/<int:conv_id>` | `api_sos_print_conversation_delete` |
| 25119 | GET | `/api/sos-print/conversations/photo/<path:filename>` | `api_sos_print_conversation_photo` |
| 25141 | POST | `/api/sos-print/conversations/<int:conv_id>/photo` | `api_sos_print_conversation_add_photo` |
| 25166 | POST | `/api/sos-print/conversations/<int:conv_id>/resolve` | `api_sos_print_conversation_resolve` |
| 25198 | POST | `/api/sos-print/conversations/<int:conv_id>/reopen` | `api_sos_print_conversation_reopen` |
| 25208 | POST | `/api/ollama/semantic-search` | `api_ollama_semantic_search` |
| 25536 | POST | `/api/ollama/recommend-profile` | `api_ollama_recommend_profile` |
| 25787 | POST | `/api/nesting/arrange` | `api_nesting_arrange` |
| 25890 | POST | `/api/ollama/recommend-profile-batch` | `api_ollama_recommend_profile_batch` |
| 26065 | GET | `/api/ai/restock-check` | `api_ai_restock_check` |
| 26253 | GET | `/api/eco/estimate` | `api_eco_estimate` |
| 26419 | POST | `/api/accounts/tigertag/login` | `tigertag_password_login` |
| 26628 | POST | `/api/accounts/tigertag/auto-detect-studio` | `tigertag_auto_detect_studio` |
| 26710 | GET | `/api/filament/spools` | `api_filament_spools` |
| 26844 | GET | `/api/links` | `api_links` |
| 26987 | GET | `/api/filament/buy-links` | `api_filament_buy_links` |
| 27125 | GET | `/api/reports/monthly` | `api_report_monthly` |
| 27144 | GET | `/api/reports/period` | `api_report_period` |
| 27252 | POST | `/api/reports/export` | `api_report_export` |
| 27265 | POST | `/api/reports/export-native` | `api_report_export_native` |
| 27299 | GET | `/api/filament/spool-report` | `api_spool_report` |
| 27619 | POST | `/api/model-updates/check` | `api_model_updates_check` |
| 27633 | GET | `/api/model-updates` | `api_model_updates_list` |
| 27660 | POST | `/api/model-updates/<int:item_id>/dismiss` | `api_model_updates_dismiss` |
| 28286 | GET | `/api/filament/shop-availability` | `api_filament_shop_availability` |
| 28300 | GET | `/api/filament/low-stock` | `api_filament_low_stock` |
| 28464 | GET | `/api/filament/restock` | `api_filament_restock` |
| 28533 | POST | `/api/filament/restock/flag` | `api_filament_restock_flag` |
| 28560 | POST | `/api/filament/restock/snooze` | `api_filament_restock_snooze` |
| 28659 | POST | `/api/files/pre-print-check` | `api_pre_print_check` |
| 28752 | GET | `/api/filament/compatibility` | `api_filament_compatibility` |
| 28834 | GET | `/api/filament/printable-files` | `api_filament_printable_files` |
| 28884 | GET | `/api/filament/printable-now` | `api_filament_printable_now` |
| 28957 | GET | `/api/filament/tigertag` | `api_list_tigertag_spools` |
| 29164 | POST | `/api/filament/manual/import/preview` | `api_manual_spools_import_preview` |
| 29186 | POST | `/api/filament/manual/import` | `api_manual_spools_import` |
| 29302 | GET | `/api/slicers/installed` | `api_slicers_installed` |
| 29316 | GET | `/api/slicers/discover` | `api_slicers_discover` |
| 29350 | POST | `/api/slicers/discover/decline` | `api_slicers_discover_decline` |
| 29358 | GET | `/manifest.json` | `pwa_manifest` |
| 29393 | GET | `/api/network-info` | `api_network_info` |
| 29403 | GET | `/api/ping` | `api_ping` |
| 29626 | GET | `/api/qrcode` | `api_qrcode` |
| 29696 | GET | `/api/remote-access` | `api_remote_access` |
| 29706 | POST | `/api/remote-access/toggle` | `api_remote_access_toggle` |
| 29764 | POST | `/api/remote-access/custom` | `api_remote_access_custom` |
| 29786 | POST | `/api/remote-access/disable-custom` | `api_remote_access_disable_custom` |
| 29803 | POST | `/api/remote-access/configure` | `api_remote_access_configure` |
| 29831 | POST | `/api/remote-access/disable-fixed` | `api_remote_access_disable_fixed` |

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
  3455  def stamp_schema_version
  3521  def _build_bambu_result_from_state
  3589  class BambuPersistentConnection
  3677  def _ensure_bambu_connection
  3697  def _stop_bambu_connection
  3704  def _generate_bambu_mjpeg_stream
  3769  def _generate_bambu_auto_stream
  3780  def _generate_bambu_rtsp_mjpeg_stream
  3834  def _elegoo_sdcp_discover
  3855  def _elegoo_cc2_serial_from_http
  3870  def _elegoo_cc2_deep_merge
  3878  def _elegoo_cc2_register_ok
  3885  def _elegoo_cc2_discover
  3904  def _hosted
  3914  def _safe_quote_pdf_filename
  3923  def _ensure_quote_columns
  3930  def _migrate_legacy_quote_logo
  3936  def _discover_usb_if_loaded
  3941  def _discover_bambu_ssdp
  3988  def _sdcp_is_resin
  3998  def _discover_photon
  4041  def _discover_elegoo_broadcast
  4114  def _discover_flashforge
  4153  def _get_all_lan_prefixes
  4172  def _scan_lan_for_printers
  4259  def _build_elegoo_sdcp_result
  4283  class ElegooSDCPConnection
  4420  def _ensure_elegoo_sdcp_connection
  4440  def _stop_elegoo_sdcp_connection
  4447  def _build_creality_result
  4482  class CrealityConnection
  4567  def _ensure_creality_connection
  4582  def _stop_creality_connection
  4589  def _build_flashforge_result
  4612  class FlashForgePersistentConnection
  4687  def _ensure_flashforge_connection
  4707  def _stop_flashforge_connection
  4724  def _klipper_gcode_meta
  4750  def _klipper_gcode_bounds
  4757  def _build_elegoo_cc2_result
  4785  class ElegooCC2Connection
  4928  def _ensure_elegoo_cc2_connection
  4953  def _fetch_klipper_spoolman_active_spool
  4989  def _stop_elegoo_cc2_connection
  5003  def _clean_external_url
  5019  def _printers_ext_reload
  5046  def _local_printer_reachable
  5061  def _pbase
  5072  def _pbase_is_external
  5076  def _extra_printer_port
  5084  class PrinterManager
  5570  def parse_printer_config
  5589  def is_first_launch
  5597  def hash_pw
  5602  def _scrypt_hex
  5605  def hash_pw_strong
  5609  def verify_pw_strong
  5630  def _is_legacy_hash
  5639  def generate_recovery_code
  5646  def normalize_answer
  5649  def hash_answer
  5652  def verify_answer
  5655  def login_required
  5673  def _block_source_files
  5697  def _request_is_https
  5707  class _AutoSecureSessionInterface
  5720  def _desktop_url
  5727  def _own_ip_addresses
  5752  def _browser_blocked_response
  5771  def _is_extension_origin
  5776  def _extension_cors_preflight
  5789  def _extension_cors_headers
  5797  def _desktop_only_guard
  5819  def _desktop_only_cookie
  5826  def _csrf_protect
  5871  def _is_viewer
  5874  def _viewer_sanitize
  5883  def _viewer_guard
  5923  def _gzip_big_json
  5951  def _gzip_static_files
  5991  def _set_security_headers
  6042  def api_csp_report
  6055  def _handle_payload_too_large
  6059  def _handle_internal_error
  6069  def _step_to_trimesh
  6098  def _amf_to_trimesh
  6173  def _stl_huge_limit
  6188  class ModelTooLargeError
  6192  def _stl_is_huge
  6202  def _stl_binary_count
  6219  def _stl_looks_ascii
  6224  def _stl_is_ascii
  6237  def _stl_ascii_chunks
  6281  def _stl_iter_chunks
  6300  def stl_stream_stats
  6321  def stl_cluster_decimate
  6359  def _check_mesh_fits_in_memory
  6374  def load_model_mesh
  6413  class UnsafeArchiveError
  6416  def _assert_safe_member_path
  6433  def _assert_archive_limits
  6439  def _assert_member_sizes
  6446  def safe_extract_zip
  6454  def safe_extract_tar
  6472  def safe_extract_rar
  6482  def safe_extract_7z
  6496  def is_virtual_archive_path
  6499  def split_virtual_archive_path
  6503  def read_archive_entry_bytes
  6524  def get_cache_key
  6528  def load_file_cache
  6555  def _read_cache_json_safe
  6576  def _atomic_replace
  6594  def save_file_cache
  6622  def note_deleted_paths
  6634  def drop_recently_deleted
  6654  def invalidate_cache
  6662  def _migrate_file_cache_schema
  6734  def _backfill_multiplate_tags
  6796  def _norm_source_path
  6800  def _cache_add_downloaded_file
  6864  def _invalidate_cache_after_download
  6876  def mark_download_complete_and_refresh_thumbnail
  6894  def process_generation_queue
  7099  def _get_transformed_scene_geometries
  7119  def _concatenate_filtering_outliers
  7157  def _parse_3mf_plate_object_ids
  7189  def get_3mf_plate_count
  7198  def _plate_count_memoized
  7211  def _hex_to_rgb
  7222  def _decode_paint_state
  7256  def _read_3mf_color_context
  7303  def _read_3mf_material_groups
  7321  def _export_colored_stl
  7345  def _fast_parse_mesh_block
  7408  def _resolve_3mf_plate_mesh
  7745  def load_3mf_mesh
  7887  def _build_multiplate_overview_mesh
  7952  def create_fallback_thumbnail
  7990  def _draw_fallback_cube
  8005  def _thumb_base_rgb
  8016  def _clean_preview_background
  8050  def _prusa_mono_filament_rgb
  8070  def _extract_3mf_embedded_preview
  8120  def _extract_3mf_plate_montage
  8187  def _consume_thumb_timeout
  8196  def _live_thumb_ghosts
  8203  def _render_cancelled
  8208  def _wait_for_thumb_ghosts
  8232  def _thumb_sig
  8240  def _thumb_json_load
  8249  def _thumb_json_save
  8259  def _thumb_crash_init
  8279  def _thumb_crashed_before
  8288  def _thumb_inflight_mark
  8303  def _thumb_isolate_all_default
  8315  def _thumb_worker_cmd
  8321  def _thumb_crash_record
  8329  def _render_thumb_isolated
  8378  def generate_thumbnail_pyrender
  8457  def _thumb_tmp_path
  8467  def _thumb_tmp_dir
  8478  def _sweep_thumb_tmp
  8501  def _thumb_tmp_space_ok
  8510  def _generate_thumbnail_pyrender_impl
  8792  def _raster_zbuffer
  8863  def _generate_thumbnail_raster
  8970  def _mesh_open_edge_count
  8997  def mesh_really_needs_repair
  9016  def _analysis_hash
  9020  def _analysis_stat
  9028  def analysis_db_get
  9049  def analysis_db_put
  9069  def analyze_3d_file_stored
  9084  def analysis_background_worker
  9147  def thumb_render_migration_worker
  9258  def _record_integrity_hint
  9274  def _take_integrity_hint
  9283  def _analyze_huge_stl
  9304  def _unc_host_unavailable
  9318  def _smb_kwargs_for_any_path
  9336  def analyze_3d_file
  9405  def _flush_analysis_pending
  9429  def _queue_analysis_for_cache
  9450  def get_cached_3d_analysis
  9498  def api_analyze_file
  9582  def _ui_file
  9590  def index
  9595  def ui_script
  9600  def ui_paged_script
  9605  def ui_v113_script
  9611  def ui_planning_script
  9618  def suite_js
  9623  def ui_assistant_script
  9628  def ui_api_tokens_script
  9633  def ui_loginlog_script
  9638  def ui_trace_script
  9642  def ui_management_script
  9646  def ui_filament_tags_script
  9651  def ui_style
  9656  def ui_service_worker
  9667  def _macos_ui_lang
  9679  def _system_ui_lang
  9716  def api_first_launch
  9727  def _check_rate_limit
  9741  def _record_failed_attempt
  9746  def _client_ip
  9749  def _check_ip_rate_limit
  9762  def _record_ip_failure
  9766  def _clear_attempts
  9772  def api_register
  9828  def api_login
  9876  def api_logout
  9883  def api_me
  9893  def _first_login_guard
  9903  def api_first_login
  9927  def _first_account_id
  9932  def _is_account_owner
  9941  def api_accounts_list
  9957  def api_accounts_create
  9994  def api_guests_list
 10009  def api_guests_create
 10033  def api_guests_update
 10054  def api_guests_delete
 10070  def api_get_security_question
 10088  def api_regenerate_recovery_code
 10108  def api_reset_with_recovery
 10155  def api_app_config
 10165  def api_get_sources
 10181  def _network_up
 10205  def _smb_host_reachable
 10217  def _check_one_source_available
 10244  def api_sources_status
 10279  def _count_3d_files
 10298  def api_source_suggestions
 10350  def api_add_source
 10392  def api_add_sources_from_drop
 10463  def api_upload_dropped_files
 10543  def api_update_source
 10596  def api_delete_source
 10670  def api_get_accounts
 10688  def api_get_account
 10711  def api_get_account_key
 10735  def validate_thingiverse_account
 10822  def api_save_account
 10893  def _nexprint_save_token
 10908  def _nexprint_save_credentials
 10924  def _nexprint_load_credentials
 10942  def _nexprint_autofill_js
 10982  def _nexprint_cookie_from_window
 11000  def api_nexprint_browser_login
 11083  def api_nexprint_browser_login_status
 11111  def _host_matches
 11116  def _clean_cookie_header
 11123  def _bl_save_token
 11138  def _bl_save_credentials
 11153  def _bl_load_credentials
 11170  def _bl_autofill_js
 11223  def _bl_scan_jwt
 11233  def _bl_cookies_from_window
 11255  def api_platform_browser_login
 11362  def api_platform_browser_login_status
 11371  def api_save_printables_account
 11395  def api_delete_account
 11410  def _viewer_cache_file
 11423  def _viewer_cache_store
 11455  def _viewer_build_3mf
 11469  def api_file_mesh
 11608  def api_file_plate_count
 11643  def _unique_file_path
 11653  def _rewrite_3mf_model_settings
 11694  def _rewrite_3mf_build_items
 11714  def _rewrite_3mf_xml_parts
 11741  def _split_3mf_plate_to_3mf
 11782  def _split_3mf_plate_to_stl
 11794  class _JobCancelled
 11801  def _purge_split_jobs
 11809  def _run_split_plates
 11845  def api_split_plates
 11924  def api_split_plates_status
 11935  def api_split_plates_cancel
 11949  def _is_hidden_plate_path
 11953  def _thumb_base_path
 11958  def _has_thumb_on_disk
 11963  def _write_thumb_from_3mf_preview
 11983  def _hide_dir_on_windows
 11992  def _rescan_sources_in_background
 12013  def _expand_multiplate_3mf_for_project
 12072  def _expand_project_file_items
 12093  def api_ui_activity
 12102  def api_get_thumb
 12131  def update_cache_thumb_status
 12151  def _schedule_trailing_thumb_flush
 12163  def _run_trailing_thumb_flush
 12173  def flush_pending_thumb_updates
 12210  def pregenerate_thumbnails_on_startup
 12277  def api_thumb_failures
 12289  def api_check_thumb
 12332  def reconcile_thumbnails_with_disk
 12417  def _journal_entry_can_undo
 12432  def api_journal_list
 12462  def api_journal_undo
 12505  def api_thumb_cancel
 12531  def api_thumb_progress
 12570  def api_thumb_pause
 12581  def api_thumb_summary
 12591  def api_generate_thumb_now
 12630  def api_regen_thumb_batch
 12671  def api_analysis_run
 12679  def api_analyze_now
 12691  def api_get_tags
 12703  def api_create_tag
 12727  def api_update_tag
 12752  def api_delete_tag
 12770  def api_restore_tag
 12795  def api_assign_tags
 12823  def api_assign_tags_bulk_add
 12853  def extract_archive_to_disk
 12925  def scan_local_folder
 12988  def scan_smb_folder_recursive
 13076  def _get_or_create_tag
 13090  def _auto_tag_new_files
 13142  def _source_allowed_exts
 13159  def _filter_files_for_source
 13166  def _drop_disabled_type_files
 13188  def _do_background_scan
 13413  def _auto_scan_scheduler
 13447  def _md5_path
 13457  def _cache_listing_shared
 13483  def _read_cache_for_listing
 13497  def _fold
 13502  def _dir_of
 13514  def _listing_sort_spec
 13520  def _listing_sorted
 13534  def _file_print_columns
 13578  def api_file_print_columns
 13592  def _enrich_listing_page
 13640  def _listing_visible
 13645  def _is_bigprint_entry
 13652  def _listing_bp_paths
 13663  def _files_page_fast
 13699  def api_files_summary
 13728  def api_files_lookup
 13760  def api_get_files
 13963  def api_check_changes
 14003  def api_invalidate_cache_route
 14009  def api_scan_status
 14015  def scan_delta
 14037  def api_create_share_link
 14073  def slicer_fetch_file
 14105  def download_shared_file
 14122  def _get_or_create_local_peer_key
 14129  def _get_primary_user_id
 14137  def require_peer_key
 14152  def api_peer_handshake
 14162  def api_peer_receive_file
 14237  class _bulk_source_scope
 14250  def _get_all_source_paths
 14271  def _is_path_within_sources
 14327  def _get_source_root_paths
 14340  def _cleanup_empty_parent_dirs
 14362  def _show_open_with_dialog_windows
 14401  def api_open_file_with
 14440  def api_file_exists
 14498  def api_restore_trash_batch
 14506  def api_restore_trash_batch_core
 14579  def api_rename_file
 14648  def api_find_duplicates
 14695  def _analysis_db_get_many
 14720  def _similar_signature
 14724  def _group_similar
 14743  def _geometric_signatures_match
 14762  def api_find_similar_duplicates
 14859  def api_get_stats
 15001  def api_get_print_history
 15106  def api_delete_print_history
 15124  def api_clear_print_history
 15139  def _sync_print_success_links
 15164  def api_manual_print_history
 15264  def api_printed_files
 15288  def api_print_history_delete_by_file
 15330  def _multiplate_sent_from_parts
 15353  def api_print_history_mark_sent
 15382  def api_print_history_by_file
 15414  def api_rate_print_history
 15455  def api_set_print_history_cost
 15499  def api_get_print_photos
 15529  def api_add_print_photo
 15581  def api_get_print_photo_image
 15600  def api_update_print_photo
 15618  def api_delete_print_photo
 15639  def api_browse_folder
 15661  def api_move_file
 15755  def api_decompress_archive
 15820  def api_archive_extract_entry
 15859  def api_cleanup_archive
 15874  def get_slice_temp_dir
 15888  def _export_reoriented_mesh
 15920  def _slicer_reads_cad_natively
 15928  def _prepare_model_for_slicer
 15960  def _popen_kwargs_silent
 15966  def _slicer_search_roots
 15979  def _find_exe_by_glob
 15990  def _find_exe_in_registry
 16009  def _locate_slicer
 16015  def _macos_search_roots
 16020  def _macos_bundle_executable
 16049  def _find_app_bundle
 16062  def _locate_slicer_macos
 16248  def locate_slicer_by_id
 16274  def _detect_cura
 16312  def detect_installed_slicers
 16348  def get_cached_installed_slicers
 16355  def _parse_duration_to_seconds
 16370  def _seconds_to_result
 16387  def _extract_gcode_from_gcode3mf
 16417  def _filament_length_m_to_weight_g
 16422  def _extract_weight_time_from_gcode_text
 16459  def parse_bambu_orca_gcode3mf
 16466  def parse_slic3r_derived_gcode
 16482  def parse_cura_gcode
 16493  def parse_generic_output
 16503  def _json_profile_type
 16511  def run_silent_slice
 16643  def _slice_cache_set
 16649  def process_slice_estimate_queue
 16754  def detect_platform_from_path
 16766  def find_slicer_by_name
 16778  def _clean_scale_pct
 16786  def _slice_estimate_key
 16794  def _attached_gcode_estimate
 16813  def api_request_slice_estimate
 16849  def _get_cached_slice_estimate_seconds
 16858  def api_get_slice_estimate
 16896  def _resolve_slicer_family
 16914  def _profile_fits_family
 16923  def _normalize_hex_colour
 16930  def _assigned_spool_for_files
 16947  def _filament_profiles_with_colour
 16995  def _resolve_slicer_profile_paths
 17060  def _is_resin_printer_row
 17065  def _installed_resin_slicer_value
 17078  def _slicer_for_printer
 17105  def api_slicer_process_profiles
 17138  def api_send_to_slicer
 17336  def api_slicer_send_batch
 17443  def api_pick_folder
 17463  def api_pick_file
 17488  def api_test_connection
 17553  def _find_covering_source
 17584  def api_create_download_folder
 17746  def api_download_progress
 17761  def api_download_cancel
 17779  def printables_get_model_files
 17817  def printables_get_download_link
 17867  class NexprintError
 17873  def _nexprint_clean_token
 17883  def _nexprint_json
 17907  def _nexprint_auth_strategies
 17917  def nexprint_get_model_files
 18071  def makerworld_get_model_files
 18282  def _makerworld_save_token
 18301  def makerworld_login_step1
 18334  def makerworld_login_step2
 18363  def makerworld_disconnect
 18381  class ModelPageError
 18387  def _is_public_http_url
 18403  def model_page_get_files
 18466  def _cookie_header_to_dict
 18475  def crealitycloud_get_model_files
 18547  def snapmaker_get_model_files
 18618  def _download_model_page_platform
 18724  def _makerworld_token_for_user
 18736  def _makerworld_url_parts
 18751  def _dl_tag
 18759  def _dl_select
 18764  def _dl_target_dir
 18786  def _dl_existing_names
 18794  def _dl_file_name
 18798  def _dl_choices
 18822  def _thingiverse_list_files
 18842  def _dl_account_secret
 18854  def _dl_listing
 18887  def _normalize_download_url
 18897  def api_download_preview
 18942  def api_download_file
 19643  def _ensure_download_folder_registered
 19678  def save_download_history
 19694  def api_get_download_history
 19713  def api_clear_download_history
 19729  def api_get_file_data
 19762  def _follow_model_notes
 19785  def api_model_notes_get
 19800  def api_model_notes_put
 19825  def api_get_favorites
 19845  def api_toggle_favorite
 19883  def api_get_print_queue
 19901  def api_add_to_print_queue
 19936  def api_remove_from_print_queue
 19959  def api_reorder_print_queue
 19983  def api_presence_heartbeat
 20009  def api_presence_active
 20029  def _notif_kind
 20037  def api_get_notifications
 20065  def _register_toast_identity
 20083  def _send_windows_toast
 20108  def _toast_worker
 20118  def _send_native_notification
 20134  def _send_native_notification_now
 20163  def _server_t
 20178  def _webhook_emit
 20199  def _webhook_active
 20210  def _push_notify_async
 20217  def _push_wanted
 20231  def _normalize_dedup_key
 20236  def _dedupe_notifications_once
 20265  def api_create_notification
 20307  def api_mark_notification_read
 20327  def _notif_category
 20349  def _notif_source
 20373  def api_notifications_all
 20406  def api_notifications_clear_read
 20418  def api_mark_all_notifications_read
 20437  def api_delete_notification
 20454  def _project_effective_status
 20466  def api_get_projects
 20508  def api_create_project
 20541  def api_get_project
 20587  def api_update_project
 20618  def api_delete_project
 20654  def api_restore_project
 20687  def api_add_project_files
 20721  def api_update_project_file
 20794  def _acct_redact
 20803  def _acct_log
 20809  def _acct_json_shape
 20817  def _acct_probe
 20849  def _acct_extract_list
 20867  def _acct_deep_items
 20889  def _acct_ts
 20894  def _acct_first
 20902  def _acct_norm_thingiverse
 20920  def _acct_norm_makerworld
 20947  def _acct_norm_generic
 20998  def _acct_token_for
 21019  def _acct_run_candidates
 21057  def _acct_cands
 21105  def _load_mesh_for_conversion
 21203  def _feedback_repo
 21207  def _feedback_relay
 21213  def _feedback_load
 21225  def _feedback_save
 21232  def _feedback_status
 21245  def _feedback_public
 21259  def _gh_headers
 21267  def _feedback_refresh
 21301  def _feedback_find
 21307  def api_feedback_config
 21318  def api_system_modules
 21347  def _redact_secrets
 21361  def _get_ram_info
 21387  def _printers_tech_summary
 21410  def _collect_diagnostic_info
 21494  def build_diagnostic_zip_bytes
 21510  def _log_tail_counts
 21533  def _collect_health_info
 21605  def api_diagnostic_health
 21617  def api_export_logs
 21629  def api_export_logs_native
 21662  def api_logs_tail
 21702  def api_debug_session_status
 21708  def api_debug_session_enable
 21721  def api_get_settings
 21756  def api_undo_settings
 21770  def api_save_settings
 21890  def load_changelog
 21910  def api_get_suggestions
 21971  def api_onboarding_status
 22005  def api_onboarding_dismiss
 22018  def api_changelog_latest
 22044  def api_changelog_recent
 22065  def api_changelog_seen
 22079  def _fetch_expected_sha256
 22110  def _extract_release_notes_for_lang
 22130  def get_current_app_language
 22138  def get_current_version
 22144  def _release_age_minutes
 22153  def check_for_updates
 22244  def _find_real_content_dir
 22256  def _ps_quote
 22260  def _build_windows_relay_batch
 22322  def _unix_guard_prepare
 22334  def _sh_quote
 22338  def _unix_guard_check_block
 22368  def _version_from_name
 22373  def install_update
 22678  def _update_private_dir
 22688  def _update_url_allowed
 22696  def _update_forbidden
 22710  def _update_file_sha256
 22718  def download_update
 22777  def _check_for_updates_cached
 22792  def api_check_update
 22816  def api_get_version
 22825  def api_download_update
 22853  def api_install_update
 22882  def api_update_last_failure
 22891  def api_update_last_failure_dismiss
 22898  def api_get_printers
 22919  def _extract_bed_config
 22938  def api_add_printer
 23000  def api_discover_printers
 23043  def _klipper_fetch_job_thumbnail
 23063  def api_printer_job_thumb
 23091  def api_printer_status
 23146  def api_printer_upload
 23177  def api_printer_set_brand
 23201  def api_printer_set_power
 23230  def api_printer_camera_stream
 23275  def api_edit_printer
 23362  def api_delete_printer
 23385  def _bambuddy_base
 23399  def _bambuddy_get
 23406  def _bambuddy_clean_config
 23423  def _bambuddy_printer_id
 23430  def _bambuddy_status
 23484  def api_bambuddy_printers
 23517  def api_printer_camera_bambuddy
 23549  def _resolve_printer_camera
 23703  def _ensure_v086_tables
 23746  def _printer_status_cached
 23764  def _extract_jpeg
 23773  def _grab_mjpeg_frame
 23796  def _timelapse_grab_frame
 23866  def _compute_quality_drift
 23920  def api_printer_camera
 23937  def _fetch_moonraker_total_print_hours
 23951  def _serialize_maintenance_task
 23988  def api_printer_maintenance_list
 24045  def api_printer_maintenance_create
 24084  def api_printer_maintenance_reset
 24124  def api_printer_maintenance_update
 24163  def api_printer_maintenance_delete
 24181  def api_printer_add_hours
 24207  def api_printer_maintenance_due
 24256  def _ensure_workshop_tables
 24299  def _least_loaded_printer
 24313  def _num
 24338  def _cleanup_before_exit
 24366  def _desktop_relaunch_command
 24375  def _spawn_delayed_relaunch
 24392  def api_quit_app
 24414  def api_save_cache
 24460  def _visual_ollama_opts
 24465  def _visual_local_check
 24470  def _material_ref_block
 24475  def _autofill_actual_print_time
 24503  def api_ollama_sos_print_questions
 24602  def api_ollama_sos_print_next_question
 24767  def _prepare_sosprint_photo_b64
 24779  def _save_sosprint_conversation_photo
 24797  def api_ollama_sos_print
 25021  def _sosprint_serialize_conversation
 25059  def api_sos_print_conversations_list
 25082  def api_sos_print_conversation_get
 25091  def api_sos_print_conversation_delete
 25119  def api_sos_print_conversation_photo
 25141  def api_sos_print_conversation_add_photo
 25166  def api_sos_print_conversation_resolve
 25198  def api_sos_print_conversation_reopen
 25208  def api_ollama_semantic_search
 25328  def _analyze_mesh_for_recommendation
 25362  def _get_profile_success_stats
 25404  def _build_slim_profiles_with_history
 25416  def _resolve_recommended_profile_id
 25426  def _profile_matches_printer
 25432  def _filter_profiles_by_selection
 25444  def _find_selected_filament_profile
 25455  def _build_filament_context_note
 25473  def _format_duration_fr
 25479  def _estimate_print_seconds
 25517  def _build_process_filament_note
 25536  def api_ollama_recommend_profile
 25657  def _pack_footprints_shelf
 25692  def _pack_footprints
 25720  def _get_polygon_footprint
 25729  def _pack_polygons
 25787  def api_nesting_arrange
 25890  def api_ollama_recommend_profile_batch
 25980  def _get_spoolman_slots
 25985  def _slot_usable_g
 25994  def _slot_needs_spool_change
 26000  def _get_spool_remaining_g
 26024  def _check_restock_for_files
 26065  def api_ai_restock_check
 26077  def _get_required_weight_for_file
 26113  def _compute_estimated_cost
 26190  def _get_material_for_file
 26211  def _compute_eco_estimate
 26253  def api_eco_estimate
 26264  def _get_bambu_ams_slots
 26303  def _get_manual_filament_slots
 26363  def _tigertag_lookup_email
 26405  def _tigertag_login_throttled
 26419  def tigertag_password_login
 26485  def _tigertag_server_extra_roots
 26509  def _tigertag_studio_platform_bases
 26519  def _tigertag_studio_candidate_roots
 26547  def _tigertag_studio_scan_tokens
 26628  def tigertag_auto_detect_studio
 26710  def api_filament_spools
 26769  def _shop_site_key
 26781  def _load_ofd_shops
 26795  def _merge_ofd_shops
 26819  def load_useful_links
 26823  def _load_useful_links_base
 26844  def api_links
 26863  def _low_stock_thresholds
 26877  def _is_low_stock
 26886  def _spool_search_query
 26897  def _brand_key
 26902  def _shop_brand_aliases
 26919  def _shop_matches_brand
 26937  def _brand_shop_query
 26952  def _spool_buy_info
 26987  def api_filament_buy_links
 27028  def _prev_month
 27036  def _report_period_bounds
 27054  def _monthly_report_data
 27062  def _report_data_range
 27125  def api_report_monthly
 27144  def api_report_period
 27170  def build_report_pdf_bytes
 27252  def api_report_export
 27265  def api_report_export_native
 27299  def api_spool_report
 27356  def _model_ref_from_url
 27371  def _parse_remote_dt
 27388  def _fingerprint
 27393  def _printables_fetch_state
 27427  def _makerworld_fetch_state
 27452  def _thingiverse_fetch_state
 27472  def _insert_notification_once
 27488  def _model_updates_collect
 27508  def _thingiverse_token_for
 27522  def _check_one_model_update
 27588  def _model_updates_run
 27619  def api_model_updates_check
 27633  def api_model_updates_list
 27660  def api_model_updates_dismiss
 27681  def _append_stock_aware_warnings
 27762  def _filament_info_for_file
 27827  def _shop_norm
 27832  def _shop_tokens
 27836  def _hex_to_color_group
 27868  def _build_spool_spec
 27897  def _eval_product
 27918  def _shop_http_get
 27929  def _shop_platform
 27943  def _shop_origin
 27949  def _shop_base
 27959  def _price_str
 27967  def _shop_search_shopify
 28000  def _html_text
 28005  def _prestashop_parse_html
 28027  def _page_availability
 28039  def _shop_search_prestashop
 28087  def _shop_search_woocommerce
 28112  def _check_shop
 28144  def load_filament_shops
 28157  def _search_spool_in_shops
 28286  def api_filament_shop_availability
 28300  def api_filament_low_stock
 28360  def _restock_threshold_g
 28368  def _restock_key
 28372  def _restock_collect_spools
 28417  def _restock_forecast_days
 28425  def _forecast_daily_use
 28464  def api_filament_restock
 28533  def api_filament_restock_flag
 28560  def api_filament_restock_snooze
 28587  def _bed_fit
 28605  def _append_bed_fit_warnings
 28659  def api_pre_print_check
 28752  def api_filament_compatibility
 28822  def _slot_matches_material
 28834  def api_filament_printable_files
 28884  def api_filament_printable_now
 28957  def api_list_tigertag_spools
 29005  def _spool_import_norm
 29011  def _spool_import_color_hex
 29036  def _spool_import_read_table
 29074  def _spool_import_to_float
 29087  def _spool_import_cell_text
 29097  def _spool_import_parse
 29164  def api_manual_spools_import_preview
 29186  def api_manual_spools_import
 29229  def _consume_filament_slot
 29252  def get_local_ip
 29302  def api_slicers_installed
 29316  def api_slicers_discover
 29350  def api_slicers_discover_decline
 29358  def pwa_manifest
 29393  def api_network_info
 29403  def api_ping
 29431  def get_remote_state
 29436  def _set_remote_state
 29441  def _get_cloudflared_path
 29474  def start_remote_access
 29577  def restart_remote_access
 29583  def _kill_orphan_cloudflared
 29606  def stop_remote_access
 29626  def api_qrcode
 29696  def api_remote_access
 29706  def api_remote_access_toggle
 29728  def _remote_start_kwargs
 29736  def _normalize_custom_remote_url
 29764  def api_remote_access_custom
 29786  def api_remote_access_disable_custom
 29803  def api_remote_access_configure
 29831  def api_remote_access_disable_fixed
```

## 4. `modules/` — modules Python séparés de `main.py`

Chaque module expose `init(globals())`, appelé par `main.py` une fois ses services définis (voir `modules/__init__.py`).

| Module | Lignes | Rôle | Routes déclarées |
|---|---|---|---|
| `modules/_goo.py` | 288 | Lecture des fichiers .goo (imprimantes résine Elegoo / Anycubic Photon Mono, format « GOO » v3). | — |
| `modules/_hashing.py` | 22 | Empreintes non cryptographiques (clés de cache, identifiants de fichiers). | — |
| `modules/access_control.py` | 461 | Stellio — équipes, rôles et permissions (1.1.7). | `/api/team`, `/api/team/me`, `/api/team/members/<int:guest_id>/role`, `/api/team/permissions` … (+7) |
| `modules/account_platforms.py` | 729 | Stellio — Plateformes de comptes (Thingiverse, MakerWorld, Creality Cloud, Printables, Nexprint, Snapmaker) : likes et créations | `/api/account-models/overview`, `/api/account-models/<kind>`, `/api/account-models/sync`, `/api/account-models/debug` |
| `modules/ai_providers.py` | 366 | Stellio — hub des fournisseurs IA : registre, clés, aiguillage des appels (le code de chaque fournisseur est un plugin intégré) | `/api/ai/providers`, `/api/ai/provider-key`, `/api/ai/provider-key/delete`, `/api/ai/cloud-models` … (+1) |
| `modules/audit_log.py` | 258 | Stellio — journal d'audit général (1.1.7). | `/api/audit`, `/api/audit/export.csv` |
| `modules/auto_backup_routes.py` | 193 | Stellio — sauvegarde automatique : routes de configuration, liste, restauration | `/api/backup/auto/config`, `/api/backup/auto/config`, `/api/backup/auto/missed`, `/api/backup/auto/missed` … (+4) |
| `modules/auto_organize.py` | 454 | Stellio — règles d'auto-organisation de la bibliothèque (1.1.7). | `/api/organize/rules`, `/api/organize/rules`, `/api/organize/rules/<int:rid>`, `/api/organize/preview` … (+3) |
| `modules/backup_restore.py` | 578 | Stellio — Sauvegarde : export, import, restauration, planification automatique (helpers) | `/api/backup/export`, `/api/backup/export-native`, `/api/backup/import` |
| `modules/collections_sets.py` | 302 | Stellio — collections de modèles (v1.1.3) | `/api/collections`, `/api/collections/<int:cid>`, `/api/collections/save`, `/api/collections/delete` … (+5) |
| `modules/compat.py` | 267 | Stellio — tests de compatibilité modèle ↔ imprimante (1.1.7). | `/api/compat/model`, `/api/compat/printers`, `/api/compat/printers/<int:pid>` |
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
| `modules/job_manager.py` | 299 | Stellio — gestionnaire central des tâches de fond (1.1.7). | `/api/jobs`, `/api/jobs/<job_id>`, `/api/jobs/<job_id>/cancel`, `/api/jobs/<job_id>/pause` … (+1) |
| `modules/license_watch.py` | 198 | Stellio — alertes d'expiration de licence (1.1.7). | `/api/licenses/expiring`, `/api/files/license-expiry` |
| `modules/login_log.py` | 151 | Stellio — journal des connexions (1.1.6) : qui s'est connecté, quand, depuis quelle adresse, et les tentatives échouées. | `/api/auth/log` |
| `modules/migrations.py` | 224 | Stellio — migrations de base de données versionnées (1.1.7). | `/api/db/migrations` |
| `modules/model_diff.py` | 326 | Stellio — diff 3D visuel entre deux versions d'un modèle (1.1.7). | `/api/model-diff` |
| `modules/model_lighten.py` | 145 | Stellio — version allégée d'un STL volumineux (1.1.7). | `/api/files/lighten` |
| `modules/model_versions.py` | 338 | Stellio — versions d'un modèle (v1.1.3) | `/api/versions`, `/api/versions/save`, `/api/versions/restore`, `/api/versions/delete` … (+2) |
| `modules/open_filament_db.py` | 342 | Stellio — catalogue Open Filament Database (OFD) | `/api/ofd/status`, `/api/ofd/refresh`, `/api/ofd/import-file`, `/api/ofd/search` … (+2) |
| `modules/openprinttag.py` | 817 | Stellio — OpenPrintTag (étiquettes NFC de bobines, standard ouvert de Prusa Research, licence MIT) | `/api/openprinttag/decode`, `/api/openprinttag/import`, `/api/openprinttag/export/<int:spool_id>`, `/api/openprinttag/aux` |
| `modules/part_dossier.py` | 143 | Stellio — fiche pièce (1.1.7) : tout ce que Stellio sait d'un modèle, sur une seule page. | `/api/part-dossier` |
| `modules/plugin_host.py` | 503 | Stellio — plugins intégrés (1.1.7). | — |
| `modules/plugin_security.py` | 474 | Stellio — durcissement des plugins externes (1.1.8) : signature, audit automatique, restrictions. | `/api/plugins/security` |
| `modules/plugins.py` | 1163 | Stellio — plugins et SDK (1.1.7). | `/api/plugins`, `/api/plugins/features`, `/api/plugins/install`, `/api/plugins/log` … (+7) |
| `modules/print_check.py` | 338 | Stellio — vérification avant impression et orientation conseillée (1.1.7). | `/api/print-check`, `/api/print-check/oriented` |
| `modules/print_enrich.py` | 226 | Stellio — historique d'impression enrichi (1.1.7) : températures réelles et version du slicer. | `/api/history/<int:hid>/enrich`, `/api/history/enrich-all`, `/api/history/<int:hid>/details` |
| `modules/print_events.py` | 182 | Stellio — surveillance des imprimantes : source des évènements d'impression (1.1.7). | — |
| `modules/print_gcode_archive.py` | 201 | Stellio — archive du G-code réellement imprimé, rattachée à une ligne de l'historique de fabrication (1.1.7). | `/api/print-history/<int:hid>/gcode`, `/api/print-history/<int:hid>/gcode`, `/api/print-history/<int:hid>/gcode/download`, `/api/print-history/<int:hid>/gcode` |
| `modules/print_session.py` | 829 | Stellio — suivi des sessions d'impression (v1.0.4). | `/api/printers/<int:pid>/meter/test`, `/api/printers/meters/live`, `/api/energy/summary`, `/api/energy/sessions/<int:sid>` |
| `modules/print_traceability.py` | 444 | Stellio — traçabilité d'impression : modèle → version → profil de slicer → résultat (v1.1.6 ; empreinte du profil de slicer : v1.1.7) | `/api/trace/model`, `/api/trace/overview`, `/api/trace/link`, `/api/trace/entry` |
| `modules/printer_dispatch.py` | 185 | Stellio — répartition intelligente des tâches d'impression entre les imprimantes | `/api/dispatch/suggestions`, `/api/dispatch/apply` |
| `modules/printers_extra.py` | 322 | Stellio — imprimantes Duet (RepRapFirmware) et Repetier-Server (v1.1.3) | — |
| `modules/production_flow.py` | 475 | Stellio — flux de production assisté (1.1.8) : proposer → valider (humain) → envoyer → vérifier le résultat. | `/api/production`, `/api/production/propose`, `/api/production/<int:rid>/validate`, `/api/production/<int:rid>/send` … (+2) |
| `modules/public_api.py` | 836 | Stellio — API publique, partie 1 (v1.1.7) : jetons d'accès, routes /api/v1 réduites, documentation OpenAPI, journal. | `/api/tokens`, `/api/tokens`, `/api/tokens/<int:tid>`, `/api/tokens/log` … (+2) |
| `modules/report_csv.py` | 120 | Stellio — export CSV du bilan d'impression (1.2.2). | `/api/reports/period.csv` |
| `modules/session_manager.py` | 198 | Stellio — sessions actives : liste, révocation d'une session ou de toutes les autres (1.1.7). | `/api/sessions`, `/api/sessions/<sid>/revoke`, `/api/sessions/revoke-others` |
| `modules/shape_search.py` | 348 | Stellio — recherche géométrique « pièces similaires » (1.1.7). | `/api/similar`, `/api/similar/status`, `/api/similar/skipped`, `/api/similar/skipped/retry` … (+1) |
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
| `interface/index.html` | 5994 |
| `interface/loginlog.js` | 38 |
| `interface/management.js` | 371 |
| `interface/paged.js` | 217 |
| `interface/planning.js` | 248 |
| `interface/script.js` | 29936 |
| `interface/style.css` | 11271 |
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
  2960  page-repair
  3026  page-trace
  3035  page-plugin-view
  3039  page-plugins
  3046  page-suite
  3053  page-planning
  3088  modal-planning-settings
  3095  page-bigprint
  3211  page-converter
  3287  page-sosprint
  3547  page-acct-likes
  3557  page-acct-creations
  3567  page-printers
  3582  page-resin
  3585  page-spoolman
  3785  modal-select-type
  3807  modal-backup-options
  3858  modal-local-manual
  3884  modal-smb
  3929  modal-nfs
  3966  modal-slicer-import-assign
  3985  modal-slicer
  4041  modal-merge3mf
  4079  modal-nesting
  4138  modal-confirm
  4156  modal-3d-viewer
  4219  modal-partners
  4231  modal-feedback-code
  4263  modal-feedback-code-view
  4280  modal-feedback
  4358  modal-about
  4426  modal-trash
  4450  modal-journal
  4475  modal-shortcuts
  4515  modal-source-types
  4544  modal-rename-source
  4568  modal-filters
  4712  modal-tag-manager
  4762  modal-bulk-tag
  4792  modal-download
  5003  modal-add-remote-instance
  5038  modal-add-printer
  5308  modal-already-printed
  5341  modal-file-actions
  5462  modal-file-metadata
  5472  modal-print-photos
  5504  modal-photo-source
  5527  modal-share-file
  5564  modal-move-file
  5593  modal-delete-file
  5611  modal-rename-file
  5633  modal-split-plates
  5671  modal-duplicates
  5706  modal-qrcode-remote
  5759  modal-qrcode-apk
  5805  modal-whats-new
  5836  modal-bulk-rename
  5907  modal-repair-diff
  5972  modal-bp-picker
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
   403  _typeFilterTotal
   408  hasActiveFilters
   414  clearSearchAndFilters
   445  _hoverThrottleSet
   452  translateSortOptions
   460  translateAuthFields
   504  loadAppConfig
   521  _fetchServerBootId
   529  _checkServerRestarted
   540  startServerRestartWatcher
   548  watchServerRestartFast
   558  balanceSettingsColumns
   579  applyServerEditionUI
   597  applyAllowedSourceTypes
   620  openLocalManualModal
   653  exportBackup
   671  runBackupExport
   729  importBackup
   769  showConfirmDialog
   811  showUpdateFailureNotice
   848  showBackupRestartPopup
   869  initKofiButton
   882  _fbT
   888  _fbStatusLabel
   893  _fbTypeLabel
   898  _fbFmtDate
   903  openFeedbackOnGithub
   909  _fbNewReplyBadge
   917  _fbUpdateBadge
   925  _fbSaveDraft
   936  _fbLoadDraft
   947  _fbUpdateCounters
   952  _fbShowError
   958  switchFeedbackTab
   966  openFeedbackModal
  1005  _fbValidate
  1016  _fbCodeTotal
  1017  _fbCodeRender
  1045  _fbCodeClear
  1046  _fbCodeError
  1047  openFeedbackCodeEditor
  1064  saveFeedbackCode
  1079  viewFeedbackCode
  1087  copyFeedbackCode
  1102  _fbMediaKind
  1109  _fbMediaSize
  1110  _fbMediaAdd
  1124  _fbMediaRender
  1154  _fbMediaClear
  1155  _fbMediaWire
  1170  _fbMediaUploadAll
  1186  submitFeedback
  1258  openPrefilledIssue
  1267  loadFeedbackList
  1304  closeFeedbackDetail
  1310  openFeedbackDetail
  1361  sendFeedbackReply
  1401  closeFeedbackRequest
  1417  removeFeedbackRequest
  1433  checkFeedbackUpdatesOnStartup
  1451  checkModulesOnStartup
  1476  openBackupSettings
  1488  _loadDashboardBackups
  1536  dashboardBackupNow
  1551  _loadDashboardIssues
  1589  dashboardOpenIssue
  1598  _abT
  1604  _abFmtDate
  1609  _abFmtSize
  1614  autoBackupToggleFields
  1623  _abFillWeekdays
  1632  _abRenderFolder
  1641  _abRenderStatus
  1652  loadAutoBackupSettings
  1672  _abCollectInclude
  1678  saveAutoBackupSettings
  1711  autoBackupBrowseFolder
  1727  autoBackupResetFolder
  1735  runBackupNow
  1758  checkMissedBackupOnStartup
  1795  loadBackupList
  1841  restoreBackupFromList
  1867  deleteBackupFromList
  1889  startIntegrityCheck
  1931  pollIntegrityProgress
  1952  updateIntegrityUI
  1967  renderIntegrityResults
  1992  deleteFileFromIntegrity
  2016  repairFileFromIntegrity
  2056  isTypingContext
  2063  _getGridColumnCount
  2077  _updateKeyboardFocusVisual
  2089  setupKeyboardShortcuts
  2210  setupHoverDelegation
  2262  populateLanguageSelectors
  2293  window.handleThumbnailError
  2322  generateVisibleThumbnails
  2381  _applyTextSize
  2386  _applyColorblind
  2390  window.setTextSize
  2395  window.setColorblindMode
  2401  window.toggleHighContrast
  2406  window.toggleReduceMotion
  2411  _checkSettingsUndoAvailable
  2421  window.undoLastSettingsChange
  2438  window.requestThumbGeneration
  2505  refreshFileThumbnail
  2530  window.requestMetadataAnalysis
  2572  _showStockWarningToast
  2580  checkFavoritesRestock
  2592  _refreshFavoritesRestockBadge
  2606  loadFavorites
  2619  loadSeenFiles
  2630  _setFavoriteStarDom
  2641  _removeCardFromFavoritesView
  2647  _inFavoritesView
  2648  window.toggleFavorite
  2705  window.purgeDeletedFromLibrary
  2720  loadPrintQueueSet
  2733  updatePrintQueueCount
  2743  window.togglePrintQueue
  2775  loadPrintQueue
  2784  renderPrintQueue
  2822  setupPrintQueueDragDrop
  2844  persistPrintQueueOrder
  2868  updateFavoritesCount
  2876  toggleFavoritesFilter
  2923  window.toggleFavoritesFilterFromNav
  2956  decompressFile
  2979  extractArchiveEntry
  3006  showDecompressConfirmToast
  3021  window.dismissDecompressToast
  3030  window.confirmArchiveCleanup
  3062  _b64encodeUtf8
  3065  _b64decodeUtf8
  3069  prefillRememberedLogin
  3086  _isSessionConfirmed
  3089  _markSessionConfirmed
  3092  _clearSessionConfirmed
  3096  showAutoLoginConfirm
  3118  checkAuth
  3150  showPanel
  3157  showApp
  3235  checkWhatsNew
  3251  dismissWhatsNew
  3265  _syncAppHeight
  3280  loadDashboard
  3318  _loadOnboardingChecklist
  3349  window._runOnboardingAction
  3353  window.dismissOnboardingChecklist
  3362  _getStoredDashboardConfig
  3373  _normalizeDashboardConfig
  3379  _paintDashboardConfig
  3398  applyDashboardConfig
  3436  _getCurrentDashboardOrder
  3440  _getCurrentDashboardHidden
  3446  _saveDashboardConfig
  3465  _widgetLabel
  3470  _renderHiddenWidgetsPanel
  3489  window.hideDashboardWidget
  3494  window.showDashboardWidget
  3499  window.toggleDashboardEditMode
  3521  _setupDashboardDragAndDrop
  3561  _loadDashboardSos
  3594  _loadDashboardFavorites
  3627  _loadDashboardGcodes
  3657  window.openGcodeDetails
  3717  _loadDashboardProjects
  3744  _isProjectDone
  3748  _loadDashboardDoneProjects
  3784  _dashGalleryStop
  3788  _dashGalleryStart
  3800  _dashGalleryGo
  3811  window.dashboardGalleryStep
  3817  window.dashboardGalleryOpen
  3822  _loadDashboardGallery
  3865  _quoteDateLabel
  3871  _loadDashboardQuotes
  3918  _quoteLabels
  3946  _quoteDiscountCalc
  3954  _quoteApplyTotals
  3977  _quoteParseMoney
  3982  _quoteLongDate
  3986  _quoteFormOverlay
  4008  _quoteFetchPayload
  4014  _quoteBaseValues
  4027  window.openQuoteEditModal
  4096  window.openQuoteInvoiceModal
  4174  _quoteStatusLabel
  4175  _quoteTypeLabel
  4176  _isoOffset
  4180  _isoToLong
  4181  _isoToShort
  4184  _quoteClientsLoad
  4197  _quoteClientDetails
  4204  _quoteClientInfo
  4211  _quotePost
  4217  _quoteRefreshViews
  4221  window.setQuoteStatus
  4229  window.openQuoteRowMenu
  4257  window.openQuoteDepositModal
  4328  window.openQuoteCreditModal
  4380  window.openQuoteEmailModal
  4453  window.openClientsModal
  4469  _clientsRenderList
  4492  window._clientsImport
  4498  window._clientsRenderForm
  4554  window.openAccountingExportModal
  4585  _collectSmtpSettings
  4592  loadSmtpSettings
  4605  window.saveSmtpSettings
  4609  window.testSmtp
  4618  _ordersApi
  4624  _orderStatusLabel
  4627  window.openOrdersModal
  4642  _ordersRender
  4690  _orderMarginHtml
  4702  window._orderAdd
  4713  window._orderSet
  4718  window._orderTrack
  4790  window._orderDelete
  4797  loadWorkshopSettings
  4806  window.saveWorkshopSettings
  4816  _renderQuoteHistory
  4860  window.openQuoteHistoryModal
  4885  window.openQuotePdf
  4910  window.downloadStoredQuote
  4935  window.deleteStoredQuote
  4953  _loadDashboardTimelapses
  4992  _loadDashboardMqtt
  5031  window.openMqttEntitiesModal
  5087  _loadDashboardStats
  5112  _loadDashboardMaintenance
  5148  _loadDashboardQueue
  5176  _loadDashboardDownloads
  5209  _loadDashboardInstances
  5241  _loadDashboardAccounts
  5293  _loadDashboardUpdate
  5312  _filamentSwatchStyle
  5322  _renderDashboardUpdate
  5338  _loadDashboardSuggestions
  5394  goToFileInLibrary
  5409  loadNotifications
  5428  _updateNotifBadge
  5435  _notifText
  5451  _renderNotifList
  5482  _formatRelativeTime
  5490  window.toggleNotificationPanel
  5514  window.handleNotificationClick
  5527  window.openAllNotifications
  5533  window.markAllNotificationsRead
  5543  window.deleteNotificationItem
  5553  createNotification
  5568  startNotificationPolling
  5575  _getPresenceClientId
  5588  _currentPageName
  5592  _sendPresenceHeartbeat
  5613  _renderPresenceIndicator
  5629  startPresence
  5636  isFileViewedByOther
  5643  updateBrowserNotifStatus
  5661  window.requestBrowserNotifPermission
  5669  maybeFireBrowserNotifications
  5688  getTourSteps
  5765  window.startTour
  5773  _tourDemoThumb
  5778  _tourDemoData
  5794  _tourAddDemoCard
  5813  _tourRemoveDemo
  5820  _tourOpenDemoModal
  5840  _showTourStepAt
  5873  _isTourTargetVisible
  5879  _positionTourStep
  5921  window.nextTourStep
  5925  window.prevTourStep
  5929  window.skipTour
  5933  endTour
  5944  _markWhatsNewSeen
  5953  maybePromptAddSource
  5980  window.closeAddSourcePrompt
  5981  window.confirmAddSourcePrompt
  5986  maybeAutoStartTour
  5995  _staticCommands
  6009  _navCommands
  6025  _fileCommands
  6040  _tagCommands
  6061  _filamentCommands
  6075  _slicerProfileCommands
  6089  _loadCommandPaletteCaches
  6104  _filterAndScore
  6112  _rebuildCommandResults
  6159  _highlightSelectedCommand
  6166  _executeCommand
  6173  window.openCommandPalette
  6183  window.closeCommandPalette
  6206  _loadDashboardPrinters
  6254  _stopDashboardCameras
  6263  _renderDashboardCameras
  6311  _ensureModal
  6325  _closeCameraPopup
  6331  openCameraPopup
  6366  openCameraPicker
  6402  _loadDashboardHistory
  6431  _ensureLowStockThresholds
  6448  _isLowStockUI
  6455  loadLowStockSettings
  6468  window.saveLowStockSettings
  6497  _loadDashboardStock
  6547  _restockKeyOf
  6551  window.toggleRestockFlag
  6568  _loadDashboardRestock
  6620  _restockLabel
  6625  window.restockOrder
  6632  window.restockSnooze
  6652  _recentAdded
  6653  _recentRank
  6654  _recentFilesTop
  6655  _recentSignature
  6656  _recentTrackNewFiles
  6673  _loadDashboardRecentFiles
  6705  showToast
  6722  showProgressToast
  6750  postFormWithProgress
  6772  showUndoToast
  6818  showGenericUndoToast
  6914  checkSpoolmanAutoDiscovery
  6946  checkSlicerDefaultDiscovery
  6956  showSlicerDefaultPopup
  7032  checkAccountsStatusOnStartup
  7067  startAutoFileMonitor
  7106  escapeHtml
  7112  escapeJs
  7122  formatSize
  7128  openLinksModal
  7165  openModal
  7171  loadSourceSuggestions
  7218  closeModal
  7226  pickPhoto
  7263  loadFileMetadata
  7274  addSource
  7293  loadRemoteInstances
  7310  discoverRemoteInstances
  7342  addDiscoveredRemoteInstance
  7350  _renderRemoteInstances
  7374  copyLocalPeerKey
  7383  openAddRemoteInstanceModal
  7428  pingRemoteInstance
  7445  deleteRemoteInstance
  7457  sendFileToRemoteInstance
  7475  _openSendToInstancePicker
  7507  _doSendToRemoteInstance
  7511  _sendToRemoteInstanceNow
  7527  _openRemoteFolderPicker
  7617  loadSources
  7629  renderSources
  7640  window.openSourceTypes
  7654  window.toggleAllSourceTypes
  7659  window.saveSourceTypes
  7684  window.editSourceName
  7695  showConfirmModal
  7708  deleteSource
  7739  _kickFileAnalysis
  7750  loadFiles
  7826  warnUnavailableSources
  7833  pollScanProgress
  7907  updateScanBadge
  7925  showScanBadge
  7945  hideScanBadge
  7957  updateFooterCounts
  7982  _detailSortFn
  8002  _folderFilesSort
  8007  _headerSortValue
  8011  refreshFilePrintColumns
  8034  _detailDate
  8039  _detailDuration
  8056  buildDetailsHeader
  8085  applySorting
  8121  _applyThumbPausedUI
  8135  toggleThumbPause
  8146  startThumbProgressMonitor
  8218  _applySourceMap
  8228  _markNetworkSourcesDown
  8234  loadSourceStatus
  8256  _sourceStateHtml
  8260  _refreshSourceBadges
  8270  _loadDashboardSources
  8278  _renderDashboardSources
  8324  _fileInfoFetchMeta
  8344  _fileInfoLoadCostSettings
  8365  window.openFileInfoModal
  8672  renderFileCard
  8765  window.toggleSelectionMode
  8780  window.toggleFileSelection
  8802  window.selectAllFiles
  8808  updateSelectionCount
  8814  _stockConfirmMessage
  8818  _batchSpoolStep
  8888  _slicerBatchPost
  8902  window.sendSelectedToSlicer
  8929  window.deleteSelectedFiles
  8972  _pollRegeneratedThumbs
  9016  window.regenSelectedThumbnails
  9049  buildLibraryEmptyStateHTML
  9079  _libFolderCollapsed
  9080  _libFolderSave
  9100  renderFiles
  9160  buildFolderBlock
  9184  armMoreSentinel
  9211  renderChunk
  9251  window._libRenderEnsure
  9267  startPendingThumbPolling
  9313  startThumbnailGeneration
  9319  processBatch
  9360  updateFileThumbnail
  9384  startThumbAutoRefresh
  9420  startThumbFailureMonitor
  9441  showThumbSummaryModal
  9494  loadTags
  9505  renderTagFilters
  9516  updateSidebarCounts
  9530  openTagModal
  9533  openTagManagerModal
  9592  createGlobalTag
  9623  applyTagsToFile
  9652  openBulkTagModal
  9669  openBulkRenameModal
  9688  _toggleBulkRenameFields
  9694  _computeBulkRenameName
  9722  window.updateBulkRenamePreview
  9744  window.applyBulkRename
  9790  applyTagsToSelection
  9820  window.deleteTag
  9848  window.editTag
  9873  updateThingiverseFooterStatus
  9880  _fillDownloadSources
  9896  loadDownloadSources
  9919  openDownloadModal
  9932  chooseDownloadFiles
  9974  handleDownload
 10002  startDownload
 10053  createDownloadToast
 10066  updateDownloadToast
 10083  removeDownloadToast
 10093  reorganizeDownloadToasts
 10104  cancelDownload
 10117  window.openCreateFolderModal
 10258  window.browseDownloadLocation
 10272  _filterByAdvancedFilters
 10290  applyFilters
 10310  toggleAstuceSubmenu
 10323  openFiltersModal
 10343  applyFiltersFromModal
 10381  resetFilters
 10423  renderSmartCollections
 10439  window.toggleSmartCollection
 10446  _loadSavedFilters
 10454  _persistSavedFilters
 10458  renderSavedFiltersList
 10475  window.saveCurrentFilterSet
 10497  window.applySavedFilterSet
 10520  window.deleteSavedFilterSet
 10526  renderFilterTagsModal
 10547  openFileWith
 10573  _fillPrinterSlicerSelect
 10586  _slicerLabelFor
 10591  _refreshSlicerPrinterHint
 10613  sendToSlicer
 10632  _loadSlicerQuickEstimate
 10673  _runPrePrintCheck
 10697  _loadProcessProfileSelect
 10735  _spoolDotHex
 10739  _spoolDotGradient
 10746  _spoolDotStyle
 10753  _slicerSpoolRefresh
 10779  _slicerSpoolRenderOptions
 10788  window.filterSlicerSpools
 10791  _loadSlicerSpoolBox
 10824  window.onSlicerSpoolChange
 10851  recenterViewerCamera
 10860  disposeViewer3D
 10920  _sourceUnavailableReason
 10938  showSourceUnavailablePopup
 10961  open3DViewer
 10978  sendViewerFileToSlicer
 10986  updatePlateNavUI
 11003  goToPlate
 11011  close3DViewer
 11036  makeAxisLabelSprite
 11058  buildAxisGizmo
 11082  _getViewerOrientationMatrix
 11094  setViewerOrientation
 11124  computeOverhangVertexColors
 11167  _scoreMeshOrientation
 11217  computeOrientationSuggestions
 11249  suggestBestOrientation
 11286  _explainOrientationSuggestion
 11312  _applySuggestedOrientation
 11323  toggleOverhangView
 11335  _viewerLiftRGB
 11342  _viewerLiftColorArray
 11353  _syncViewerColorAttr
 11361  _createViewerRenderer
 11381  load3DModel
 11558  loadSlicerSettings
 11598  _profileTypeMeta
 11606  loadSlicerProfiles
 11621  showSlicerAutoImportPopup
 11667  filterSlicerProfiles
 11672  filterSlicerProfilesByType
 11677  _populatePrinterSelects
 11703  _populateMaterialSelects
 11738  renderSlicerProfiles
 11811  reassignSlicerProfilePrinter
 11825  confirmSlicerProfileMatch
 11829  reassignSlicerProfileType
 11844  importSlicerProfiles
 11869  _confirmSlicerImportWithoutPrinters
 11882  window.openSlicerProfileFilePicker
 11890  window.openSlicerImportAssignModal
 11914  confirmSlicerImportAssign
 11964  autoDetectSlicerProfiles
 11993  importSlicerProfileJson
 12021  saveSlicerProfilesWatchDir
 12055  refreshSlicerProfiles
 12079  deleteSlicerProfile
 12098  _t3
 12106  requestProfileRecommendation
 12144  _fmtDurationSec
 12152  renderProfileSuggestions
 12191  _useSuggestedProfile
 12210  _refineSuggestionTime
 12245  renderProfileRecommendation
 12275  openNestingModal
 12288  runNesting
 12321  renderNestingPreview
 12357  requestBatchProfileRecommendation
 12396  sendNestedPlateToSlicer
 12403  _hexToRgb
 12407  _shadeColor
 12414  applyCustomAccent
 12421  clearCustomAccent
 12427  _getPaletteId
 12432  _getCustomColors
 12440  _saveCustomColors
 12446  applyCustomColors
 12451  _syncThemeColorMeta
 12457  applyPalette
 12464  _rgb2hsl
 12475  _hsl2hex
 12481  _paletteFromPixels
 12506  _buildPalette
 12524  _getMatchedPalette
 12531  _isMatchedActive
 12536  _applyMatchedPalette
 12543  _syncMatchedCard
 12554  _matchColorsToBackground
 12577  _cssColorToHex
 12587  _currentBgUrl
 12593  _getBgOpts
 12601  _bgFocusX
 12611  applyBackgroundImage
 12634  _downscaleImageToDataUrl
 12650  setBackgroundImageFromFile
 12664  resetBackgroundImage
 12668  removeBackgroundImage
 12673  refreshBackgroundControls
 12685  _wireBackgroundControls
 12710  buildThemeEditor
 12834  refreshThemeEditor
 12852  applyTheme
 12862  applyFabricant
 12865  initSettings
 12949  _accordIsPopup
 12952  _accordPopupKey
 12953  _accordClosePopup
 12963  _accordOpenPopup
 12976  toggleAccord
 13003  normalizeSpoolmanUrl
 13018  saveSpoolmanUrl
 13044  loadSpoolmanSettings
 13068  deleteSpoolmanUrl
 13092  loadOllamaSettings
 13120  applyAiEnabledUI
 13150  applyOrientationSuggestAiState
 13159  applyProfileRecommendAiState
 13171  applySosprintAiState
 13184  toggleAiEnabled
 13203  applyAutoScanUI
 13211  toggleAutoScanEnabled
 13230  saveAutoScanInterval
 13253  loadAutoScanSettings
 13267  loadThumbColorSetting
 13278  loadThumbPerfSetting
 13288  window.applyThumbPerf
 13301  _syncSplashTheme
 13319  _thumbIsManual
 13320  _syncThumbColorControls
 13328  window.setThumbManual
 13340  _followThumbColor
 13352  resetThumbColor
 13359  applyThumbColor
 13392  loadManualInventorySettings
 13404  toggleManualInventoryEnabled
 13430  applyLaunchAtStartupUI
 13439  toggleLaunchAtStartup
 13465  toggleLaunchMinimized
 13487  loadStartupSettings
 13517  formatCost
 13523  applyCurrencySymbols
 13529  _sourceLabelFor
 13536  renderSpoolsList
 13567  loadCostSpoolsFromInventory
 13601  updateSpoolPrice
 13608  setDefaultSpool
 13615  applyCommercialFlag
 13628  window.onCommercialToggle
 13638  onSettingsPrinterPowerSelectChange
 13648  loadPrintCostSettings
 13684  savePrintCostSettings
 13750  _renderQuoteLogoPreview
 13773  _fillQuoteSettingsForm
 13789  onQuoteLogoSelected
 13818  removeQuoteLogo
 13824  window.fillQuoteTermsDefault
 13826  saveQuoteSettings
 13867  toggleOllamaGuide
 13874  copyOllamaCmd
 13885  copyOllamaGuideCmd
 13891  ollamaErrorMessage
 13905  _aiProviderInfo
 13909  loadAiProviderSettings
 13920  refreshAiProviderUI
 13952  onAiProviderChange
 13982  saveAiProviderKey
 14003  deleteAiProviderKey
 14017  saveAiProviderModel
 14030  _aiCloudStatus
 14040  listAiProviderModels
 14060  testAiProvider
 14084  testOllamaConnection
 14134  recommendOllamaModel
 14200  saveOllamaSettings
 14216  ollamaAutoTag
 14277  ollamaAddSuggestedTag
 14322  mergeSosprintHypotheses
 14332  getSosprintFormValues
 14343  _sosprintSettingsMode
 14348  _sosprintProfileState
 14352  updateSosprintSettingsVisibility
 14366  getSosprintPrintSettings
 14391  loadSosprintProfiles
 14415  onSosprintProfileChange
 14431  onSosprintProfileStateChange
 14435  setSosprintPrintSettings
 14467  setSosprintPhoto
 14493  clearSosprintPhoto
 14565  runSosprintDiagnosis
 14710  renderSosprintSuspects
 14739  renderSosprintQuestionStep
 14767  resetSosprintInvestigation
 14777  resetSosprintResolveBox
 14903  loadSosprintHistory
 14952  resumeSosprintConversation
 15016  deleteSosprintConversation
 15220  getSpoolmanUrl
 15231  loadSpoolmanPage
 15299  loadSpoolmanServer
 15335  loadManualSpoolInventory
 15369  _manualSpoolFilterValue
 15377  _manualSpoolFilterState
 15386  _populateManualSpoolFilterOptions
 15406  _applyManualSpoolFiltersAndSort
 15430  _bindManualSpoolFilterListeners
 15456  renderManualSpoolGrid
 15464  _renderManualSpoolCards
 15558  openSpoolInventoryModal
 15641  saveSpoolInventoryEntry
 15676  openSpoolImportModal
 15709  previewSpoolImport
 15745  confirmSpoolImport
 15767  toggleArchiveManualSpool
 15780  deleteManualSpoolFromInventory
 15797  _tf
 15803  applyRoleUI
 15823  _extrasGetPrinters
 15832  _extrasPrinterOptions
 15837  _extrasNumInput
 15841  _initSpoolDetailExtras
 15857  _extrasFmtDate
 15861  _loadSpoolDrying
 15872  _dryPost
 15886  _renderSpoolDrying
 15959  _calibSummary
 15971  _loadSpoolCalib
 15984  _renderSpoolCalib
 16044  _loadSlicerCalibBox
 16073  _partCatLabel
 16078  openPartsModal
 16108  loadParts
 16156  _partsShowForm
 16191  _maintenancePartOptions
 16200  _maintenancePartOptionsHtml
 16206  _refreshMaintenancePartSelect
 16212  _handleMaintenanceResetPart
 16222  checkPartsLowAlerts
 16236  checkDryingDueAlerts
 16251  checkStellioExtrasAlerts
 16258  loadGuests
 16296  loadAccounts
 16312  createAccount
 16337  createGuest
 16355  _prePrintWarningHtml
 16380  _pushShowProviderFields
 16385  loadPushSettings
 16400  _collectPushSettings
 16410  savePushSettings
 16418  testPush
 16428  _collectMqttSettings
 16444  loadMqttSettings
 16464  refreshMqttStatus
 16476  saveMqttSettings
 16484  testMqtt
 16502  _reportFmtGrams
 16503  _reportFmtHours
 16504  _reportDelta
 16516  _reportTitle
 16520  _reportLoadFreq
 16523  _reportSaveFreq
 16525  _reportIso
 16526  _reportParseIso
 16528  _reportModel
 16554  _reportPeriodLabel
 16570  openMonthlyReport
 16620  _reportShift
 16632  loadReport
 16669  exportReportCsv
 16682  exportReport
 16720  _loadSpoolReport
 16756  loadModelUpdates
 16776  _renderModelUpdates
 16828  autoCheckModelUpdates
 16844  _detailFromSpoolman
 16869  _detailFromManual
 16888  _detailFromTigerTag
 16910  _typicalTempsFor
 16915  showSpoolDetailPopup
 17025  renderSpoolmanGrid
 17078  updateAccountBadge
 17094  showAccountKeyConfigured
 17100  showAccountKeyInput
 17121  saveAccountKey
 17146  nexprintBrowserLogin
 17192  platformBrowserLogin
 17242  makerWorldStep1
 17272  makerWorldStep2
 17294  makerWorldReset
 17304  makerWorldShowLogin
 17312  makerWorldOnConnected
 17329  makerWorldDisconnect
 17345  tigerTagAutoDetectStudio
 17371  tigerTagPasswordLogin
 17400  loadTigerTagStudioDir
 17409  saveTigerTagStudioDir
 17440  tigerTagOnConnected
 17452  tigerTagShowLogin
 17460  tigerTagDisconnect
 17477  loadTigerTagSpools
 17496  startTigerTagAutoRefresh
 17511  _materialRank
 17526  _materialSections
 17548  _observeMaterialGrid
 17559  _fitMaterialBodies
 17593  _spoolGroupKey
 17597  _spoolGroupBadge
 17605  _openSpoolGroupPopup
 17631  _deleteSpoolFromGroup
 17647  renderTigerTagGrid
 17698  loadAccountBadges
 17745  setupNavDragAndDrop
 17782  getNavOrderFromList
 17785  applyNavOrderToSidebar
 17793  applyNavOrderToList
 17801  onNavOrderChanged
 17815  loadNavOrder
 17838  setupEventListeners
 17899  loadSecurityQuestionFor
 17980  showRecoveryCodeModal
 18040  updateHeaderVisibilityForPage
 18077  resetGlobalSearch
 18142  openMobileSidebar
 18147  closeMobileSidebar
 18152  toggleMobileSidebar
 18182  setPluginUpdatesBadge
 18194  refreshPluginUpdatesBadge
 18211  applyLibraryView
 18271  _uploadDroppedFiles
 18308  window.__stellioHandleDroppedPaths
 18462  handleFilePicker
 18497  rebuildFilteredFiles
 18528  _photoErr
 18539  _photoResize
 18547  _photoRefreshIndex
 18569  window._photoIndexCtl
 18574  window.openPhotoSearch
 18635  cancelSemanticSearch
 18657  isSemanticQuery
 18665  setSearchMode
 18690  runSemanticSearch
 18767  handleSearchInput
 18816  clearSearchInput
 18828  getRecentSearches
 18836  saveRecentSearch
 18845  removeRecentSearch
 18850  clearRecentSearches
 18854  renderRecentSearchesDropdown
 18892  setupRecentSearches
 18921  openMobileSearch
 18926  closeMobileSearch
 18934  toggleNavItem
 19025  _openInPcSlicer
 19047  _confirmSendToSlicer
 19208  window.selectFolderFiles
 19225  updateFolderSelectionBar
 19246  window.sendFolderSelectionToSlicer
 19256  window.clearFolderSelection
 19267  window.testFolderFiles
 19268  window.testBatchSend
 19269  window.testBatchPreview
 19287  loadRepairFiles
 19308  _repairCountLabel
 19312  updateRepairHero
 19329  renderRepairFiles
 19347  scanUnanalyzedFiles
 19397  updateRepairBadge
 19405  showRepairDiff
 19450  window.repairFile
 19495  window.repairAndRegenThumb
 19544  loadConverterFiles
 19559  getConverterFilteredList
 19574  renderConverterFiles
 19606  window.toggleConverterFileSelection
 19614  updateConverterActionState
 19636  window.convertSingleFile
 20019  checkPrinterCompatibility
 20055  displayCompatibilityIndicator
 20105  window.addPrinter
 20199  window.loadBambuddyPrinters
 20220  window.editPrinter
 20287  window.loadStats
 20406  _getRatingReasonLabels
 20418  _renderHistoryCostBadge
 20432  toggleCostEditor
 20455  saveHistoryCost
 20491  _renderHistoryRatingBlock
 20514  _resetHistoryRating
 20529  toggleFailureReasonPicker
 20543  _onFailureReasonChange
 20556  confirmFailureRating
 20566  rateHistoryEntry
 20588  _populateHistoryPlatformFilter
 20601  window.applyHistoryFilters
 20605  window.resetHistoryFilters
 20617  _historyFilterParams
 20630  _historyWeekLabel
 20641  _renderHistoryPager
 20654  window.historyGoToWeek
 20660  window.loadHistory
 20775  _refreshHistoryDay
 20784  _historyTraceChip
 20792  _historyTraceButton
 20800  window.toggleHistoryDay
 20808  _checkHistoryFileExists
 20818  window.viewHistoryFile
 20826  window.reprintHistoryFile
 20835  loadDownloadHistory
 20881  _blinkFileCard
 20901  _resolveLibraryPath
 20911  window.goToFileInLibrary
 20979  window.clearDownloadHistory
 20991  window.deleteHistoryEntry
 21005  window.clearAllHistory
 21022  loadPrinters
 21033  formatDuration
 21043  renderPrinters
 21097  _setupPrinterCardCameras
 21115  _startPrinterCardCamera
 21132  _stopPrinterCardCamera
 21145  _isResin
 21146  _printerOfflineLogoHtml
 21152  _setPrinterCardOffline
 21173  stopAllPrinterCardCameras
 21179  _costElecLabel
 21181  getPrinterIcon
 21189  _renderSpoolChips
 21216  _miniWidgetSuppressed
 21220  _applyMiniWidgetVisibility
 21232  _updateMiniPrinterWidget
 21259  window.dismissMiniPrinterWidget
 21265  window._openMiniWidgetTarget
 21275  _normalizePrintJobName
 21285  _findLibraryFileForPrintJob
 21300  _printJobThumbError
 21306  _updatePrinterCardJob
 21337  initAccountCardsCollapsible
 21366  refreshAllPrinters
 21453  _checkMaintenanceBadge
 21476  openMaintenanceModal
 21625  renderMaintenanceBrandRecommendations
 21648  onMaintenanceBrandChange
 21664  quickAddRecommendedTask
 21681  loadMaintenanceTasks
 21709  renderMaintenanceTasks
 21752  toggleEditMaintenanceTask
 21776  saveMaintenanceTaskEdit
 21800  addMaintenanceTask
 21824  resetMaintenanceTask
 21838  deleteMaintenanceTask
 21852  addManualHours
 21874  startMaintenanceDueChecker
 21880  checkMaintenanceDueGlobal
 21897  showMaintenanceAlertPopup
 21921  checkLowStockOnStartup
 21933  showLowStockToast
 21969  showLowStockListPopup
 22003  _openShopUrl
 22007  showLowStockShopPopup
 22145  openPrinterMonitor
 22169  initMonitorUI
 22231  fetchAndUpdateMonitor
 22238  updateMonitorUI
 22313  _formatPrinterFinishedAt
 22326  loadPrinterCamera
 22360  closePrinterMonitor
 22374  renderTempRow
 22383  refreshPrinterStatus
 22388  deletePrinter
 22406  window.openAddPrinterModal
 22423  _printerTypeLabel
 22428  window.discoverPrinters
 22468  window.applyDiscoveredPrinter
 22494  window.togglePrinterFields
 22543  window.manualCheckUpdate
 22878  window.showQuitConfirmation
 22925  loadAppVersion
 22951  onDiagnosticAccordToggle
 22966  refreshDebugSessionStatus
 22980  enableDebugSessionAndRestart
 23008  startDiagnosticConsolePoll
 23018  stopDiagnosticConsolePoll
 23024  pollDiagnosticConsole
 23059  _journalFolder
 23065  openJournalModal
 23071  loadJournal
 23102  undoJournalEntry
 23114  _loadDashboardHealth
 23135  openHealthAlertsPopup
 23169  _trashKindLabel
 23173  _trashLeft
 23179  _trashSub
 23188  _fetchTrashItems
 23197  _updateTrashBadge
 23203  refreshTrashBadge
 23209  showTrashedToast
 23224  _loadDashboardTrash
 23244  _trashRefreshViews
 23253  restoreTrashItem
 23269  window.restoreTrashBatch
 23271  purgeTrashItem
 23284  emptyTrash
 23297  saveTrashRetention
 23305  openTrashModal
 23311  loadTrashModal
 23340  _loadDashboardChangelog
 23360  _healthDuration
 23365  _healthRows
 23387  refreshDiagnosticHealth
 23408  copyDiagnosticHealth
 23426  cancelIntegrityCheck
 23432  cancelThumbQueue
 23444  clearDiagnosticConsole
 23450  exportDiagnosticLogs
 25366  _applyCostSpoolSelection
 25378  _applyCostPrinterSelection
 26271  _isHiddenPlatePath
 26275  projectFileThumb
 26286  window.openProjectFile3D
 26301  window.openProjectFileInSlicer
 26307  refreshProjectsViews
 26316  _pickerShowError
 26322  _pickerClearError
 26334  renderProjectsGrid
 26370  window.setProjectsFilter
 26377  loadProjects
 26397  renderProjectCard
 26431  window.openProjectFormModal
 26475  window.saveProjectForm
 26513  window.deleteProjectConfirm
 26527  window.openProjectDetailModal
 26551  _gcodeItemHtml
 26581  window.openProjectGcodeInSlicer
 26594  window.downloadProjectGcode
 26620  _projectGcodeSectionHtml
 26633  window.uploadProjectGcodes
 26654  window.openFileGcodesModal
 26676  _renderFileGcodes
 26694  window.uploadFileGcodes
 26715  window.deleteFileGcode
 26725  window.saveProjectGcodeNotes
 26733  window.deleteProjectGcode
 26742  refreshProjectDetail
 26796  _scheduleProjectDetailRefresh
 26825  window.updateProjectFileQty
 26845  window.setProjectFileNeeded
 26860  window.removeProjectFile
 26874  window.openProjectFilePicker
 26881  window.openAddToProjectModal
 26960  window.openProjectFormForFile
 26967  window.confirmAddFileToProjects
 26987  window.confirmAddFilesToProject
 27008  window.openSelectionProjectModal
 27041  window.selectionOpenNewProject
 27048  window.selectionOpenExistingProjectList
 27077  window.confirmSendSelectionToProjects
 27099  _detectMobileBrowserContext
 27114  _renderPwaBrowserHint
 27146  window.openRemoteQRModal
 27152  window.openApkQRModal
 27174  window.copyApkDownloadUrl
 27185  window.setQrFormat
 27197  _loadQrCode
 27230  window.toggleRemoteAccessEnabled
 27257  window.loadRemoteAccess
 27336  window.saveFixedRemoteAccess
 27368  window.disableFixedRemoteAccess
 27389  window.saveCustomRemoteAccess
 27422  window.disableCustomRemoteAccess
 27443  window.copyRemoteUrl
 27586  suggestBedSize
 27596  applyBedSizeSuggestion
 27623  _reportRoundRect
 27627  _reportFit
 27633  _reportLoadImage
 27641  _renderPrintReportCanvas
 27733  window.openPrintReport
 27793  _workshopStatusInfo
 27800  _workshopTileHtml
 27827  _workshopRefresh
 27849  _workshopTick
 27853  _workshopKeepAwake
 27856  window.openWorkshopMode
 27913  window.onPrinterMeterKindChange
 27926  _collectMeterConfig
 27939  _fillMeterFields
 27952  window.testPrinterMeter
 27983  _refreshMeters
 28000  _startMeterPolling
 28005  window.openEnergyModal
 28025  _renderEnergy
 28058  window.deleteEnergySession
 28067  _fmtBytes
 28068  window.openTimelapseModal
 28088  _renderTimelapseList
 28123  window.saveTimelapseInterval
 28131  window.deleteTimelapse
 28139  loadTimelapsesPage
 28168  window.openStatusLinksModal
 28237  _acctCollapsedState
 28238  _acctSaveCollapsed
 28239  _acctResetOpen
 28241  refreshAcctModelsNav
 28268  _acctDate
 28274  _acctCard
 28302  loadAcctModels
 28348  _acctDestPopup
 28425  _acctDownloadUrls
 28487  runAcctDiagnostic
 28511  loadPrintablesAccount
 28523  savePrintablesAccount
 28536  disconnectPrintables
 28546  exportSpoolTag
 28559  _ofdLoadStatus
 28583  _ofdSearch
 28609  _ofdAdd
 28624  _ofdRefresh
 28636  _ofdImportFile
 28651  _optPick
 28670  _optImport
 28685  _ofdTab
 28696  openFilamentCatalogModal
 28872  _fetchPrintedFiles
 28878  _printedBaseName
 28879  _printedBadges
 28886  _printedWhen
 28891  removePrintedFile
 28907  loadPrintedPage
 28914  renderPrintedPage
 28958  _loadDashboardPrinted
 29049  runMerge3mf
 29125  _refreshLicenseBadge
 29139  _initLicenseBadge
 29215  _getUsageProfile
 29216  applyUsageProfile
 29400  window.StellioServerSlice
 29546  window.StellioExt
 29898  _collapseAllSections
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
| `de.json` | 4300 |
| `en.json` | 4300 |
| `es.json` | 4300 |
| `fr.json` | 4300 |
| `it.json` | 4300 |
| `ja.json` | 4300 |
| `pt.json` | 4300 |
| `zh.json` | 4300 |

## 8. Autres dossiers

| Dossier | Contenu | Fichiers |
|---|---|---|
| `tests/` | tests Pytest (API, navigateur avec Playwright) et vérifications du relais en Node (`*.mjs`) | 141 |
| `tools/` | outils de maintenance (génération de cartes, signature de plugins, notes de version, démarrage à blanc) | 448 |
| `sdk/` | SDK Python et JavaScript de l'API publique | 15 |
| `browser-extension/` | extension « Envoyer vers Stellio » (Chrome, Edge, Firefox) | 9 |
| `relay/` | relais Cloudflare Worker des signalements (issues GitHub) et nettoyage des pièces jointes | 5 |
| `apk-src/` | application Android compagnon (Java) | 22 |
| `packaging/` | lanceur et fichiers de construction des installateurs | 3 |
| `docs/` | documentation (architecture, sécurité, API, plugins, confidentialité, traductions du README) | 265 |
| `.github/` | workflows de construction, de signature et de publication | 14 |

Tests : 130 fichiers `tests/test_*.py`. Instantané des routes : `docs/routes.json` (`python tests/route_contract.py --update` après un ajout de route).
