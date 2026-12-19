# CODEMAP — Stellio v1.4.2

Carte de navigation du code, **générée** par `tools/gen_codemap.py` (numéros de ligne exacts pour cette version). Ne pas la modifier à la main : relancer le script. L'ancienne carte rédigée à la main (jusqu'à la 1.0.7, numéros de ligne périmés) est conservée dans `docs/CODEMAP-historique.md`.

## 1. Vue d'ensemble

| Élément | Fichier | Lignes |
|---|---|---|
| Serveur Flask (routes, base SQLite, services) | `main.py` | 30959 |
| Interface (une seule page) | `interface/index.html` | 6020 |
| Logique de l'interface | `interface/script.js` | 30116 |
| Styles | `interface/style.css` | 11501 |

- Version : `CURRENT_VERSION = "1.4.2"` (`main.py` l.21998).
- Pas de framework front : les pages sont des `<div class="page" id="page-*">` affichées/masquées, les fenêtres ont l'id `modal-*`.
- Toutes les chaînes de l'interface passent par l'i18n (`languages/*.json`, `data-i18n` / `I18N.t`).

## 2. `main.py` — routes

| Ligne | Méthodes | Chemin | Fonction |
|---|---|---|---|
| 6107 | POST | `/api/csp-report` | `api_csp_report` |
| 9591 | POST | `/api/files/analyze` | `api_analyze_file` |
| 9683 | GET | `/` | `index` |
| 9683 | GET | `/index.html` | `index` |
| 9688 | GET | `/script.js` | `ui_script` |
| 9693 | GET | `/paged.js` | `ui_paged_script` |
| 9698 | GET | `/v113.js` | `ui_v113_script` |
| 9704 | GET | `/planning.js` | `ui_planning_script` |
| 9711 | GET | `/suite.js` | `suite_js` |
| 9716 | GET | `/assistant.js` | `ui_assistant_script` |
| 9721 | GET | `/api_tokens.js` | `ui_api_tokens_script` |
| 9726 | GET | `/loginlog.js` | `ui_loginlog_script` |
| 9731 | GET | `/trace.js` | `ui_trace_script` |
| 9735 | GET | `/management.js` | `ui_management_script` |
| 9739 | GET | `/filament_tags.js` | `ui_filament_tags_script` |
| 9744 | GET | `/style.css` | `ui_style` |
| 9749 | GET | `/sw.js` | `ui_service_worker` |
| 9809 | GET | `/api/auth/first-launch` | `api_first_launch` |
| 9865 | POST | `/api/auth/register` | `api_register` |
| 9921 | POST | `/api/auth/login` | `api_login` |
| 9969 | POST | `/api/auth/logout` | `api_logout` |
| 9976 | GET | `/api/auth/me` | `api_me` |
| 9996 | POST | `/api/auth/first-login` | `api_first_login` |
| 10034 | GET | `/api/auth/accounts` | `api_accounts_list` |
| 10050 | POST | `/api/auth/accounts` | `api_accounts_create` |
| 10087 | GET | `/api/auth/guests` | `api_guests_list` |
| 10102 | POST | `/api/auth/guests` | `api_guests_create` |
| 10126 | PUT | `/api/auth/guests/<int:guest_id>` | `api_guests_update` |
| 10147 | DELETE | `/api/auth/guests/<int:guest_id>` | `api_guests_delete` |
| 10163 | GET | `/api/auth/security-question` | `api_get_security_question` |
| 10181 | POST | `/api/auth/recovery-code/regenerate` | `api_regenerate_recovery_code` |
| 10201 | POST | `/api/auth/reset-with-recovery` | `api_reset_with_recovery` |
| 10248 | GET | `/api/app-config` | `api_app_config` |
| 10258 | GET | `/api/sources` | `api_get_sources` |
| 10337 | GET | `/api/sources/status` | `api_sources_status` |
| 10391 | GET | `/api/sources/suggestions` | `api_source_suggestions` |
| 10443 | POST | `/api/sources` | `api_add_source` |
| 10485 | POST | `/api/sources/drop` | `api_add_sources_from_drop` |
| 10556 | POST | `/api/files/upload-drop` | `api_upload_dropped_files` |
| 10636 | PUT | `/api/sources/<int:source_id>` | `api_update_source` |
| 10689 | DELETE | `/api/sources/<int:source_id>` | `api_delete_source` |
| 10763 | GET | `/api/accounts` | `api_get_accounts` |
| 10781 | GET | `/api/accounts/<platform>` | `api_get_account` |
| 10804 | GET | `/api/accounts/<platform>/key` | `api_get_account_key` |
| 10828 | POST | `/api/accounts/thingiverse/validate` | `validate_thingiverse_account` |
| 10915 | POST | `/api/accounts` | `api_save_account` |
| 11093 | POST | `/api/accounts/nexprint/browser-login` | `api_nexprint_browser_login` |
| 11176 | GET | `/api/accounts/nexprint/browser-login/status` | `api_nexprint_browser_login_status` |
| 11348 | POST | `/api/accounts/<platform>/browser-login` | `api_platform_browser_login` |
| 11455 | GET | `/api/accounts/<platform>/browser-login/status` | `api_platform_browser_login_status` |
| 11464 | POST | `/api/accounts/printables` | `api_save_printables_account` |
| 11488 | DELETE | `/api/accounts/<platform>` | `api_delete_account` |
| 11562 | GET | `/api/file/mesh` | `api_file_mesh` |
| 11701 | GET | `/api/file/plate-count` | `api_file_plate_count` |
| 11938 | POST | `/api/files/split-plates` | `api_split_plates` |
| 12017 | GET | `/api/files/split-plates/<job_id>` | `api_split_plates_status` |
| 12028 | POST | `/api/files/split-plates/<job_id>/cancel` | `api_split_plates_cancel` |
| 12186 | POST | `/api/ui/activity` | `api_ui_activity` |
| 12195 | GET | `/api/thumb` | `api_get_thumb` |
| 12370 | GET | `/api/thumb/failures` | `api_thumb_failures` |
| 12382 | POST | `/api/thumb/check` | `api_check_thumb` |
| 12525 | GET | `/api/journal` | `api_journal_list` |
| 12555 | POST | `/api/journal/undo` | `api_journal_undo` |
| 12598 | POST | `/api/thumb/cancel` | `api_thumb_cancel` |
| 12624 | GET | `/api/thumb/progress` | `api_thumb_progress` |
| 12663 | POST | `/api/thumb/pause` | `api_thumb_pause` |
| 12674 | GET | `/api/thumb/summary` | `api_thumb_summary` |
| 12684 | POST | `/api/thumb/generate-now` | `api_generate_thumb_now` |
| 12723 | POST | `/api/thumb/regen-batch` | `api_regen_thumb_batch` |
| 12764 | POST | `/api/analysis/run` | `api_analysis_run` |
| 12772 | POST | `/api/files/analyze-now` | `api_analyze_now` |
| 12784 | GET | `/api/tags` | `api_get_tags` |
| 12796 | POST | `/api/tags` | `api_create_tag` |
| 12820 | PUT | `/api/tags/<int:tag_id>` | `api_update_tag` |
| 12845 | DELETE | `/api/tags/<int:tag_id>` | `api_delete_tag` |
| 12863 | POST | `/api/tags/restore` | `api_restore_tag` |
| 12888 | POST | `/api/files/tags` | `api_assign_tags` |
| 12916 | POST | `/api/files/tags/bulk-add` | `api_assign_tags_bulk_add` |
| 13671 | GET | `/api/files/print-columns` | `api_file_print_columns` |
| 13792 | GET | `/api/files/summary` | `api_files_summary` |
| 13821 | POST | `/api/files/lookup` | `api_files_lookup` |
| 13853 | GET | `/api/files` | `api_get_files` |
| 14056 | GET | `/api/files/changes` | `api_check_changes` |
| 14096 | POST | `/api/files/invalidate-cache` | `api_invalidate_cache_route` |
| 14102 | GET | `/api/scan/status` | `api_scan_status` |
| 14108 | GET | `/api/scan/delta` | `scan_delta` |
| 14130 | POST | `/api/files/share` | `api_create_share_link` |
| 14166 | GET | `/api/slicer-fetch/<token>/<path:fname>` | `slicer_fetch_file` |
| 14198 | GET | `/share/<token>` | `download_shared_file` |
| 14245 | GET | `/api/peer/handshake` | `api_peer_handshake` |
| 14255 | POST | `/api/peer/receive-file` | `api_peer_receive_file` |
| 14494 | POST | `/api/files/open-with` | `api_open_file_with` |
| 14533 | GET | `/api/files/exists` | `api_file_exists` |
| 14591 | POST | `/api/files/restore-batch` | `api_restore_trash_batch` |
| 14672 | POST | `/api/files/rename` | `api_rename_file` |
| 14741 | GET | `/api/files/duplicates` | `api_find_duplicates` |
| 14855 | GET | `/api/files/duplicates/similar` | `api_find_similar_duplicates` |
| 14952 | GET | `/api/stats` | `api_get_stats` |
| 15094 | GET | `/api/print-history` | `api_get_print_history` |
| 15199 | DELETE | `/api/print-history/<int:entry_id>` | `api_delete_print_history` |
| 15217 | DELETE | `/api/print-history/clear` | `api_clear_print_history` |
| 15257 | POST | `/api/print-history/manual` | `api_manual_print_history` |
| 15357 | GET | `/api/printed-files` | `api_printed_files` |
| 15381 | DELETE | `/api/print-history/by-file` | `api_print_history_delete_by_file` |
| 15446 | POST | `/api/print-history/sent` | `api_print_history_mark_sent` |
| 15475 | GET | `/api/print-history/by-file` | `api_print_history_by_file` |
| 15507 | POST | `/api/print-history/<int:entry_id>/rate` | `api_rate_print_history` |
| 15548 | POST | `/api/print-history/<int:entry_id>/cost` | `api_set_print_history_cost` |
| 15592 | GET | `/api/print-photos` | `api_get_print_photos` |
| 15622 | POST | `/api/print-photos` | `api_add_print_photo` |
| 15674 | GET | `/api/print-photos/<int:photo_id>/image` | `api_get_print_photo_image` |
| 15693 | PATCH | `/api/print-photos/<int:photo_id>` | `api_update_print_photo` |
| 15711 | DELETE | `/api/print-photos/<int:photo_id>` | `api_delete_print_photo` |
| 15732 | POST | `/api/browse-folder` | `api_browse_folder` |
| 15754 | POST | `/api/files/move` | `api_move_file` |
| 15848 | POST | `/api/files/decompress` | `api_decompress_archive` |
| 15913 | POST | `/api/archive/extract-entry` | `api_archive_extract_entry` |
| 15952 | POST | `/api/files/cleanup-archive` | `api_cleanup_archive` |
| 16915 | POST | `/api/slicer/pre-slice-estimate` | `api_request_slice_estimate` |
| 16960 | GET | `/api/slicer/pre-slice-estimate` | `api_get_slice_estimate` |
| 17215 | GET | `/api/slicer/process-profiles` | `api_slicer_process_profiles` |
| 17248 | POST | `/api/slicer/send` | `api_send_to_slicer` |
| 17446 | POST | `/api/slicer/send-batch` | `api_slicer_send_batch` |
| 17553 | POST | `/api/picker/folder` | `api_pick_folder` |
| 17573 | POST | `/api/picker/file` | `api_pick_file` |
| 17598 | POST | `/api/test-connection` | `api_test_connection` |
| 17694 | POST | `/api/download/create-folder` | `api_create_download_folder` |
| 17856 | GET | `/api/download/progress/<int:download_id>` | `api_download_progress` |
| 17871 | POST | `/api/download/cancel/<int:download_id>` | `api_download_cancel` |
| 18411 | POST | `/api/accounts/makerworld/login` | `makerworld_login_step1` |
| 18444 | POST | `/api/accounts/makerworld/verify` | `makerworld_login_step2` |
| 18473 | DELETE | `/api/accounts/makerworld/disconnect` | `makerworld_disconnect` |
| 19009 | POST | `/api/download/preview` | `api_download_preview` |
| 19054 | POST | `/api/download` | `api_download_file` |
| 19806 | GET | `/api/download-history` | `api_get_download_history` |
| 19825 | DELETE | `/api/download-history/clear` | `api_clear_download_history` |
| 19841 | GET | `/api/file/data` | `api_get_file_data` |
| 19897 | GET | `/api/model-notes` | `api_model_notes_get` |
| 19912 | PUT | `/api/model-notes` | `api_model_notes_put` |
| 19937 | GET | `/api/favorites` | `api_get_favorites` |
| 19957 | POST | `/api/favorites` | `api_toggle_favorite` |
| 19995 | GET | `/api/print-queue` | `api_get_print_queue` |
| 20013 | POST | `/api/print-queue` | `api_add_to_print_queue` |
| 20048 | DELETE | `/api/print-queue` | `api_remove_from_print_queue` |
| 20071 | POST | `/api/print-queue/reorder` | `api_reorder_print_queue` |
| 20095 | POST | `/api/presence/heartbeat` | `api_presence_heartbeat` |
| 20121 | GET | `/api/presence/active` | `api_presence_active` |
| 20149 | GET | `/api/notifications` | `api_get_notifications` |
| 20377 | POST | `/api/notifications` | `api_create_notification` |
| 20419 | POST | `/api/notifications/<int:notif_id>/read` | `api_mark_notification_read` |
| 20485 | GET | `/api/notifications/all` | `api_notifications_all` |
| 20518 | POST | `/api/notifications/clear-read` | `api_notifications_clear_read` |
| 20530 | POST | `/api/notifications/read-all` | `api_mark_all_notifications_read` |
| 20549 | DELETE | `/api/notifications/<int:notif_id>` | `api_delete_notification` |
| 20578 | GET | `/api/projects` | `api_get_projects` |
| 20620 | POST | `/api/projects` | `api_create_project` |
| 20653 | GET | `/api/projects/<int:project_id>` | `api_get_project` |
| 20699 | PUT | `/api/projects/<int:project_id>` | `api_update_project` |
| 20730 | DELETE | `/api/projects/<int:project_id>` | `api_delete_project` |
| 20766 | POST | `/api/projects/restore` | `api_restore_project` |
| 20799 | POST | `/api/projects/<int:project_id>/files` | `api_add_project_files` |
| 20833 | PUT | `/api/projects/<int:project_id>/files` | `api_update_project_file` |
| 21419 | GET | `/api/feedback/config` | `api_feedback_config` |
| 21430 | GET | `/api/system/modules` | `api_system_modules` |
| 21717 | GET | `/api/diagnostic/health` | `api_diagnostic_health` |
| 21729 | GET | `/api/logs/export` | `api_export_logs` |
| 21741 | POST | `/api/logs/export-native` | `api_export_logs_native` |
| 21774 | GET | `/api/logs/tail` | `api_logs_tail` |
| 21814 | GET | `/api/debug/session` | `api_debug_session_status` |
| 21820 | POST | `/api/debug/enable` | `api_debug_session_enable` |
| 21833 | GET | `/api/settings` | `api_get_settings` |
| 21868 | POST | `/api/settings/undo` | `api_undo_settings` |
| 21882 | POST | `/api/settings` | `api_save_settings` |
| 22022 | GET | `/api/suggestions` | `api_get_suggestions` |
| 22083 | GET | `/api/onboarding/status` | `api_onboarding_status` |
| 22117 | POST | `/api/onboarding/dismiss` | `api_onboarding_dismiss` |
| 22130 | GET | `/api/changelog/latest` | `api_changelog_latest` |
| 22156 | GET | `/api/changelog/recent` | `api_changelog_recent` |
| 22177 | POST | `/api/changelog/seen` | `api_changelog_seen` |
| 22904 | GET | `/api/update/check` | `api_check_update` |
| 22928 | GET | `/api/update/version` | `api_get_version` |
| 22937 | POST | `/api/update/download` | `api_download_update` |
| 22965 | POST | `/api/update/install` | `api_install_update` |
| 22994 | GET | `/api/update/last-failure` | `api_update_last_failure` |
| 23003 | POST | `/api/update/last-failure/dismiss` | `api_update_last_failure_dismiss` |
| 23010 | GET | `/api/printers` | `api_get_printers` |
| 23050 | POST | `/api/printers` | `api_add_printer` |
| 23112 | GET | `/api/printers/discover` | `api_discover_printers` |
| 23175 | GET | `/api/printers/<int:pid>/job-thumb` | `api_printer_job_thumb` |
| 23203 | GET | `/api/printers/<int:pid>/status` | `api_printer_status` |
| 23258 | POST | `/api/printers/<int:pid>/upload` | `api_printer_upload` |
| 23289 | PUT | `/api/printers/<int:pid>/brand` | `api_printer_set_brand` |
| 23313 | PUT | `/api/printers/<int:pid>/power` | `api_printer_set_power` |
| 23342 | GET | `/api/printers/<int:pid>/camera/stream` | `api_printer_camera_stream` |
| 23387 | PUT | `/api/printers/<int:pid>` | `api_edit_printer` |
| 23474 | DELETE | `/api/printers/<int:pid>` | `api_delete_printer` |
| 23596 | POST | `/api/bambuddy/printers` | `api_bambuddy_printers` |
| 23629 | GET | `/api/printers/<int:pid>/camera/bambuddy` | `api_printer_camera_bambuddy` |
| 24032 | GET | `/api/printers/<int:pid>/camera` | `api_printer_camera` |
| 24100 | GET | `/api/printers/<int:pid>/maintenance` | `api_printer_maintenance_list` |
| 24157 | POST | `/api/printers/<int:pid>/maintenance` | `api_printer_maintenance_create` |
| 24196 | POST | `/api/printers/maintenance/<int:task_id>/reset` | `api_printer_maintenance_reset` |
| 24236 | PUT | `/api/printers/maintenance/<int:task_id>` | `api_printer_maintenance_update` |
| 24275 | DELETE | `/api/printers/maintenance/<int:task_id>` | `api_printer_maintenance_delete` |
| 24293 | POST | `/api/printers/<int:pid>/hours/add` | `api_printer_add_hours` |
| 24319 | GET | `/api/printers/maintenance/due` | `api_printer_maintenance_due` |
| 24515 | POST | `/api/app/quit` | `api_quit_app` |
| 24543 | POST | `/api/app/save-cache` | `api_save_cache` |
| 24779 | POST | `/api/sos-print/gcode/analyze` | `api_sos_print_gcode_analyze` |
| 24817 | POST | `/api/ollama/sos-print/questions` | `api_ollama_sos_print_questions` |
| 24933 | POST | `/api/ollama/sos-print/next-question` | `api_ollama_sos_print_next_question` |
| 25186 | POST | `/api/ollama/sos-print` | `api_ollama_sos_print` |
| 25453 | GET | `/api/sos-print/conversations` | `api_sos_print_conversations_list` |
| 25476 | GET | `/api/sos-print/conversations/<int:conv_id>` | `api_sos_print_conversation_get` |
| 25485 | DELETE | `/api/sos-print/conversations/<int:conv_id>` | `api_sos_print_conversation_delete` |
| 25513 | GET | `/api/sos-print/conversations/photo/<path:filename>` | `api_sos_print_conversation_photo` |
| 25535 | POST | `/api/sos-print/conversations/<int:conv_id>/photo` | `api_sos_print_conversation_add_photo` |
| 25560 | POST | `/api/sos-print/conversations/<int:conv_id>/resolve` | `api_sos_print_conversation_resolve` |
| 25592 | POST | `/api/sos-print/conversations/<int:conv_id>/reopen` | `api_sos_print_conversation_reopen` |
| 25602 | POST | `/api/ollama/semantic-search` | `api_ollama_semantic_search` |
| 25930 | POST | `/api/ollama/recommend-profile` | `api_ollama_recommend_profile` |
| 26181 | POST | `/api/nesting/arrange` | `api_nesting_arrange` |
| 26284 | POST | `/api/ollama/recommend-profile-batch` | `api_ollama_recommend_profile_batch` |
| 26459 | GET | `/api/ai/restock-check` | `api_ai_restock_check` |
| 26647 | GET | `/api/eco/estimate` | `api_eco_estimate` |
| 26813 | POST | `/api/accounts/tigertag/login` | `tigertag_password_login` |
| 27022 | POST | `/api/accounts/tigertag/auto-detect-studio` | `tigertag_auto_detect_studio` |
| 27104 | GET | `/api/filament/spools` | `api_filament_spools` |
| 27238 | GET | `/api/links` | `api_links` |
| 27381 | GET | `/api/filament/buy-links` | `api_filament_buy_links` |
| 27519 | GET | `/api/reports/monthly` | `api_report_monthly` |
| 27538 | GET | `/api/reports/period` | `api_report_period` |
| 27646 | POST | `/api/reports/export` | `api_report_export` |
| 27659 | POST | `/api/reports/export-native` | `api_report_export_native` |
| 27693 | GET | `/api/filament/spool-report` | `api_spool_report` |
| 28013 | POST | `/api/model-updates/check` | `api_model_updates_check` |
| 28027 | GET | `/api/model-updates` | `api_model_updates_list` |
| 28054 | POST | `/api/model-updates/<int:item_id>/dismiss` | `api_model_updates_dismiss` |
| 28680 | GET | `/api/filament/shop-availability` | `api_filament_shop_availability` |
| 28694 | GET | `/api/filament/low-stock` | `api_filament_low_stock` |
| 28858 | GET | `/api/filament/restock` | `api_filament_restock` |
| 28927 | POST | `/api/filament/restock/flag` | `api_filament_restock_flag` |
| 28954 | POST | `/api/filament/restock/snooze` | `api_filament_restock_snooze` |
| 29053 | POST | `/api/files/pre-print-check` | `api_pre_print_check` |
| 29146 | GET | `/api/filament/compatibility` | `api_filament_compatibility` |
| 29228 | GET | `/api/filament/printable-files` | `api_filament_printable_files` |
| 29278 | GET | `/api/filament/printable-now` | `api_filament_printable_now` |
| 29351 | GET | `/api/filament/tigertag` | `api_list_tigertag_spools` |
| 29558 | POST | `/api/filament/manual/import/preview` | `api_manual_spools_import_preview` |
| 29580 | POST | `/api/filament/manual/import` | `api_manual_spools_import` |
| 29697 | GET | `/api/slicers/installed` | `api_slicers_installed` |
| 29711 | GET | `/api/slicers/discover` | `api_slicers_discover` |
| 29745 | POST | `/api/slicers/discover/decline` | `api_slicers_discover_decline` |
| 29753 | GET | `/manifest.json` | `pwa_manifest` |
| 29788 | GET | `/api/network-info` | `api_network_info` |
| 29798 | GET | `/api/ping` | `api_ping` |
| 30021 | GET | `/api/qrcode` | `api_qrcode` |
| 30091 | GET | `/api/remote-access` | `api_remote_access` |
| 30101 | POST | `/api/remote-access/toggle` | `api_remote_access_toggle` |
| 30159 | POST | `/api/remote-access/custom` | `api_remote_access_custom` |
| 30181 | POST | `/api/remote-access/disable-custom` | `api_remote_access_disable_custom` |
| 30198 | POST | `/api/remote-access/configure` | `api_remote_access_configure` |
| 30226 | POST | `/api/remote-access/disable-fixed` | `api_remote_access_disable_fixed` |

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
  1159  def _smb_register_for_path
  1184  def _smb_register_all_sources
  1197  def _smb_host_is_paused
  1201  def _smb_host_mark_down
  1214  def _machine_is_modest
  1225  def _rss_cap_bytes
  1235  def _process_rss
  1246  def _trim_memory
  1270  def _trim_memory_if_needed
  1279  def _low_memory
  1305  def _thumb_resources_line
  1322  def _machine_saturated
  1330  def _thumb_floor_workers
  1334  def _thumb_allowed_workers
  1379  def _thumb_session_note_start
  1392  def _thumb_session_note_result
  1400  def _thumb_session_maybe_finish
  1416  def get_thumb_timeout
  1429  def _wv_dialog
  1435  def _wv_save_dialog
  1452  def _webview2_runtime_version
  1523  def _find_chromium_app_browser
  1538  def _open_app_window_fallback
  1559  def _tell_window_fallback
  1582  def _start_tray_icon
  1732  def _lower_thread_priority
  1754  def _prevent_system_sleep
  1794  def _server_bind_host
  1799  def get_base_path
  1802  def get_data_path
  1817  def _detect_server_edition
  1834  def _port_is_free
  1846  def _port_held_by_stellio
  1856  def _resolve_server_port
  1881  def _local_port
  1937  def _trash_retention_seconds
  1946  def _trash_save_manifest
  1959  def _trash_load_registry
  1977  def _purge_expired_trash
  1999  def journal_log
  2022  def _journal_convert_results
  2029  def _move_file_to_trash
  2073  class _SafeConsoleHandler
  2091  def setup_logging
  2188  def _update_guard_restart
  2218  def _check_required_modules
  2284  def _modules_report_get
  2294  def _modules_report_background
  2309  def formatSize
  2320  def _setup_rar_tool
  2350  def _setup_ffmpeg_tool
  2399  def load_settings
  2409  def save_settings
  2420  def _get_startup_launch_command
  2431  def _get_startup_launch_args
  2442  def _macos_launch_agent_path
  2445  def _linux_autostart_desktop_path
  2448  def _read_startup_registry_command
  2462  def is_startup_enabled
  2470  def is_startup_minimized
  2484  def set_startup_enabled
  2568  def save_cache_on_exit
  2600  def _cleanup_expired_shares
  2612  def _cleanup_slicer_fetch_links
  2619  def _smb_kwargs_for_path
  2643  def encrypt_password
  2654  def _decrypt_v2
  2662  def decrypt_password
  2710  def _is_encrypted_format
  2713  def _is_legacy_encrypted
  2716  def decrypt_account_secret
  2724  def _safe_int
  2732  def migrate_account_passwords_to_random_iv
  2773  def upgrade_legacy_secrets_to_gcm
  2817  def migrate_printer_api_keys
  2839  def get_db
  2848  def _tags_for_paths
  2864  def init_db
  3253  def migrate_print_history
  3297  def migrate_printer_maintenance
  3330  def migrate_stellio_extras
  3447  def migrate_print_photos
  3461  def migrate_manual_filament_spools
  3493  def migrate_users_recovery_code
  3518  def stamp_schema_version
  3584  def _build_bambu_result_from_state
  3652  class BambuPersistentConnection
  3740  def _ensure_bambu_connection
  3760  def _stop_bambu_connection
  3767  def _generate_bambu_mjpeg_stream
  3832  def _generate_bambu_auto_stream
  3843  def _generate_bambu_rtsp_mjpeg_stream
  3897  def _elegoo_sdcp_discover
  3918  def _elegoo_cc2_serial_from_http
  3933  def _elegoo_cc2_deep_merge
  3941  def _elegoo_cc2_register_ok
  3948  def _elegoo_cc2_discover
  3967  def _hosted
  3977  def _safe_quote_pdf_filename
  3986  def _ensure_quote_columns
  3993  def _migrate_legacy_quote_logo
  3999  def _discover_usb_if_loaded
  4004  def _discover_bambu_ssdp
  4051  def _sdcp_is_resin
  4061  def _discover_photon
  4104  def _discover_elegoo_broadcast
  4177  def _discover_flashforge
  4216  def _get_all_lan_prefixes
  4235  def _scan_lan_for_printers
  4322  def _build_elegoo_sdcp_result
  4346  class ElegooSDCPConnection
  4483  def _ensure_elegoo_sdcp_connection
  4503  def _stop_elegoo_sdcp_connection
  4510  def _build_creality_result
  4545  class CrealityConnection
  4630  def _ensure_creality_connection
  4645  def _stop_creality_connection
  4652  def _build_flashforge_result
  4675  class FlashForgePersistentConnection
  4750  def _ensure_flashforge_connection
  4770  def _stop_flashforge_connection
  4787  def _klipper_gcode_meta
  4813  def _klipper_gcode_bounds
  4820  def _build_elegoo_cc2_result
  4848  class ElegooCC2Connection
  4991  def _ensure_elegoo_cc2_connection
  5016  def _fetch_klipper_spoolman_active_spool
  5052  def _stop_elegoo_cc2_connection
  5066  def _clean_external_url
  5082  def _printers_ext_reload
  5109  def _local_printer_reachable
  5124  def _pbase
  5135  def _pbase_is_external
  5139  def _extra_printer_port
  5147  class PrinterManager
  5633  def parse_printer_config
  5652  def is_first_launch
  5660  def hash_pw
  5665  def _scrypt_hex
  5668  def hash_pw_strong
  5672  def verify_pw_strong
  5693  def _is_legacy_hash
  5702  def generate_recovery_code
  5709  def normalize_answer
  5712  def hash_answer
  5715  def verify_answer
  5718  def login_required
  5736  def _block_source_files
  5760  def _request_is_https
  5770  class _AutoSecureSessionInterface
  5783  def _desktop_url
  5790  def _own_ip_addresses
  5815  def _browser_blocked_response
  5834  def _is_extension_origin
  5839  def _extension_cors_preflight
  5852  def _extension_cors_headers
  5860  def _desktop_only_guard
  5884  def _desktop_only_cookie
  5891  def _csrf_protect
  5936  def _is_viewer
  5939  def _viewer_sanitize
  5948  def _viewer_guard
  5988  def _gzip_big_json
  6016  def _gzip_static_files
  6056  def _set_security_headers
  6107  def api_csp_report
  6120  def _handle_payload_too_large
  6124  def _handle_internal_error
  6134  def _step_to_trimesh
  6163  def _amf_to_trimesh
  6238  def _stl_huge_limit
  6253  class ModelTooLargeError
  6257  def _stl_is_huge
  6267  def _stl_binary_count
  6284  def _stl_looks_ascii
  6289  def _stl_is_ascii
  6302  def _stl_ascii_chunks
  6346  def _stl_iter_chunks
  6365  def stl_stream_stats
  6386  def stl_cluster_decimate
  6424  def _check_mesh_fits_in_memory
  6439  def load_model_mesh
  6478  class UnsafeArchiveError
  6481  def _assert_safe_member_path
  6498  def _assert_archive_limits
  6504  def _assert_member_sizes
  6511  def safe_extract_zip
  6519  def safe_extract_tar
  6537  def safe_extract_rar
  6547  def safe_extract_7z
  6561  def is_virtual_archive_path
  6564  def split_virtual_archive_path
  6568  def read_archive_entry_bytes
  6589  def get_cache_key
  6593  def load_file_cache
  6620  def _read_cache_json_safe
  6641  def _atomic_replace
  6659  def save_file_cache
  6687  def note_deleted_paths
  6699  def drop_recently_deleted
  6719  def invalidate_cache
  6727  def _migrate_file_cache_schema
  6799  def _backfill_multiplate_tags
  6861  def _norm_source_path
  6865  def _cache_add_downloaded_file
  6929  def _invalidate_cache_after_download
  6941  def mark_download_complete_and_refresh_thumbnail
  6959  def process_generation_queue
  7164  def _get_transformed_scene_geometries
  7184  def _concatenate_filtering_outliers
  7222  def _parse_3mf_plate_object_ids
  7254  def get_3mf_plate_count
  7263  def _plate_count_memoized
  7276  def _hex_to_rgb
  7287  def _decode_paint_state
  7321  def _read_3mf_color_context
  7368  def _read_3mf_material_groups
  7386  def _export_colored_stl
  7410  def _fast_parse_mesh_block
  7473  def _resolve_3mf_plate_mesh
  7810  def load_3mf_mesh
  7952  def _build_multiplate_overview_mesh
  8017  def create_fallback_thumbnail
  8055  def _draw_fallback_cube
  8070  def _thumb_base_rgb
  8081  def _clean_preview_background
  8115  def _prusa_mono_filament_rgb
  8135  def _extract_3mf_embedded_preview
  8185  def _extract_3mf_plate_montage
  8252  def _consume_thumb_timeout
  8261  def _live_thumb_ghosts
  8268  def _render_cancelled
  8273  def _wait_for_thumb_ghosts
  8297  def _thumb_sig
  8305  def _thumb_json_load
  8314  def _thumb_json_save
  8324  def _thumb_crash_init
  8344  def _thumb_crashed_before
  8353  def _thumb_inflight_mark
  8368  def _thumb_isolate_all_default
  8383  def _thumb_ui_gate_open
  8387  def _thumb_ui_gate_open_later
  8399  def _thumb_ui_gate_wait
  8404  def _thumb_worker_cmd
  8410  def _thumb_crash_record
  8418  def _render_thumb_isolated
  8467  def generate_thumbnail_pyrender
  8547  def _thumb_tmp_path
  8557  def _thumb_tmp_dir
  8568  def _sweep_thumb_tmp
  8591  def _thumb_tmp_space_ok
  8600  def _generate_thumbnail_pyrender_impl
  8885  def _raster_zbuffer
  8956  def _generate_thumbnail_raster
  9063  def _mesh_open_edge_count
  9090  def mesh_really_needs_repair
  9109  def _analysis_hash
  9113  def _analysis_stat
  9121  def analysis_db_get
  9142  def analysis_db_put
  9162  def analyze_3d_file_stored
  9177  def analysis_background_worker
  9240  def thumb_render_migration_worker
  9351  def _record_integrity_hint
  9367  def _take_integrity_hint
  9376  def _analyze_huge_stl
  9397  def _unc_host_unavailable
  9411  def _smb_kwargs_for_any_path
  9429  def analyze_3d_file
  9498  def _flush_analysis_pending
  9522  def _queue_analysis_for_cache
  9543  def get_cached_3d_analysis
  9591  def api_analyze_file
  9675  def _ui_file
  9683  def index
  9688  def ui_script
  9693  def ui_paged_script
  9698  def ui_v113_script
  9704  def ui_planning_script
  9711  def suite_js
  9716  def ui_assistant_script
  9721  def ui_api_tokens_script
  9726  def ui_loginlog_script
  9731  def ui_trace_script
  9735  def ui_management_script
  9739  def ui_filament_tags_script
  9744  def ui_style
  9749  def ui_service_worker
  9760  def _macos_ui_lang
  9772  def _system_ui_lang
  9809  def api_first_launch
  9820  def _check_rate_limit
  9834  def _record_failed_attempt
  9839  def _client_ip
  9842  def _check_ip_rate_limit
  9855  def _record_ip_failure
  9859  def _clear_attempts
  9865  def api_register
  9921  def api_login
  9969  def api_logout
  9976  def api_me
  9986  def _first_login_guard
  9996  def api_first_login
 10020  def _first_account_id
 10025  def _is_account_owner
 10034  def api_accounts_list
 10050  def api_accounts_create
 10087  def api_guests_list
 10102  def api_guests_create
 10126  def api_guests_update
 10147  def api_guests_delete
 10163  def api_get_security_question
 10181  def api_regenerate_recovery_code
 10201  def api_reset_with_recovery
 10248  def api_app_config
 10258  def api_get_sources
 10274  def _network_up
 10298  def _smb_host_reachable
 10310  def _check_one_source_available
 10337  def api_sources_status
 10372  def _count_3d_files
 10391  def api_source_suggestions
 10443  def api_add_source
 10485  def api_add_sources_from_drop
 10556  def api_upload_dropped_files
 10636  def api_update_source
 10689  def api_delete_source
 10763  def api_get_accounts
 10781  def api_get_account
 10804  def api_get_account_key
 10828  def validate_thingiverse_account
 10915  def api_save_account
 10986  def _nexprint_save_token
 11001  def _nexprint_save_credentials
 11017  def _nexprint_load_credentials
 11035  def _nexprint_autofill_js
 11075  def _nexprint_cookie_from_window
 11093  def api_nexprint_browser_login
 11176  def api_nexprint_browser_login_status
 11204  def _host_matches
 11209  def _clean_cookie_header
 11216  def _bl_save_token
 11231  def _bl_save_credentials
 11246  def _bl_load_credentials
 11263  def _bl_autofill_js
 11316  def _bl_scan_jwt
 11326  def _bl_cookies_from_window
 11348  def api_platform_browser_login
 11455  def api_platform_browser_login_status
 11464  def api_save_printables_account
 11488  def api_delete_account
 11503  def _viewer_cache_file
 11516  def _viewer_cache_store
 11548  def _viewer_build_3mf
 11562  def api_file_mesh
 11701  def api_file_plate_count
 11736  def _unique_file_path
 11746  def _rewrite_3mf_model_settings
 11787  def _rewrite_3mf_build_items
 11807  def _rewrite_3mf_xml_parts
 11834  def _split_3mf_plate_to_3mf
 11875  def _split_3mf_plate_to_stl
 11887  class _JobCancelled
 11894  def _purge_split_jobs
 11902  def _run_split_plates
 11938  def api_split_plates
 12017  def api_split_plates_status
 12028  def api_split_plates_cancel
 12042  def _is_hidden_plate_path
 12046  def _thumb_base_path
 12051  def _has_thumb_on_disk
 12056  def _write_thumb_from_3mf_preview
 12076  def _hide_dir_on_windows
 12085  def _rescan_sources_in_background
 12106  def _expand_multiplate_3mf_for_project
 12165  def _expand_project_file_items
 12186  def api_ui_activity
 12195  def api_get_thumb
 12224  def update_cache_thumb_status
 12244  def _schedule_trailing_thumb_flush
 12256  def _run_trailing_thumb_flush
 12266  def flush_pending_thumb_updates
 12303  def pregenerate_thumbnails_on_startup
 12370  def api_thumb_failures
 12382  def api_check_thumb
 12425  def reconcile_thumbnails_with_disk
 12510  def _journal_entry_can_undo
 12525  def api_journal_list
 12555  def api_journal_undo
 12598  def api_thumb_cancel
 12624  def api_thumb_progress
 12663  def api_thumb_pause
 12674  def api_thumb_summary
 12684  def api_generate_thumb_now
 12723  def api_regen_thumb_batch
 12764  def api_analysis_run
 12772  def api_analyze_now
 12784  def api_get_tags
 12796  def api_create_tag
 12820  def api_update_tag
 12845  def api_delete_tag
 12863  def api_restore_tag
 12888  def api_assign_tags
 12916  def api_assign_tags_bulk_add
 12946  def extract_archive_to_disk
 13018  def scan_local_folder
 13081  def scan_smb_folder_recursive
 13169  def _get_or_create_tag
 13183  def _auto_tag_new_files
 13235  def _source_allowed_exts
 13252  def _filter_files_for_source
 13259  def _drop_disabled_type_files
 13281  def _do_background_scan
 13506  def _auto_scan_scheduler
 13540  def _md5_path
 13550  def _cache_listing_shared
 13576  def _read_cache_for_listing
 13590  def _fold
 13595  def _dir_of
 13607  def _listing_sort_spec
 13613  def _listing_sorted
 13627  def _file_print_columns
 13671  def api_file_print_columns
 13685  def _enrich_listing_page
 13733  def _listing_visible
 13738  def _is_bigprint_entry
 13745  def _listing_bp_paths
 13756  def _files_page_fast
 13792  def api_files_summary
 13821  def api_files_lookup
 13853  def api_get_files
 14056  def api_check_changes
 14096  def api_invalidate_cache_route
 14102  def api_scan_status
 14108  def scan_delta
 14130  def api_create_share_link
 14166  def slicer_fetch_file
 14198  def download_shared_file
 14215  def _get_or_create_local_peer_key
 14222  def _get_primary_user_id
 14230  def require_peer_key
 14245  def api_peer_handshake
 14255  def api_peer_receive_file
 14330  class _bulk_source_scope
 14343  def _get_all_source_paths
 14364  def _is_path_within_sources
 14420  def _get_source_root_paths
 14433  def _cleanup_empty_parent_dirs
 14455  def _show_open_with_dialog_windows
 14494  def api_open_file_with
 14533  def api_file_exists
 14591  def api_restore_trash_batch
 14599  def api_restore_trash_batch_core
 14672  def api_rename_file
 14741  def api_find_duplicates
 14788  def _analysis_db_get_many
 14813  def _similar_signature
 14817  def _group_similar
 14836  def _geometric_signatures_match
 14855  def api_find_similar_duplicates
 14952  def api_get_stats
 15094  def api_get_print_history
 15199  def api_delete_print_history
 15217  def api_clear_print_history
 15232  def _sync_print_success_links
 15257  def api_manual_print_history
 15357  def api_printed_files
 15381  def api_print_history_delete_by_file
 15423  def _multiplate_sent_from_parts
 15446  def api_print_history_mark_sent
 15475  def api_print_history_by_file
 15507  def api_rate_print_history
 15548  def api_set_print_history_cost
 15592  def api_get_print_photos
 15622  def api_add_print_photo
 15674  def api_get_print_photo_image
 15693  def api_update_print_photo
 15711  def api_delete_print_photo
 15732  def api_browse_folder
 15754  def api_move_file
 15848  def api_decompress_archive
 15913  def api_archive_extract_entry
 15952  def api_cleanup_archive
 15967  def get_slice_temp_dir
 15981  def _export_reoriented_mesh
 16013  def _slicer_reads_cad_natively
 16021  def _prepare_model_for_slicer
 16053  def _popen_kwargs_silent
 16059  def _slicer_search_roots
 16072  def _find_exe_by_glob
 16083  def _find_exe_in_registry
 16102  def _locate_slicer
 16108  def _macos_search_roots
 16113  def _macos_bundle_executable
 16142  def _find_app_bundle
 16155  def _locate_slicer_macos
 16350  def locate_slicer_by_id
 16376  def _detect_cura
 16414  def detect_installed_slicers
 16450  def get_cached_installed_slicers
 16457  def _parse_duration_to_seconds
 16472  def _seconds_to_result
 16489  def _extract_gcode_from_gcode3mf
 16519  def _filament_length_m_to_weight_g
 16524  def _extract_weight_time_from_gcode_text
 16561  def parse_bambu_orca_gcode3mf
 16568  def parse_slic3r_derived_gcode
 16584  def parse_cura_gcode
 16595  def parse_generic_output
 16605  def _json_profile_type
 16613  def run_silent_slice
 16745  def _slice_cache_set
 16751  def process_slice_estimate_queue
 16856  def detect_platform_from_path
 16868  def find_slicer_by_name
 16880  def _clean_scale_pct
 16888  def _slice_estimate_key
 16896  def _attached_gcode_estimate
 16915  def api_request_slice_estimate
 16951  def _get_cached_slice_estimate_seconds
 16960  def api_get_slice_estimate
 17004  def _resolve_slicer_family
 17024  def _profile_fits_family
 17033  def _normalize_hex_colour
 17040  def _assigned_spool_for_files
 17057  def _filament_profiles_with_colour
 17105  def _resolve_slicer_profile_paths
 17170  def _is_resin_printer_row
 17175  def _installed_resin_slicer_value
 17188  def _slicer_for_printer
 17215  def api_slicer_process_profiles
 17248  def api_send_to_slicer
 17446  def api_slicer_send_batch
 17553  def api_pick_folder
 17573  def api_pick_file
 17598  def api_test_connection
 17663  def _find_covering_source
 17694  def api_create_download_folder
 17856  def api_download_progress
 17871  def api_download_cancel
 17889  def printables_get_model_files
 17927  def printables_get_download_link
 17977  class NexprintError
 17983  def _nexprint_clean_token
 17993  def _nexprint_json
 18017  def _nexprint_auth_strategies
 18027  def nexprint_get_model_files
 18181  def makerworld_get_model_files
 18392  def _makerworld_save_token
 18411  def makerworld_login_step1
 18444  def makerworld_login_step2
 18473  def makerworld_disconnect
 18491  class ModelPageError
 18497  def _is_public_http_url
 18515  def model_page_get_files
 18578  def _cookie_header_to_dict
 18587  def crealitycloud_get_model_files
 18659  def snapmaker_get_model_files
 18730  def _download_model_page_platform
 18836  def _makerworld_token_for_user
 18848  def _makerworld_url_parts
 18863  def _dl_tag
 18871  def _dl_select
 18876  def _dl_target_dir
 18898  def _dl_existing_names
 18906  def _dl_file_name
 18910  def _dl_choices
 18934  def _thingiverse_list_files
 18954  def _dl_account_secret
 18966  def _dl_listing
 18999  def _normalize_download_url
 19009  def api_download_preview
 19054  def api_download_file
 19755  def _ensure_download_folder_registered
 19790  def save_download_history
 19806  def api_get_download_history
 19825  def api_clear_download_history
 19841  def api_get_file_data
 19874  def _follow_model_notes
 19897  def api_model_notes_get
 19912  def api_model_notes_put
 19937  def api_get_favorites
 19957  def api_toggle_favorite
 19995  def api_get_print_queue
 20013  def api_add_to_print_queue
 20048  def api_remove_from_print_queue
 20071  def api_reorder_print_queue
 20095  def api_presence_heartbeat
 20121  def api_presence_active
 20141  def _notif_kind
 20149  def api_get_notifications
 20177  def _register_toast_identity
 20195  def _send_windows_toast
 20220  def _toast_worker
 20230  def _send_native_notification
 20246  def _send_native_notification_now
 20275  def _server_t
 20290  def _webhook_emit
 20311  def _webhook_active
 20322  def _push_notify_async
 20329  def _push_wanted
 20343  def _normalize_dedup_key
 20348  def _dedupe_notifications_once
 20377  def api_create_notification
 20419  def api_mark_notification_read
 20439  def _notif_category
 20461  def _notif_source
 20485  def api_notifications_all
 20518  def api_notifications_clear_read
 20530  def api_mark_all_notifications_read
 20549  def api_delete_notification
 20566  def _project_effective_status
 20578  def api_get_projects
 20620  def api_create_project
 20653  def api_get_project
 20699  def api_update_project
 20730  def api_delete_project
 20766  def api_restore_project
 20799  def api_add_project_files
 20833  def api_update_project_file
 20906  def _acct_redact
 20915  def _acct_log
 20921  def _acct_json_shape
 20929  def _acct_probe
 20961  def _acct_extract_list
 20979  def _acct_deep_items
 21001  def _acct_ts
 21006  def _acct_first
 21014  def _acct_norm_thingiverse
 21032  def _acct_norm_makerworld
 21059  def _acct_norm_generic
 21110  def _acct_token_for
 21131  def _acct_run_candidates
 21169  def _acct_cands
 21217  def _load_mesh_for_conversion
 21315  def _feedback_repo
 21319  def _feedback_relay
 21325  def _feedback_load
 21337  def _feedback_save
 21344  def _feedback_status
 21357  def _feedback_public
 21371  def _gh_headers
 21379  def _feedback_refresh
 21413  def _feedback_find
 21419  def api_feedback_config
 21430  def api_system_modules
 21459  def _redact_secrets
 21473  def _get_ram_info
 21499  def _printers_tech_summary
 21522  def _collect_diagnostic_info
 21606  def build_diagnostic_zip_bytes
 21622  def _log_tail_counts
 21645  def _collect_health_info
 21717  def api_diagnostic_health
 21729  def api_export_logs
 21741  def api_export_logs_native
 21774  def api_logs_tail
 21814  def api_debug_session_status
 21820  def api_debug_session_enable
 21833  def api_get_settings
 21868  def api_undo_settings
 21882  def api_save_settings
 22002  def load_changelog
 22022  def api_get_suggestions
 22083  def api_onboarding_status
 22117  def api_onboarding_dismiss
 22130  def api_changelog_latest
 22156  def api_changelog_recent
 22177  def api_changelog_seen
 22191  def _fetch_expected_sha256
 22222  def _extract_release_notes_for_lang
 22242  def get_current_app_language
 22250  def get_current_version
 22256  def _release_age_minutes
 22265  def check_for_updates
 22356  def _find_real_content_dir
 22368  def _ps_quote
 22372  def _build_windows_relay_batch
 22434  def _unix_guard_prepare
 22446  def _sh_quote
 22450  def _unix_guard_check_block
 22480  def _version_from_name
 22485  def install_update
 22790  def _update_private_dir
 22800  def _update_url_allowed
 22808  def _update_forbidden
 22822  def _update_file_sha256
 22830  def download_update
 22889  def _check_for_updates_cached
 22904  def api_check_update
 22928  def api_get_version
 22937  def api_download_update
 22965  def api_install_update
 22994  def api_update_last_failure
 23003  def api_update_last_failure_dismiss
 23010  def api_get_printers
 23031  def _extract_bed_config
 23050  def api_add_printer
 23112  def api_discover_printers
 23155  def _klipper_fetch_job_thumbnail
 23175  def api_printer_job_thumb
 23203  def api_printer_status
 23258  def api_printer_upload
 23289  def api_printer_set_brand
 23313  def api_printer_set_power
 23342  def api_printer_camera_stream
 23387  def api_edit_printer
 23474  def api_delete_printer
 23497  def _bambuddy_base
 23511  def _bambuddy_get
 23518  def _bambuddy_clean_config
 23535  def _bambuddy_printer_id
 23542  def _bambuddy_status
 23596  def api_bambuddy_printers
 23629  def api_printer_camera_bambuddy
 23661  def _resolve_printer_camera
 23815  def _ensure_v086_tables
 23858  def _printer_status_cached
 23876  def _extract_jpeg
 23885  def _grab_mjpeg_frame
 23908  def _timelapse_grab_frame
 23978  def _compute_quality_drift
 24032  def api_printer_camera
 24049  def _fetch_moonraker_total_print_hours
 24063  def _serialize_maintenance_task
 24100  def api_printer_maintenance_list
 24157  def api_printer_maintenance_create
 24196  def api_printer_maintenance_reset
 24236  def api_printer_maintenance_update
 24275  def api_printer_maintenance_delete
 24293  def api_printer_add_hours
 24319  def api_printer_maintenance_due
 24368  def _ensure_workshop_tables
 24411  def _least_loaded_printer
 24425  def _num
 24450  def _cleanup_before_exit
 24478  def _desktop_relaunch_command
 24495  def _spawn_delayed_relaunch
 24515  def api_quit_app
 24543  def api_save_cache
 24589  def _visual_ollama_opts
 24594  def _visual_local_check
 24599  def _material_ref_block
 24604  def _autofill_actual_print_time
 24642  def _sosprint_status_with_timeout
 24656  def _sosprint_printer_env_block
 24779  def api_sos_print_gcode_analyze
 24817  def api_ollama_sos_print_questions
 24933  def api_ollama_sos_print_next_question
 25156  def _prepare_sosprint_photo_b64
 25168  def _save_sosprint_conversation_photo
 25186  def api_ollama_sos_print
 25414  def _sosprint_serialize_conversation
 25453  def api_sos_print_conversations_list
 25476  def api_sos_print_conversation_get
 25485  def api_sos_print_conversation_delete
 25513  def api_sos_print_conversation_photo
 25535  def api_sos_print_conversation_add_photo
 25560  def api_sos_print_conversation_resolve
 25592  def api_sos_print_conversation_reopen
 25602  def api_ollama_semantic_search
 25722  def _analyze_mesh_for_recommendation
 25756  def _get_profile_success_stats
 25798  def _build_slim_profiles_with_history
 25810  def _resolve_recommended_profile_id
 25820  def _profile_matches_printer
 25826  def _filter_profiles_by_selection
 25838  def _find_selected_filament_profile
 25849  def _build_filament_context_note
 25867  def _format_duration_fr
 25873  def _estimate_print_seconds
 25911  def _build_process_filament_note
 25930  def api_ollama_recommend_profile
 26051  def _pack_footprints_shelf
 26086  def _pack_footprints
 26114  def _get_polygon_footprint
 26123  def _pack_polygons
 26181  def api_nesting_arrange
 26284  def api_ollama_recommend_profile_batch
 26374  def _get_spoolman_slots
 26379  def _slot_usable_g
 26388  def _slot_needs_spool_change
 26394  def _get_spool_remaining_g
 26418  def _check_restock_for_files
 26459  def api_ai_restock_check
 26471  def _get_required_weight_for_file
 26507  def _compute_estimated_cost
 26584  def _get_material_for_file
 26605  def _compute_eco_estimate
 26647  def api_eco_estimate
 26658  def _get_bambu_ams_slots
 26697  def _get_manual_filament_slots
 26757  def _tigertag_lookup_email
 26799  def _tigertag_login_throttled
 26813  def tigertag_password_login
 26879  def _tigertag_server_extra_roots
 26903  def _tigertag_studio_platform_bases
 26913  def _tigertag_studio_candidate_roots
 26941  def _tigertag_studio_scan_tokens
 27022  def tigertag_auto_detect_studio
 27104  def api_filament_spools
 27163  def _shop_site_key
 27175  def _load_ofd_shops
 27189  def _merge_ofd_shops
 27213  def load_useful_links
 27217  def _load_useful_links_base
 27238  def api_links
 27257  def _low_stock_thresholds
 27271  def _is_low_stock
 27280  def _spool_search_query
 27291  def _brand_key
 27296  def _shop_brand_aliases
 27313  def _shop_matches_brand
 27331  def _brand_shop_query
 27346  def _spool_buy_info
 27381  def api_filament_buy_links
 27422  def _prev_month
 27430  def _report_period_bounds
 27448  def _monthly_report_data
 27456  def _report_data_range
 27519  def api_report_monthly
 27538  def api_report_period
 27564  def build_report_pdf_bytes
 27646  def api_report_export
 27659  def api_report_export_native
 27693  def api_spool_report
 27750  def _model_ref_from_url
 27765  def _parse_remote_dt
 27782  def _fingerprint
 27787  def _printables_fetch_state
 27821  def _makerworld_fetch_state
 27846  def _thingiverse_fetch_state
 27866  def _insert_notification_once
 27882  def _model_updates_collect
 27902  def _thingiverse_token_for
 27916  def _check_one_model_update
 27982  def _model_updates_run
 28013  def api_model_updates_check
 28027  def api_model_updates_list
 28054  def api_model_updates_dismiss
 28075  def _append_stock_aware_warnings
 28156  def _filament_info_for_file
 28221  def _shop_norm
 28226  def _shop_tokens
 28230  def _hex_to_color_group
 28262  def _build_spool_spec
 28291  def _eval_product
 28312  def _shop_http_get
 28323  def _shop_platform
 28337  def _shop_origin
 28343  def _shop_base
 28353  def _price_str
 28361  def _shop_search_shopify
 28394  def _html_text
 28399  def _prestashop_parse_html
 28421  def _page_availability
 28433  def _shop_search_prestashop
 28481  def _shop_search_woocommerce
 28506  def _check_shop
 28538  def load_filament_shops
 28551  def _search_spool_in_shops
 28680  def api_filament_shop_availability
 28694  def api_filament_low_stock
 28754  def _restock_threshold_g
 28762  def _restock_key
 28766  def _restock_collect_spools
 28811  def _restock_forecast_days
 28819  def _forecast_daily_use
 28858  def api_filament_restock
 28927  def api_filament_restock_flag
 28954  def api_filament_restock_snooze
 28981  def _bed_fit
 28999  def _append_bed_fit_warnings
 29053  def api_pre_print_check
 29146  def api_filament_compatibility
 29216  def _slot_matches_material
 29228  def api_filament_printable_files
 29278  def api_filament_printable_now
 29351  def api_list_tigertag_spools
 29399  def _spool_import_norm
 29405  def _spool_import_color_hex
 29430  def _spool_import_read_table
 29468  def _spool_import_to_float
 29481  def _spool_import_cell_text
 29491  def _spool_import_parse
 29558  def api_manual_spools_import_preview
 29580  def api_manual_spools_import
 29623  def _consume_filament_slot
 29646  def get_local_ip
 29697  def api_slicers_installed
 29711  def api_slicers_discover
 29745  def api_slicers_discover_decline
 29753  def pwa_manifest
 29788  def api_network_info
 29798  def api_ping
 29826  def get_remote_state
 29831  def _set_remote_state
 29836  def _get_cloudflared_path
 29869  def start_remote_access
 29972  def restart_remote_access
 29978  def _kill_orphan_cloudflared
 30001  def stop_remote_access
 30021  def api_qrcode
 30091  def api_remote_access
 30101  def api_remote_access_toggle
 30123  def _remote_start_kwargs
 30131  def _normalize_custom_remote_url
 30159  def api_remote_access_custom
 30181  def api_remote_access_disable_custom
 30198  def api_remote_access_configure
 30226  def api_remote_access_disable_fixed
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
| `modules/auto_organize.py` | 454 | Stellio — règles d'auto-organisation de la bibliothèque (1.1.7). | `/api/organize/rules`, `/api/organize/rules`, `/api/organize/rules/<int:rid>`, `/api/organize/preview` … (+3) |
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
| `modules/model_lighten.py` | 145 | Stellio — version allégée d'un STL volumineux (1.1.7). | `/api/files/lighten` |
| `modules/model_versions.py` | 338 | Stellio — versions d'un modèle (v1.1.3) | `/api/versions`, `/api/versions/save`, `/api/versions/restore`, `/api/versions/delete` … (+2) |
| `modules/open_filament_db.py` | 446 | Stellio — catalogue Open Filament Database (OFD) | `/api/ofd/status`, `/api/ofd/refresh`, `/api/ofd/import-file`, `/api/ofd/search` … (+4) |
| `modules/openprinttag.py` | 817 | Stellio — OpenPrintTag (étiquettes NFC de bobines, standard ouvert de Prusa Research, licence MIT) | `/api/openprinttag/decode`, `/api/openprinttag/import`, `/api/openprinttag/export/<int:spool_id>`, `/api/openprinttag/aux` |
| `modules/part_dossier.py` | 143 | Stellio — fiche pièce (1.1.7) : tout ce que Stellio sait d'un modèle, sur une seule page. | `/api/part-dossier` |
| `modules/plugin_host.py` | 503 | Stellio — plugins intégrés (1.1.7). | — |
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
| `interface/index.html` | 6020 |
| `interface/loginlog.js` | 38 |
| `interface/management.js` | 371 |
| `interface/paged.js` | 217 |
| `interface/planning.js` | 248 |
| `interface/script.js` | 30116 |
| `interface/style.css` | 11501 |
| `interface/suite.js` | 1566 |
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
  4731  modal-tag-manager
  4781  modal-bulk-tag
  4811  modal-download
  5022  modal-add-remote-instance
  5057  modal-add-printer
  5334  modal-already-printed
  5367  modal-file-actions
  5488  modal-file-metadata
  5498  modal-print-photos
  5530  modal-photo-source
  5553  modal-share-file
  5590  modal-move-file
  5619  modal-delete-file
  5637  modal-rename-file
  5659  modal-split-plates
  5697  modal-duplicates
  5732  modal-qrcode-remote
  5785  modal-qrcode-apk
  5831  modal-whats-new
  5862  modal-bulk-rename
  5933  modal-repair-diff
  5998  modal-bp-picker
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
  6915  checkSpoolmanAutoDiscovery
  6947  checkSlicerDefaultDiscovery
  6957  showSlicerDefaultPopup
  7033  checkAccountsStatusOnStartup
  7068  startAutoFileMonitor
  7107  escapeHtml
  7113  escapeJs
  7123  formatSize
  7129  openLinksModal
  7166  openModal
  7172  loadSourceSuggestions
  7219  closeModal
  7227  pickPhoto
  7264  loadFileMetadata
  7275  addSource
  7294  loadRemoteInstances
  7311  discoverRemoteInstances
  7343  addDiscoveredRemoteInstance
  7351  _renderRemoteInstances
  7375  copyLocalPeerKey
  7384  openAddRemoteInstanceModal
  7429  pingRemoteInstance
  7446  deleteRemoteInstance
  7458  sendFileToRemoteInstance
  7476  _openSendToInstancePicker
  7508  _doSendToRemoteInstance
  7512  _sendToRemoteInstanceNow
  7528  _openRemoteFolderPicker
  7618  loadSources
  7630  renderSources
  7641  window.openSourceTypes
  7655  window.toggleAllSourceTypes
  7660  window.saveSourceTypes
  7685  window.editSourceName
  7696  showConfirmModal
  7709  deleteSource
  7740  _kickFileAnalysis
  7751  loadFiles
  7827  warnUnavailableSources
  7834  pollScanProgress
  7908  updateScanBadge
  7926  showScanBadge
  7946  hideScanBadge
  7958  updateFooterCounts
  7983  _detailSortFn
  8003  _folderFilesSort
  8008  _headerSortValue
  8012  refreshFilePrintColumns
  8035  _detailDate
  8040  _detailDuration
  8057  buildDetailsHeader
  8086  applySorting
  8122  _applyThumbPausedUI
  8136  toggleThumbPause
  8147  startThumbProgressMonitor
  8219  _applySourceMap
  8229  _markNetworkSourcesDown
  8235  loadSourceStatus
  8257  _sourceStateHtml
  8261  _refreshSourceBadges
  8271  _loadDashboardSources
  8279  _renderDashboardSources
  8325  _fileInfoFetchMeta
  8345  _fileInfoLoadCostSettings
  8366  window.openFileInfoModal
  8673  renderFileCard
  8766  window.toggleSelectionMode
  8781  window.toggleFileSelection
  8803  window.selectAllFiles
  8809  updateSelectionCount
  8815  _stockConfirmMessage
  8819  _batchSpoolStep
  8889  _slicerBatchPost
  8903  window.sendSelectedToSlicer
  8930  window.deleteSelectedFiles
  8973  _pollRegeneratedThumbs
  9017  window.regenSelectedThumbnails
  9050  buildLibraryEmptyStateHTML
  9080  _libFolderCollapsed
  9081  _libFolderSave
  9101  renderFiles
  9161  buildFolderBlock
  9185  armMoreSentinel
  9212  renderChunk
  9252  window._libRenderEnsure
  9268  startPendingThumbPolling
  9314  startThumbnailGeneration
  9320  processBatch
  9361  updateFileThumbnail
  9385  startThumbAutoRefresh
  9421  startThumbFailureMonitor
  9442  showThumbSummaryModal
  9495  loadTags
  9506  renderTagFilters
  9517  updateSidebarCounts
  9531  openTagModal
  9534  openTagManagerModal
  9593  createGlobalTag
  9624  applyTagsToFile
  9653  openBulkTagModal
  9670  openBulkRenameModal
  9689  _toggleBulkRenameFields
  9695  _computeBulkRenameName
  9723  window.updateBulkRenamePreview
  9745  window.applyBulkRename
  9791  applyTagsToSelection
  9821  window.deleteTag
  9849  window.editTag
  9874  updateThingiverseFooterStatus
  9881  _fillDownloadSources
  9897  loadDownloadSources
  9920  openDownloadModal
  9933  chooseDownloadFiles
  9975  handleDownload
 10003  startDownload
 10054  createDownloadToast
 10067  updateDownloadToast
 10084  removeDownloadToast
 10094  reorganizeDownloadToasts
 10105  cancelDownload
 10118  window.openCreateFolderModal
 10259  window.browseDownloadLocation
 10273  _filterByAdvancedFilters
 10291  applyFilters
 10311  toggleAstuceSubmenu
 10324  openFiltersModal
 10344  applyFiltersFromModal
 10382  resetFilters
 10424  renderSmartCollections
 10440  window.toggleSmartCollection
 10447  _loadSavedFilters
 10455  _persistSavedFilters
 10459  renderSavedFiltersList
 10476  window.saveCurrentFilterSet
 10498  window.applySavedFilterSet
 10521  window.deleteSavedFilterSet
 10527  renderFilterTagsModal
 10548  openFileWith
 10574  _fillPrinterSlicerSelect
 10587  _slicerLabelFor
 10592  _refreshSlicerPrinterHint
 10614  sendToSlicer
 10633  _loadSlicerQuickEstimate
 10674  _runPrePrintCheck
 10698  _loadProcessProfileSelect
 10736  _spoolDotHex
 10740  _spoolDotGradient
 10747  _spoolDotStyle
 10754  _slicerSpoolRefresh
 10780  _slicerSpoolRenderOptions
 10789  window.filterSlicerSpools
 10792  _loadSlicerSpoolBox
 10825  window.onSlicerSpoolChange
 10852  recenterViewerCamera
 10861  disposeViewer3D
 10921  _sourceUnavailableReason
 10939  showSourceUnavailablePopup
 10962  open3DViewer
 10979  sendViewerFileToSlicer
 10987  updatePlateNavUI
 11004  goToPlate
 11012  close3DViewer
 11037  makeAxisLabelSprite
 11059  buildAxisGizmo
 11083  _getViewerOrientationMatrix
 11095  setViewerOrientation
 11125  computeOverhangVertexColors
 11168  _scoreMeshOrientation
 11218  computeOrientationSuggestions
 11250  suggestBestOrientation
 11287  _explainOrientationSuggestion
 11313  _applySuggestedOrientation
 11324  toggleOverhangView
 11336  _viewerLiftRGB
 11343  _viewerLiftColorArray
 11354  _syncViewerColorAttr
 11362  _createViewerRenderer
 11382  load3DModel
 11559  loadSlicerSettings
 11600  _profileTypeMeta
 11608  loadSlicerProfiles
 11623  showSlicerAutoImportPopup
 11669  filterSlicerProfiles
 11674  filterSlicerProfilesByType
 11679  _populatePrinterSelects
 11705  _populateMaterialSelects
 11740  renderSlicerProfiles
 11813  reassignSlicerProfilePrinter
 11827  confirmSlicerProfileMatch
 11831  reassignSlicerProfileType
 11846  importSlicerProfiles
 11871  _confirmSlicerImportWithoutPrinters
 11884  window.openSlicerProfileFilePicker
 11892  window.openSlicerImportAssignModal
 11916  confirmSlicerImportAssign
 11966  autoDetectSlicerProfiles
 11995  importSlicerProfileJson
 12023  saveSlicerProfilesWatchDir
 12057  refreshSlicerProfiles
 12081  deleteSlicerProfile
 12100  _t3
 12108  requestProfileRecommendation
 12146  _fmtDurationSec
 12154  renderProfileSuggestions
 12193  _useSuggestedProfile
 12212  _refineSuggestionTime
 12247  renderProfileRecommendation
 12277  openNestingModal
 12290  runNesting
 12323  renderNestingPreview
 12359  requestBatchProfileRecommendation
 12398  sendNestedPlateToSlicer
 12405  _hexToRgb
 12409  _shadeColor
 12416  applyCustomAccent
 12423  clearCustomAccent
 12429  _getPaletteId
 12434  _getCustomColors
 12442  _saveCustomColors
 12448  applyCustomColors
 12453  _syncThemeColorMeta
 12459  applyPalette
 12466  _rgb2hsl
 12477  _hsl2hex
 12483  _paletteFromPixels
 12508  _buildPalette
 12526  _getMatchedPalette
 12533  _isMatchedActive
 12538  _applyMatchedPalette
 12545  _syncMatchedCard
 12556  _matchColorsToBackground
 12579  _cssColorToHex
 12589  _currentBgUrl
 12595  _getBgOpts
 12603  _bgFocusX
 12613  applyBackgroundImage
 12636  _downscaleImageToDataUrl
 12652  setBackgroundImageFromFile
 12666  resetBackgroundImage
 12670  removeBackgroundImage
 12675  refreshBackgroundControls
 12687  _wireBackgroundControls
 12712  buildThemeEditor
 12836  refreshThemeEditor
 12854  applyTheme
 12864  applyFabricant
 12867  initSettings
 12951  _accordIsPopup
 12954  _accordPopupKey
 12955  _accordClosePopup
 12965  _accordOpenPopup
 12978  toggleAccord
 13005  normalizeSpoolmanUrl
 13020  saveSpoolmanUrl
 13046  loadSpoolmanSettings
 13070  deleteSpoolmanUrl
 13094  loadOllamaSettings
 13122  applyAiEnabledUI
 13152  applyOrientationSuggestAiState
 13161  applyProfileRecommendAiState
 13173  applySosprintAiState
 13186  toggleAiEnabled
 13205  applyAutoScanUI
 13213  toggleAutoScanEnabled
 13232  saveAutoScanInterval
 13255  loadAutoScanSettings
 13269  loadThumbColorSetting
 13280  loadThumbPerfSetting
 13290  window.applyThumbPerf
 13303  _syncSplashTheme
 13321  _thumbIsManual
 13322  _syncThumbColorControls
 13330  window.setThumbManual
 13342  _followThumbColor
 13354  resetThumbColor
 13361  applyThumbColor
 13394  loadManualInventorySettings
 13406  toggleManualInventoryEnabled
 13432  applyLaunchAtStartupUI
 13441  toggleLaunchAtStartup
 13467  toggleLaunchMinimized
 13489  loadStartupSettings
 13519  formatCost
 13525  applyCurrencySymbols
 13531  _sourceLabelFor
 13538  renderSpoolsList
 13569  loadCostSpoolsFromInventory
 13603  updateSpoolPrice
 13610  setDefaultSpool
 13617  applyCommercialFlag
 13630  window.onCommercialToggle
 13640  onSettingsPrinterPowerSelectChange
 13650  loadPrintCostSettings
 13686  savePrintCostSettings
 13752  _renderQuoteLogoPreview
 13775  _fillQuoteSettingsForm
 13791  onQuoteLogoSelected
 13820  removeQuoteLogo
 13826  window.fillQuoteTermsDefault
 13828  saveQuoteSettings
 13869  toggleOllamaGuide
 13876  copyOllamaCmd
 13887  copyOllamaGuideCmd
 13893  ollamaErrorMessage
 13907  _aiProviderInfo
 13911  loadAiProviderSettings
 13922  refreshAiProviderUI
 13954  onAiProviderChange
 13984  saveAiProviderKey
 14005  deleteAiProviderKey
 14019  saveAiProviderModel
 14032  _aiCloudStatus
 14042  listAiProviderModels
 14062  testAiProvider
 14086  testOllamaConnection
 14136  recommendOllamaModel
 14202  saveOllamaSettings
 14218  ollamaAutoTag
 14279  ollamaAddSuggestedTag
 14324  mergeSosprintHypotheses
 14334  getSosprintFormValues
 14345  _sosprintSettingsMode
 14350  _sosprintProfileState
 14354  updateSosprintSettingsVisibility
 14368  getSosprintPrintSettings
 14393  renderSosprintGcode
 14416  clearSosprintGcode
 14423  setSosprintGcode
 14428  analyzeSosprintGcode
 14468  loadSosprintProfiles
 14492  onSosprintProfileChange
 14508  onSosprintProfileStateChange
 14512  setSosprintPrintSettings
 14544  setSosprintPhoto
 14570  clearSosprintPhoto
 14642  runSosprintDiagnosis
 14787  renderSosprintSuspects
 14816  renderSosprintQuestionStep
 14844  resetSosprintInvestigation
 14854  resetSosprintResolveBox
 14980  loadSosprintHistory
 15029  resumeSosprintConversation
 15094  deleteSosprintConversation
 15298  getSpoolmanUrl
 15309  loadSpoolmanPage
 15377  loadSpoolmanServer
 15413  loadManualSpoolInventory
 15447  _manualSpoolFilterValue
 15455  _manualSpoolFilterState
 15464  _populateManualSpoolFilterOptions
 15484  _applyManualSpoolFiltersAndSort
 15508  _bindManualSpoolFilterListeners
 15534  renderManualSpoolGrid
 15542  _renderManualSpoolCards
 15636  openSpoolInventoryModal
 15719  saveSpoolInventoryEntry
 15754  openSpoolImportModal
 15787  previewSpoolImport
 15823  confirmSpoolImport
 15845  toggleArchiveManualSpool
 15858  deleteManualSpoolFromInventory
 15875  _tf
 15881  applyRoleUI
 15901  _extrasGetPrinters
 15910  _extrasPrinterOptions
 15915  _extrasNumInput
 15919  _initSpoolDetailExtras
 15935  _extrasFmtDate
 15939  _loadSpoolDrying
 15950  _dryPost
 15964  _renderSpoolDrying
 16037  _calibSummary
 16049  _loadSpoolCalib
 16062  _renderSpoolCalib
 16122  _loadSlicerCalibBox
 16151  _partCatLabel
 16156  openPartsModal
 16186  loadParts
 16234  _partsShowForm
 16269  _maintenancePartOptions
 16278  _maintenancePartOptionsHtml
 16284  _refreshMaintenancePartSelect
 16290  _handleMaintenanceResetPart
 16300  checkPartsLowAlerts
 16314  checkDryingDueAlerts
 16329  checkStellioExtrasAlerts
 16336  loadGuests
 16374  loadAccounts
 16390  createAccount
 16415  createGuest
 16433  _prePrintWarningHtml
 16458  _pushShowProviderFields
 16463  loadPushSettings
 16478  _collectPushSettings
 16488  savePushSettings
 16496  testPush
 16506  _collectMqttSettings
 16522  loadMqttSettings
 16542  refreshMqttStatus
 16554  saveMqttSettings
 16562  testMqtt
 16580  _reportFmtGrams
 16581  _reportFmtHours
 16582  _reportDelta
 16594  _reportTitle
 16598  _reportLoadFreq
 16601  _reportSaveFreq
 16603  _reportIso
 16604  _reportParseIso
 16606  _reportModel
 16632  _reportPeriodLabel
 16648  openMonthlyReport
 16698  _reportShift
 16710  loadReport
 16747  exportReportCsv
 16760  exportReport
 16798  _loadSpoolReport
 16834  loadModelUpdates
 16854  _renderModelUpdates
 16906  autoCheckModelUpdates
 16922  _detailFromSpoolman
 16947  _detailFromManual
 16966  _detailFromTigerTag
 16988  _typicalTempsFor
 16993  showSpoolDetailPopup
 17103  renderSpoolmanGrid
 17156  updateAccountBadge
 17172  showAccountKeyConfigured
 17178  showAccountKeyInput
 17199  saveAccountKey
 17224  nexprintBrowserLogin
 17270  platformBrowserLogin
 17320  makerWorldStep1
 17350  makerWorldStep2
 17372  makerWorldReset
 17382  makerWorldShowLogin
 17390  makerWorldOnConnected
 17407  makerWorldDisconnect
 17423  tigerTagAutoDetectStudio
 17449  tigerTagPasswordLogin
 17478  loadTigerTagStudioDir
 17487  saveTigerTagStudioDir
 17518  tigerTagOnConnected
 17530  tigerTagShowLogin
 17538  tigerTagDisconnect
 17555  loadTigerTagSpools
 17574  startTigerTagAutoRefresh
 17589  _materialRank
 17604  _materialSections
 17626  _observeMaterialGrid
 17637  _fitMaterialBodies
 17671  _spoolGroupKey
 17675  _spoolGroupBadge
 17683  _openSpoolGroupPopup
 17709  _deleteSpoolFromGroup
 17725  renderTigerTagGrid
 17776  loadAccountBadges
 17823  setupNavDragAndDrop
 17860  getNavOrderFromList
 17863  applyNavOrderToSidebar
 17871  applyNavOrderToList
 17879  onNavOrderChanged
 17893  loadNavOrder
 17916  setupEventListeners
 17977  loadSecurityQuestionFor
 18058  showRecoveryCodeModal
 18118  updateHeaderVisibilityForPage
 18155  resetGlobalSearch
 18220  openMobileSidebar
 18225  closeMobileSidebar
 18230  toggleMobileSidebar
 18260  setPluginUpdatesBadge
 18274  refreshPluginUpdatesBadge
 18291  _pluginsSeenGet
 18294  setPluginNewBadge
 18302  _pluginsCheckNew
 18308  markPluginsSeen
 18324  applyLibraryView
 18384  _uploadDroppedFiles
 18421  window.__stellioHandleDroppedPaths
 18575  handleFilePicker
 18610  rebuildFilteredFiles
 18641  _photoErr
 18652  _photoResize
 18660  _photoRefreshIndex
 18682  window._photoIndexCtl
 18687  window.openPhotoSearch
 18748  cancelSemanticSearch
 18770  isSemanticQuery
 18778  setSearchMode
 18803  runSemanticSearch
 18880  handleSearchInput
 18929  clearSearchInput
 18941  getRecentSearches
 18949  saveRecentSearch
 18958  removeRecentSearch
 18963  clearRecentSearches
 18967  renderRecentSearchesDropdown
 19005  setupRecentSearches
 19034  openMobileSearch
 19039  closeMobileSearch
 19047  toggleNavItem
 19138  _openInPcSlicer
 19160  _confirmSendToSlicer
 19321  window.selectFolderFiles
 19338  updateFolderSelectionBar
 19359  window.sendFolderSelectionToSlicer
 19369  window.clearFolderSelection
 19380  window.testFolderFiles
 19381  window.testBatchSend
 19382  window.testBatchPreview
 19400  loadRepairFiles
 19421  _repairCountLabel
 19425  updateRepairHero
 19442  renderRepairFiles
 19460  scanUnanalyzedFiles
 19510  updateRepairBadge
 19518  showRepairDiff
 19563  window.repairFile
 19608  window.repairAndRegenThumb
 19657  loadConverterFiles
 19672  getConverterFilteredList
 19687  renderConverterFiles
 19719  window.toggleConverterFileSelection
 19727  updateConverterActionState
 19749  window.convertSingleFile
 20132  checkPrinterCompatibility
 20168  displayCompatibilityIndicator
 20218  window.addPrinter
 20313  window.loadBambuddyPrinters
 20334  window.editPrinter
 20402  window.loadStats
 20521  _getRatingReasonLabels
 20533  _renderHistoryCostBadge
 20547  toggleCostEditor
 20570  saveHistoryCost
 20606  _renderHistoryRatingBlock
 20629  _resetHistoryRating
 20644  toggleFailureReasonPicker
 20658  _onFailureReasonChange
 20671  confirmFailureRating
 20681  rateHistoryEntry
 20703  _populateHistoryPlatformFilter
 20716  window.applyHistoryFilters
 20720  window.resetHistoryFilters
 20732  _historyFilterParams
 20745  _historyWeekLabel
 20756  _renderHistoryPager
 20769  window.historyGoToWeek
 20775  window.loadHistory
 20890  _refreshHistoryDay
 20899  _historyTraceChip
 20907  _historyTraceButton
 20915  window.toggleHistoryDay
 20923  _checkHistoryFileExists
 20933  window.viewHistoryFile
 20941  window.reprintHistoryFile
 20950  loadDownloadHistory
 20996  _blinkFileCard
 21016  _resolveLibraryPath
 21026  window.goToFileInLibrary
 21094  window.clearDownloadHistory
 21106  window.deleteHistoryEntry
 21120  window.clearAllHistory
 21137  loadPrinters
 21148  formatDuration
 21158  renderPrinters
 21212  _setupPrinterCardCameras
 21230  _startPrinterCardCamera
 21247  _stopPrinterCardCamera
 21260  _isResin
 21261  _printerOfflineLogoHtml
 21267  _setPrinterCardOffline
 21288  stopAllPrinterCardCameras
 21294  _costElecLabel
 21296  getPrinterIcon
 21304  _renderSpoolChips
 21331  _miniWidgetSuppressed
 21335  _applyMiniWidgetVisibility
 21347  _updateMiniPrinterWidget
 21374  window.dismissMiniPrinterWidget
 21380  window._openMiniWidgetTarget
 21390  _normalizePrintJobName
 21400  _findLibraryFileForPrintJob
 21415  _printJobThumbError
 21421  _updatePrinterCardJob
 21452  initAccountCardsCollapsible
 21481  refreshAllPrinters
 21568  _checkMaintenanceBadge
 21591  openMaintenanceModal
 21740  renderMaintenanceBrandRecommendations
 21763  onMaintenanceBrandChange
 21779  quickAddRecommendedTask
 21796  loadMaintenanceTasks
 21824  renderMaintenanceTasks
 21867  toggleEditMaintenanceTask
 21891  saveMaintenanceTaskEdit
 21915  addMaintenanceTask
 21939  resetMaintenanceTask
 21953  deleteMaintenanceTask
 21967  addManualHours
 21989  startMaintenanceDueChecker
 21995  checkMaintenanceDueGlobal
 22012  showMaintenanceAlertPopup
 22036  checkLowStockOnStartup
 22048  showLowStockToast
 22084  showLowStockListPopup
 22118  _openShopUrl
 22122  showLowStockShopPopup
 22260  openPrinterMonitor
 22284  initMonitorUI
 22346  fetchAndUpdateMonitor
 22353  updateMonitorUI
 22428  _formatPrinterFinishedAt
 22441  loadPrinterCamera
 22475  closePrinterMonitor
 22489  renderTempRow
 22498  refreshPrinterStatus
 22503  deletePrinter
 22521  window.openAddPrinterModal
 22538  _printerTypeLabel
 22543  window.discoverPrinters
 22583  window.applyDiscoveredPrinter
 22609  window.togglePrinterFields
 22658  window.manualCheckUpdate
 22993  window.showQuitConfirmation
 23040  loadAppVersion
 23066  onDiagnosticAccordToggle
 23081  refreshDebugSessionStatus
 23095  enableDebugSessionAndRestart
 23123  startDiagnosticConsolePoll
 23133  stopDiagnosticConsolePoll
 23139  pollDiagnosticConsole
 23174  _journalFolder
 23180  openJournalModal
 23186  loadJournal
 23217  undoJournalEntry
 23229  _loadDashboardHealth
 23250  openHealthAlertsPopup
 23284  _trashKindLabel
 23288  _trashLeft
 23294  _trashSub
 23303  _fetchTrashItems
 23312  _updateTrashBadge
 23318  refreshTrashBadge
 23324  showTrashedToast
 23339  _loadDashboardTrash
 23359  _trashRefreshViews
 23368  restoreTrashItem
 23384  window.restoreTrashBatch
 23386  purgeTrashItem
 23399  emptyTrash
 23412  saveTrashRetention
 23420  openTrashModal
 23426  loadTrashModal
 23455  _loadDashboardChangelog
 23475  _healthDuration
 23480  _healthRows
 23502  refreshDiagnosticHealth
 23523  copyDiagnosticHealth
 23541  cancelIntegrityCheck
 23547  cancelThumbQueue
 23559  clearDiagnosticConsole
 23565  exportDiagnosticLogs
 25517  _applyCostSpoolSelection
 25529  _applyCostPrinterSelection
 26422  _isHiddenPlatePath
 26426  projectFileThumb
 26437  window.openProjectFile3D
 26452  window.openProjectFileInSlicer
 26458  refreshProjectsViews
 26467  _pickerShowError
 26473  _pickerClearError
 26485  renderProjectsGrid
 26521  window.setProjectsFilter
 26528  loadProjects
 26548  renderProjectCard
 26582  window.openProjectFormModal
 26626  window.saveProjectForm
 26664  window.deleteProjectConfirm
 26678  window.openProjectDetailModal
 26702  _gcodeItemHtml
 26732  window.openProjectGcodeInSlicer
 26745  window.downloadProjectGcode
 26771  _projectGcodeSectionHtml
 26784  window.uploadProjectGcodes
 26805  window.openFileGcodesModal
 26827  _renderFileGcodes
 26845  window.uploadFileGcodes
 26866  window.deleteFileGcode
 26876  window.saveProjectGcodeNotes
 26884  window.deleteProjectGcode
 26893  refreshProjectDetail
 26947  _scheduleProjectDetailRefresh
 26976  window.updateProjectFileQty
 26996  window.setProjectFileNeeded
 27011  window.removeProjectFile
 27025  window.openProjectFilePicker
 27032  window.openAddToProjectModal
 27111  window.openProjectFormForFile
 27118  window.confirmAddFileToProjects
 27138  window.confirmAddFilesToProject
 27159  window.openSelectionProjectModal
 27192  window.selectionOpenNewProject
 27199  window.selectionOpenExistingProjectList
 27228  window.confirmSendSelectionToProjects
 27250  _detectMobileBrowserContext
 27265  _renderPwaBrowserHint
 27297  window.openRemoteQRModal
 27303  window.openApkQRModal
 27325  window.copyApkDownloadUrl
 27336  window.setQrFormat
 27348  _loadQrCode
 27381  window.toggleRemoteAccessEnabled
 27408  window.loadRemoteAccess
 27487  window.saveFixedRemoteAccess
 27519  window.disableFixedRemoteAccess
 27540  window.saveCustomRemoteAccess
 27573  window.disableCustomRemoteAccess
 27594  window.copyRemoteUrl
 27737  suggestBedSize
 27747  applyBedSizeSuggestion
 27774  _reportRoundRect
 27778  _reportFit
 27784  _reportLoadImage
 27792  _renderPrintReportCanvas
 27884  window.openPrintReport
 27944  _workshopStatusInfo
 27951  _workshopTileHtml
 27978  _workshopRefresh
 28000  _workshopTick
 28004  _workshopKeepAwake
 28007  window.openWorkshopMode
 28064  window.onPrinterMeterKindChange
 28077  _collectMeterConfig
 28090  _fillMeterFields
 28103  window.testPrinterMeter
 28134  _refreshMeters
 28151  _startMeterPolling
 28156  window.openEnergyModal
 28176  _renderEnergy
 28209  window.deleteEnergySession
 28218  _fmtBytes
 28219  window.openTimelapseModal
 28239  _renderTimelapseList
 28274  window.saveTimelapseInterval
 28282  window.deleteTimelapse
 28290  loadTimelapsesPage
 28319  window.openStatusLinksModal
 28388  _acctCollapsedState
 28389  _acctSaveCollapsed
 28390  _acctResetOpen
 28392  refreshAcctModelsNav
 28419  _acctDate
 28425  _acctCard
 28453  loadAcctModels
 28499  _acctDestPopup
 28576  _acctDownloadUrls
 28638  runAcctDiagnostic
 28662  loadPrintablesAccount
 28674  savePrintablesAccount
 28687  disconnectPrintables
 28697  exportSpoolTag
 28710  _ofdLoadStatus
 28734  _ofdSearch
 28760  _ofdAdd
 28775  _ofdRefresh
 28787  _ofdImportFile
 28802  _optPick
 28821  _optImport
 28836  _ofdTab
 28847  openFilamentCatalogModal
 29033  _fetchPrintedFiles
 29039  _printedBaseName
 29040  _printedBadges
 29047  _printedWhen
 29052  removePrintedFile
 29068  loadPrintedPage
 29075  renderPrintedPage
 29119  _loadDashboardPrinted
 29210  runMerge3mf
 29286  _refreshLicenseBadge
 29300  _initLicenseBadge
 29395  _getUsageProfile
 29396  applyUsageProfile
 29580  window.StellioServerSlice
 29726  window.StellioExt
 30078  _collapseAllSections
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
   886  plateEditor
  1124  refreshSvgLibNav
  1133  svglFiltered
  1138  svglCard
  1148  svglPaint
  1158  svglOpenInPlugin
  1165  svglEditName
  1185  svglEditTags
  1341  serverEdition
  1343  build
  1346  addReset
  1361  show
  1376  onShow
  1385  onShowPlugins
  1394  open
  1410  pvTheme
  1415  pvPost
  1416  pvApi
  1464  busyRunning
  1494  openPluginView
  1510  paintPluginNav
  1516  refreshPluginNav
  1525  wirePluginNav
  1537  applyHostFeatures
  1563  registerTab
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
| `de.json` | 4323 |
| `en.json` | 4323 |
| `es.json` | 4323 |
| `fr.json` | 4323 |
| `it.json` | 4323 |
| `ja.json` | 4323 |
| `pt.json` | 4323 |
| `zh.json` | 4323 |

## 8. Autres dossiers

| Dossier | Contenu | Fichiers |
|---|---|---|
| `tests/` | tests Pytest (API, navigateur avec Playwright) et vérifications du relais en Node (`*.mjs`) | 144 |
| `tools/` | outils de maintenance (génération de cartes, signature de plugins, notes de version, démarrage à blanc) | 450 |
| `sdk/` | SDK Python et JavaScript de l'API publique | 15 |
| `browser-extension/` | extension « Envoyer vers Stellio » (Chrome, Edge, Firefox) | 9 |
| `relay/` | relais Cloudflare Worker des signalements (issues GitHub) et nettoyage des pièces jointes | 5 |
| `apk-src/` | application Android compagnon (Java) | 22 |
| `packaging/` | lanceur et fichiers de construction des installateurs | 3 |
| `docs/` | documentation (architecture, sécurité, API, plugins, confidentialité, traductions du README) | 265 |
| `.github/` | workflows de construction, de signature et de publication | 14 |

Tests : 133 fichiers `tests/test_*.py`. Instantané des routes : `docs/routes.json` (`python tests/route_contract.py --update` après un ajout de route).
