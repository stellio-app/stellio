# CODEMAP — Stellio v1.3.9

Carte de navigation du code, **générée** par `tools/gen_codemap.py` (numéros de ligne exacts pour cette version). Ne pas la modifier à la main : relancer le script. L'ancienne carte rédigée à la main (jusqu'à la 1.0.7, numéros de ligne périmés) est conservée dans `docs/CODEMAP-historique.md`.

## 1. Vue d'ensemble

| Élément | Fichier | Lignes |
|---|---|---|
| Serveur Flask (routes, base SQLite, services) | `main.py` | 30922 |
| Interface (une seule page) | `interface/index.html` | 6017 |
| Logique de l'interface | `interface/script.js` | 30107 |
| Styles | `interface/style.css` | 11387 |

- Version : `CURRENT_VERSION = "1.3.9"` (`main.py` l.21979).
- Pas de framework front : les pages sont des `<div class="page" id="page-*">` affichées/masquées, les fenêtres ont l'id `modal-*`.
- Toutes les chaînes de l'interface passent par l'i18n (`languages/*.json`, `data-i18n` / `I18N.t`).

## 2. `main.py` — routes

| Ligne | Méthodes | Chemin | Fonction |
|---|---|---|---|
| 6105 | POST | `/api/csp-report` | `api_csp_report` |
| 9589 | POST | `/api/files/analyze` | `api_analyze_file` |
| 9681 | GET | `/` | `index` |
| 9681 | GET | `/index.html` | `index` |
| 9686 | GET | `/script.js` | `ui_script` |
| 9691 | GET | `/paged.js` | `ui_paged_script` |
| 9696 | GET | `/v113.js` | `ui_v113_script` |
| 9702 | GET | `/planning.js` | `ui_planning_script` |
| 9709 | GET | `/suite.js` | `suite_js` |
| 9714 | GET | `/assistant.js` | `ui_assistant_script` |
| 9719 | GET | `/api_tokens.js` | `ui_api_tokens_script` |
| 9724 | GET | `/loginlog.js` | `ui_loginlog_script` |
| 9729 | GET | `/trace.js` | `ui_trace_script` |
| 9733 | GET | `/management.js` | `ui_management_script` |
| 9737 | GET | `/filament_tags.js` | `ui_filament_tags_script` |
| 9742 | GET | `/style.css` | `ui_style` |
| 9747 | GET | `/sw.js` | `ui_service_worker` |
| 9807 | GET | `/api/auth/first-launch` | `api_first_launch` |
| 9863 | POST | `/api/auth/register` | `api_register` |
| 9919 | POST | `/api/auth/login` | `api_login` |
| 9967 | POST | `/api/auth/logout` | `api_logout` |
| 9974 | GET | `/api/auth/me` | `api_me` |
| 9994 | POST | `/api/auth/first-login` | `api_first_login` |
| 10032 | GET | `/api/auth/accounts` | `api_accounts_list` |
| 10048 | POST | `/api/auth/accounts` | `api_accounts_create` |
| 10085 | GET | `/api/auth/guests` | `api_guests_list` |
| 10100 | POST | `/api/auth/guests` | `api_guests_create` |
| 10124 | PUT | `/api/auth/guests/<int:guest_id>` | `api_guests_update` |
| 10145 | DELETE | `/api/auth/guests/<int:guest_id>` | `api_guests_delete` |
| 10161 | GET | `/api/auth/security-question` | `api_get_security_question` |
| 10179 | POST | `/api/auth/recovery-code/regenerate` | `api_regenerate_recovery_code` |
| 10199 | POST | `/api/auth/reset-with-recovery` | `api_reset_with_recovery` |
| 10246 | GET | `/api/app-config` | `api_app_config` |
| 10256 | GET | `/api/sources` | `api_get_sources` |
| 10335 | GET | `/api/sources/status` | `api_sources_status` |
| 10389 | GET | `/api/sources/suggestions` | `api_source_suggestions` |
| 10441 | POST | `/api/sources` | `api_add_source` |
| 10483 | POST | `/api/sources/drop` | `api_add_sources_from_drop` |
| 10554 | POST | `/api/files/upload-drop` | `api_upload_dropped_files` |
| 10634 | PUT | `/api/sources/<int:source_id>` | `api_update_source` |
| 10687 | DELETE | `/api/sources/<int:source_id>` | `api_delete_source` |
| 10761 | GET | `/api/accounts` | `api_get_accounts` |
| 10779 | GET | `/api/accounts/<platform>` | `api_get_account` |
| 10802 | GET | `/api/accounts/<platform>/key` | `api_get_account_key` |
| 10826 | POST | `/api/accounts/thingiverse/validate` | `validate_thingiverse_account` |
| 10913 | POST | `/api/accounts` | `api_save_account` |
| 11091 | POST | `/api/accounts/nexprint/browser-login` | `api_nexprint_browser_login` |
| 11174 | GET | `/api/accounts/nexprint/browser-login/status` | `api_nexprint_browser_login_status` |
| 11346 | POST | `/api/accounts/<platform>/browser-login` | `api_platform_browser_login` |
| 11453 | GET | `/api/accounts/<platform>/browser-login/status` | `api_platform_browser_login_status` |
| 11462 | POST | `/api/accounts/printables` | `api_save_printables_account` |
| 11486 | DELETE | `/api/accounts/<platform>` | `api_delete_account` |
| 11560 | GET | `/api/file/mesh` | `api_file_mesh` |
| 11699 | GET | `/api/file/plate-count` | `api_file_plate_count` |
| 11936 | POST | `/api/files/split-plates` | `api_split_plates` |
| 12015 | GET | `/api/files/split-plates/<job_id>` | `api_split_plates_status` |
| 12026 | POST | `/api/files/split-plates/<job_id>/cancel` | `api_split_plates_cancel` |
| 12184 | POST | `/api/ui/activity` | `api_ui_activity` |
| 12193 | GET | `/api/thumb` | `api_get_thumb` |
| 12368 | GET | `/api/thumb/failures` | `api_thumb_failures` |
| 12380 | POST | `/api/thumb/check` | `api_check_thumb` |
| 12523 | GET | `/api/journal` | `api_journal_list` |
| 12553 | POST | `/api/journal/undo` | `api_journal_undo` |
| 12596 | POST | `/api/thumb/cancel` | `api_thumb_cancel` |
| 12622 | GET | `/api/thumb/progress` | `api_thumb_progress` |
| 12661 | POST | `/api/thumb/pause` | `api_thumb_pause` |
| 12672 | GET | `/api/thumb/summary` | `api_thumb_summary` |
| 12682 | POST | `/api/thumb/generate-now` | `api_generate_thumb_now` |
| 12721 | POST | `/api/thumb/regen-batch` | `api_regen_thumb_batch` |
| 12762 | POST | `/api/analysis/run` | `api_analysis_run` |
| 12770 | POST | `/api/files/analyze-now` | `api_analyze_now` |
| 12782 | GET | `/api/tags` | `api_get_tags` |
| 12794 | POST | `/api/tags` | `api_create_tag` |
| 12818 | PUT | `/api/tags/<int:tag_id>` | `api_update_tag` |
| 12843 | DELETE | `/api/tags/<int:tag_id>` | `api_delete_tag` |
| 12861 | POST | `/api/tags/restore` | `api_restore_tag` |
| 12886 | POST | `/api/files/tags` | `api_assign_tags` |
| 12914 | POST | `/api/files/tags/bulk-add` | `api_assign_tags_bulk_add` |
| 13669 | GET | `/api/files/print-columns` | `api_file_print_columns` |
| 13790 | GET | `/api/files/summary` | `api_files_summary` |
| 13819 | POST | `/api/files/lookup` | `api_files_lookup` |
| 13851 | GET | `/api/files` | `api_get_files` |
| 14054 | GET | `/api/files/changes` | `api_check_changes` |
| 14094 | POST | `/api/files/invalidate-cache` | `api_invalidate_cache_route` |
| 14100 | GET | `/api/scan/status` | `api_scan_status` |
| 14106 | GET | `/api/scan/delta` | `scan_delta` |
| 14128 | POST | `/api/files/share` | `api_create_share_link` |
| 14164 | GET | `/api/slicer-fetch/<token>/<path:fname>` | `slicer_fetch_file` |
| 14196 | GET | `/share/<token>` | `download_shared_file` |
| 14243 | GET | `/api/peer/handshake` | `api_peer_handshake` |
| 14253 | POST | `/api/peer/receive-file` | `api_peer_receive_file` |
| 14492 | POST | `/api/files/open-with` | `api_open_file_with` |
| 14531 | GET | `/api/files/exists` | `api_file_exists` |
| 14589 | POST | `/api/files/restore-batch` | `api_restore_trash_batch` |
| 14670 | POST | `/api/files/rename` | `api_rename_file` |
| 14739 | GET | `/api/files/duplicates` | `api_find_duplicates` |
| 14853 | GET | `/api/files/duplicates/similar` | `api_find_similar_duplicates` |
| 14950 | GET | `/api/stats` | `api_get_stats` |
| 15092 | GET | `/api/print-history` | `api_get_print_history` |
| 15197 | DELETE | `/api/print-history/<int:entry_id>` | `api_delete_print_history` |
| 15215 | DELETE | `/api/print-history/clear` | `api_clear_print_history` |
| 15255 | POST | `/api/print-history/manual` | `api_manual_print_history` |
| 15355 | GET | `/api/printed-files` | `api_printed_files` |
| 15379 | DELETE | `/api/print-history/by-file` | `api_print_history_delete_by_file` |
| 15444 | POST | `/api/print-history/sent` | `api_print_history_mark_sent` |
| 15473 | GET | `/api/print-history/by-file` | `api_print_history_by_file` |
| 15505 | POST | `/api/print-history/<int:entry_id>/rate` | `api_rate_print_history` |
| 15546 | POST | `/api/print-history/<int:entry_id>/cost` | `api_set_print_history_cost` |
| 15590 | GET | `/api/print-photos` | `api_get_print_photos` |
| 15620 | POST | `/api/print-photos` | `api_add_print_photo` |
| 15672 | GET | `/api/print-photos/<int:photo_id>/image` | `api_get_print_photo_image` |
| 15691 | PATCH | `/api/print-photos/<int:photo_id>` | `api_update_print_photo` |
| 15709 | DELETE | `/api/print-photos/<int:photo_id>` | `api_delete_print_photo` |
| 15730 | POST | `/api/browse-folder` | `api_browse_folder` |
| 15752 | POST | `/api/files/move` | `api_move_file` |
| 15846 | POST | `/api/files/decompress` | `api_decompress_archive` |
| 15911 | POST | `/api/archive/extract-entry` | `api_archive_extract_entry` |
| 15950 | POST | `/api/files/cleanup-archive` | `api_cleanup_archive` |
| 16904 | POST | `/api/slicer/pre-slice-estimate` | `api_request_slice_estimate` |
| 16949 | GET | `/api/slicer/pre-slice-estimate` | `api_get_slice_estimate` |
| 17196 | GET | `/api/slicer/process-profiles` | `api_slicer_process_profiles` |
| 17229 | POST | `/api/slicer/send` | `api_send_to_slicer` |
| 17427 | POST | `/api/slicer/send-batch` | `api_slicer_send_batch` |
| 17534 | POST | `/api/picker/folder` | `api_pick_folder` |
| 17554 | POST | `/api/picker/file` | `api_pick_file` |
| 17579 | POST | `/api/test-connection` | `api_test_connection` |
| 17675 | POST | `/api/download/create-folder` | `api_create_download_folder` |
| 17837 | GET | `/api/download/progress/<int:download_id>` | `api_download_progress` |
| 17852 | POST | `/api/download/cancel/<int:download_id>` | `api_download_cancel` |
| 18392 | POST | `/api/accounts/makerworld/login` | `makerworld_login_step1` |
| 18425 | POST | `/api/accounts/makerworld/verify` | `makerworld_login_step2` |
| 18454 | DELETE | `/api/accounts/makerworld/disconnect` | `makerworld_disconnect` |
| 18990 | POST | `/api/download/preview` | `api_download_preview` |
| 19035 | POST | `/api/download` | `api_download_file` |
| 19787 | GET | `/api/download-history` | `api_get_download_history` |
| 19806 | DELETE | `/api/download-history/clear` | `api_clear_download_history` |
| 19822 | GET | `/api/file/data` | `api_get_file_data` |
| 19878 | GET | `/api/model-notes` | `api_model_notes_get` |
| 19893 | PUT | `/api/model-notes` | `api_model_notes_put` |
| 19918 | GET | `/api/favorites` | `api_get_favorites` |
| 19938 | POST | `/api/favorites` | `api_toggle_favorite` |
| 19976 | GET | `/api/print-queue` | `api_get_print_queue` |
| 19994 | POST | `/api/print-queue` | `api_add_to_print_queue` |
| 20029 | DELETE | `/api/print-queue` | `api_remove_from_print_queue` |
| 20052 | POST | `/api/print-queue/reorder` | `api_reorder_print_queue` |
| 20076 | POST | `/api/presence/heartbeat` | `api_presence_heartbeat` |
| 20102 | GET | `/api/presence/active` | `api_presence_active` |
| 20130 | GET | `/api/notifications` | `api_get_notifications` |
| 20358 | POST | `/api/notifications` | `api_create_notification` |
| 20400 | POST | `/api/notifications/<int:notif_id>/read` | `api_mark_notification_read` |
| 20466 | GET | `/api/notifications/all` | `api_notifications_all` |
| 20499 | POST | `/api/notifications/clear-read` | `api_notifications_clear_read` |
| 20511 | POST | `/api/notifications/read-all` | `api_mark_all_notifications_read` |
| 20530 | DELETE | `/api/notifications/<int:notif_id>` | `api_delete_notification` |
| 20559 | GET | `/api/projects` | `api_get_projects` |
| 20601 | POST | `/api/projects` | `api_create_project` |
| 20634 | GET | `/api/projects/<int:project_id>` | `api_get_project` |
| 20680 | PUT | `/api/projects/<int:project_id>` | `api_update_project` |
| 20711 | DELETE | `/api/projects/<int:project_id>` | `api_delete_project` |
| 20747 | POST | `/api/projects/restore` | `api_restore_project` |
| 20780 | POST | `/api/projects/<int:project_id>/files` | `api_add_project_files` |
| 20814 | PUT | `/api/projects/<int:project_id>/files` | `api_update_project_file` |
| 21400 | GET | `/api/feedback/config` | `api_feedback_config` |
| 21411 | GET | `/api/system/modules` | `api_system_modules` |
| 21698 | GET | `/api/diagnostic/health` | `api_diagnostic_health` |
| 21710 | GET | `/api/logs/export` | `api_export_logs` |
| 21722 | POST | `/api/logs/export-native` | `api_export_logs_native` |
| 21755 | GET | `/api/logs/tail` | `api_logs_tail` |
| 21795 | GET | `/api/debug/session` | `api_debug_session_status` |
| 21801 | POST | `/api/debug/enable` | `api_debug_session_enable` |
| 21814 | GET | `/api/settings` | `api_get_settings` |
| 21849 | POST | `/api/settings/undo` | `api_undo_settings` |
| 21863 | POST | `/api/settings` | `api_save_settings` |
| 22003 | GET | `/api/suggestions` | `api_get_suggestions` |
| 22064 | GET | `/api/onboarding/status` | `api_onboarding_status` |
| 22098 | POST | `/api/onboarding/dismiss` | `api_onboarding_dismiss` |
| 22111 | GET | `/api/changelog/latest` | `api_changelog_latest` |
| 22137 | GET | `/api/changelog/recent` | `api_changelog_recent` |
| 22158 | POST | `/api/changelog/seen` | `api_changelog_seen` |
| 22885 | GET | `/api/update/check` | `api_check_update` |
| 22909 | GET | `/api/update/version` | `api_get_version` |
| 22918 | POST | `/api/update/download` | `api_download_update` |
| 22946 | POST | `/api/update/install` | `api_install_update` |
| 22975 | GET | `/api/update/last-failure` | `api_update_last_failure` |
| 22984 | POST | `/api/update/last-failure/dismiss` | `api_update_last_failure_dismiss` |
| 22991 | GET | `/api/printers` | `api_get_printers` |
| 23031 | POST | `/api/printers` | `api_add_printer` |
| 23093 | GET | `/api/printers/discover` | `api_discover_printers` |
| 23156 | GET | `/api/printers/<int:pid>/job-thumb` | `api_printer_job_thumb` |
| 23184 | GET | `/api/printers/<int:pid>/status` | `api_printer_status` |
| 23239 | POST | `/api/printers/<int:pid>/upload` | `api_printer_upload` |
| 23270 | PUT | `/api/printers/<int:pid>/brand` | `api_printer_set_brand` |
| 23294 | PUT | `/api/printers/<int:pid>/power` | `api_printer_set_power` |
| 23323 | GET | `/api/printers/<int:pid>/camera/stream` | `api_printer_camera_stream` |
| 23368 | PUT | `/api/printers/<int:pid>` | `api_edit_printer` |
| 23455 | DELETE | `/api/printers/<int:pid>` | `api_delete_printer` |
| 23577 | POST | `/api/bambuddy/printers` | `api_bambuddy_printers` |
| 23610 | GET | `/api/printers/<int:pid>/camera/bambuddy` | `api_printer_camera_bambuddy` |
| 24013 | GET | `/api/printers/<int:pid>/camera` | `api_printer_camera` |
| 24081 | GET | `/api/printers/<int:pid>/maintenance` | `api_printer_maintenance_list` |
| 24138 | POST | `/api/printers/<int:pid>/maintenance` | `api_printer_maintenance_create` |
| 24177 | POST | `/api/printers/maintenance/<int:task_id>/reset` | `api_printer_maintenance_reset` |
| 24217 | PUT | `/api/printers/maintenance/<int:task_id>` | `api_printer_maintenance_update` |
| 24256 | DELETE | `/api/printers/maintenance/<int:task_id>` | `api_printer_maintenance_delete` |
| 24274 | POST | `/api/printers/<int:pid>/hours/add` | `api_printer_add_hours` |
| 24300 | GET | `/api/printers/maintenance/due` | `api_printer_maintenance_due` |
| 24485 | POST | `/api/app/quit` | `api_quit_app` |
| 24507 | POST | `/api/app/save-cache` | `api_save_cache` |
| 24743 | POST | `/api/sos-print/gcode/analyze` | `api_sos_print_gcode_analyze` |
| 24781 | POST | `/api/ollama/sos-print/questions` | `api_ollama_sos_print_questions` |
| 24897 | POST | `/api/ollama/sos-print/next-question` | `api_ollama_sos_print_next_question` |
| 25150 | POST | `/api/ollama/sos-print` | `api_ollama_sos_print` |
| 25417 | GET | `/api/sos-print/conversations` | `api_sos_print_conversations_list` |
| 25440 | GET | `/api/sos-print/conversations/<int:conv_id>` | `api_sos_print_conversation_get` |
| 25449 | DELETE | `/api/sos-print/conversations/<int:conv_id>` | `api_sos_print_conversation_delete` |
| 25477 | GET | `/api/sos-print/conversations/photo/<path:filename>` | `api_sos_print_conversation_photo` |
| 25499 | POST | `/api/sos-print/conversations/<int:conv_id>/photo` | `api_sos_print_conversation_add_photo` |
| 25524 | POST | `/api/sos-print/conversations/<int:conv_id>/resolve` | `api_sos_print_conversation_resolve` |
| 25556 | POST | `/api/sos-print/conversations/<int:conv_id>/reopen` | `api_sos_print_conversation_reopen` |
| 25566 | POST | `/api/ollama/semantic-search` | `api_ollama_semantic_search` |
| 25894 | POST | `/api/ollama/recommend-profile` | `api_ollama_recommend_profile` |
| 26145 | POST | `/api/nesting/arrange` | `api_nesting_arrange` |
| 26248 | POST | `/api/ollama/recommend-profile-batch` | `api_ollama_recommend_profile_batch` |
| 26423 | GET | `/api/ai/restock-check` | `api_ai_restock_check` |
| 26611 | GET | `/api/eco/estimate` | `api_eco_estimate` |
| 26777 | POST | `/api/accounts/tigertag/login` | `tigertag_password_login` |
| 26986 | POST | `/api/accounts/tigertag/auto-detect-studio` | `tigertag_auto_detect_studio` |
| 27068 | GET | `/api/filament/spools` | `api_filament_spools` |
| 27202 | GET | `/api/links` | `api_links` |
| 27345 | GET | `/api/filament/buy-links` | `api_filament_buy_links` |
| 27483 | GET | `/api/reports/monthly` | `api_report_monthly` |
| 27502 | GET | `/api/reports/period` | `api_report_period` |
| 27610 | POST | `/api/reports/export` | `api_report_export` |
| 27623 | POST | `/api/reports/export-native` | `api_report_export_native` |
| 27657 | GET | `/api/filament/spool-report` | `api_spool_report` |
| 27977 | POST | `/api/model-updates/check` | `api_model_updates_check` |
| 27991 | GET | `/api/model-updates` | `api_model_updates_list` |
| 28018 | POST | `/api/model-updates/<int:item_id>/dismiss` | `api_model_updates_dismiss` |
| 28644 | GET | `/api/filament/shop-availability` | `api_filament_shop_availability` |
| 28658 | GET | `/api/filament/low-stock` | `api_filament_low_stock` |
| 28822 | GET | `/api/filament/restock` | `api_filament_restock` |
| 28891 | POST | `/api/filament/restock/flag` | `api_filament_restock_flag` |
| 28918 | POST | `/api/filament/restock/snooze` | `api_filament_restock_snooze` |
| 29017 | POST | `/api/files/pre-print-check` | `api_pre_print_check` |
| 29110 | GET | `/api/filament/compatibility` | `api_filament_compatibility` |
| 29192 | GET | `/api/filament/printable-files` | `api_filament_printable_files` |
| 29242 | GET | `/api/filament/printable-now` | `api_filament_printable_now` |
| 29315 | GET | `/api/filament/tigertag` | `api_list_tigertag_spools` |
| 29522 | POST | `/api/filament/manual/import/preview` | `api_manual_spools_import_preview` |
| 29544 | POST | `/api/filament/manual/import` | `api_manual_spools_import` |
| 29660 | GET | `/api/slicers/installed` | `api_slicers_installed` |
| 29674 | GET | `/api/slicers/discover` | `api_slicers_discover` |
| 29708 | POST | `/api/slicers/discover/decline` | `api_slicers_discover_decline` |
| 29716 | GET | `/manifest.json` | `pwa_manifest` |
| 29751 | GET | `/api/network-info` | `api_network_info` |
| 29761 | GET | `/api/ping` | `api_ping` |
| 29984 | GET | `/api/qrcode` | `api_qrcode` |
| 30054 | GET | `/api/remote-access` | `api_remote_access` |
| 30064 | POST | `/api/remote-access/toggle` | `api_remote_access_toggle` |
| 30122 | POST | `/api/remote-access/custom` | `api_remote_access_custom` |
| 30144 | POST | `/api/remote-access/disable-custom` | `api_remote_access_disable_custom` |
| 30161 | POST | `/api/remote-access/configure` | `api_remote_access_configure` |
| 30189 | POST | `/api/remote-access/disable-fixed` | `api_remote_access_disable_fixed` |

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
  5882  def _desktop_only_cookie
  5889  def _csrf_protect
  5934  def _is_viewer
  5937  def _viewer_sanitize
  5946  def _viewer_guard
  5986  def _gzip_big_json
  6014  def _gzip_static_files
  6054  def _set_security_headers
  6105  def api_csp_report
  6118  def _handle_payload_too_large
  6122  def _handle_internal_error
  6132  def _step_to_trimesh
  6161  def _amf_to_trimesh
  6236  def _stl_huge_limit
  6251  class ModelTooLargeError
  6255  def _stl_is_huge
  6265  def _stl_binary_count
  6282  def _stl_looks_ascii
  6287  def _stl_is_ascii
  6300  def _stl_ascii_chunks
  6344  def _stl_iter_chunks
  6363  def stl_stream_stats
  6384  def stl_cluster_decimate
  6422  def _check_mesh_fits_in_memory
  6437  def load_model_mesh
  6476  class UnsafeArchiveError
  6479  def _assert_safe_member_path
  6496  def _assert_archive_limits
  6502  def _assert_member_sizes
  6509  def safe_extract_zip
  6517  def safe_extract_tar
  6535  def safe_extract_rar
  6545  def safe_extract_7z
  6559  def is_virtual_archive_path
  6562  def split_virtual_archive_path
  6566  def read_archive_entry_bytes
  6587  def get_cache_key
  6591  def load_file_cache
  6618  def _read_cache_json_safe
  6639  def _atomic_replace
  6657  def save_file_cache
  6685  def note_deleted_paths
  6697  def drop_recently_deleted
  6717  def invalidate_cache
  6725  def _migrate_file_cache_schema
  6797  def _backfill_multiplate_tags
  6859  def _norm_source_path
  6863  def _cache_add_downloaded_file
  6927  def _invalidate_cache_after_download
  6939  def mark_download_complete_and_refresh_thumbnail
  6957  def process_generation_queue
  7162  def _get_transformed_scene_geometries
  7182  def _concatenate_filtering_outliers
  7220  def _parse_3mf_plate_object_ids
  7252  def get_3mf_plate_count
  7261  def _plate_count_memoized
  7274  def _hex_to_rgb
  7285  def _decode_paint_state
  7319  def _read_3mf_color_context
  7366  def _read_3mf_material_groups
  7384  def _export_colored_stl
  7408  def _fast_parse_mesh_block
  7471  def _resolve_3mf_plate_mesh
  7808  def load_3mf_mesh
  7950  def _build_multiplate_overview_mesh
  8015  def create_fallback_thumbnail
  8053  def _draw_fallback_cube
  8068  def _thumb_base_rgb
  8079  def _clean_preview_background
  8113  def _prusa_mono_filament_rgb
  8133  def _extract_3mf_embedded_preview
  8183  def _extract_3mf_plate_montage
  8250  def _consume_thumb_timeout
  8259  def _live_thumb_ghosts
  8266  def _render_cancelled
  8271  def _wait_for_thumb_ghosts
  8295  def _thumb_sig
  8303  def _thumb_json_load
  8312  def _thumb_json_save
  8322  def _thumb_crash_init
  8342  def _thumb_crashed_before
  8351  def _thumb_inflight_mark
  8366  def _thumb_isolate_all_default
  8381  def _thumb_ui_gate_open
  8385  def _thumb_ui_gate_open_later
  8397  def _thumb_ui_gate_wait
  8402  def _thumb_worker_cmd
  8408  def _thumb_crash_record
  8416  def _render_thumb_isolated
  8465  def generate_thumbnail_pyrender
  8545  def _thumb_tmp_path
  8555  def _thumb_tmp_dir
  8566  def _sweep_thumb_tmp
  8589  def _thumb_tmp_space_ok
  8598  def _generate_thumbnail_pyrender_impl
  8883  def _raster_zbuffer
  8954  def _generate_thumbnail_raster
  9061  def _mesh_open_edge_count
  9088  def mesh_really_needs_repair
  9107  def _analysis_hash
  9111  def _analysis_stat
  9119  def analysis_db_get
  9140  def analysis_db_put
  9160  def analyze_3d_file_stored
  9175  def analysis_background_worker
  9238  def thumb_render_migration_worker
  9349  def _record_integrity_hint
  9365  def _take_integrity_hint
  9374  def _analyze_huge_stl
  9395  def _unc_host_unavailable
  9409  def _smb_kwargs_for_any_path
  9427  def analyze_3d_file
  9496  def _flush_analysis_pending
  9520  def _queue_analysis_for_cache
  9541  def get_cached_3d_analysis
  9589  def api_analyze_file
  9673  def _ui_file
  9681  def index
  9686  def ui_script
  9691  def ui_paged_script
  9696  def ui_v113_script
  9702  def ui_planning_script
  9709  def suite_js
  9714  def ui_assistant_script
  9719  def ui_api_tokens_script
  9724  def ui_loginlog_script
  9729  def ui_trace_script
  9733  def ui_management_script
  9737  def ui_filament_tags_script
  9742  def ui_style
  9747  def ui_service_worker
  9758  def _macos_ui_lang
  9770  def _system_ui_lang
  9807  def api_first_launch
  9818  def _check_rate_limit
  9832  def _record_failed_attempt
  9837  def _client_ip
  9840  def _check_ip_rate_limit
  9853  def _record_ip_failure
  9857  def _clear_attempts
  9863  def api_register
  9919  def api_login
  9967  def api_logout
  9974  def api_me
  9984  def _first_login_guard
  9994  def api_first_login
 10018  def _first_account_id
 10023  def _is_account_owner
 10032  def api_accounts_list
 10048  def api_accounts_create
 10085  def api_guests_list
 10100  def api_guests_create
 10124  def api_guests_update
 10145  def api_guests_delete
 10161  def api_get_security_question
 10179  def api_regenerate_recovery_code
 10199  def api_reset_with_recovery
 10246  def api_app_config
 10256  def api_get_sources
 10272  def _network_up
 10296  def _smb_host_reachable
 10308  def _check_one_source_available
 10335  def api_sources_status
 10370  def _count_3d_files
 10389  def api_source_suggestions
 10441  def api_add_source
 10483  def api_add_sources_from_drop
 10554  def api_upload_dropped_files
 10634  def api_update_source
 10687  def api_delete_source
 10761  def api_get_accounts
 10779  def api_get_account
 10802  def api_get_account_key
 10826  def validate_thingiverse_account
 10913  def api_save_account
 10984  def _nexprint_save_token
 10999  def _nexprint_save_credentials
 11015  def _nexprint_load_credentials
 11033  def _nexprint_autofill_js
 11073  def _nexprint_cookie_from_window
 11091  def api_nexprint_browser_login
 11174  def api_nexprint_browser_login_status
 11202  def _host_matches
 11207  def _clean_cookie_header
 11214  def _bl_save_token
 11229  def _bl_save_credentials
 11244  def _bl_load_credentials
 11261  def _bl_autofill_js
 11314  def _bl_scan_jwt
 11324  def _bl_cookies_from_window
 11346  def api_platform_browser_login
 11453  def api_platform_browser_login_status
 11462  def api_save_printables_account
 11486  def api_delete_account
 11501  def _viewer_cache_file
 11514  def _viewer_cache_store
 11546  def _viewer_build_3mf
 11560  def api_file_mesh
 11699  def api_file_plate_count
 11734  def _unique_file_path
 11744  def _rewrite_3mf_model_settings
 11785  def _rewrite_3mf_build_items
 11805  def _rewrite_3mf_xml_parts
 11832  def _split_3mf_plate_to_3mf
 11873  def _split_3mf_plate_to_stl
 11885  class _JobCancelled
 11892  def _purge_split_jobs
 11900  def _run_split_plates
 11936  def api_split_plates
 12015  def api_split_plates_status
 12026  def api_split_plates_cancel
 12040  def _is_hidden_plate_path
 12044  def _thumb_base_path
 12049  def _has_thumb_on_disk
 12054  def _write_thumb_from_3mf_preview
 12074  def _hide_dir_on_windows
 12083  def _rescan_sources_in_background
 12104  def _expand_multiplate_3mf_for_project
 12163  def _expand_project_file_items
 12184  def api_ui_activity
 12193  def api_get_thumb
 12222  def update_cache_thumb_status
 12242  def _schedule_trailing_thumb_flush
 12254  def _run_trailing_thumb_flush
 12264  def flush_pending_thumb_updates
 12301  def pregenerate_thumbnails_on_startup
 12368  def api_thumb_failures
 12380  def api_check_thumb
 12423  def reconcile_thumbnails_with_disk
 12508  def _journal_entry_can_undo
 12523  def api_journal_list
 12553  def api_journal_undo
 12596  def api_thumb_cancel
 12622  def api_thumb_progress
 12661  def api_thumb_pause
 12672  def api_thumb_summary
 12682  def api_generate_thumb_now
 12721  def api_regen_thumb_batch
 12762  def api_analysis_run
 12770  def api_analyze_now
 12782  def api_get_tags
 12794  def api_create_tag
 12818  def api_update_tag
 12843  def api_delete_tag
 12861  def api_restore_tag
 12886  def api_assign_tags
 12914  def api_assign_tags_bulk_add
 12944  def extract_archive_to_disk
 13016  def scan_local_folder
 13079  def scan_smb_folder_recursive
 13167  def _get_or_create_tag
 13181  def _auto_tag_new_files
 13233  def _source_allowed_exts
 13250  def _filter_files_for_source
 13257  def _drop_disabled_type_files
 13279  def _do_background_scan
 13504  def _auto_scan_scheduler
 13538  def _md5_path
 13548  def _cache_listing_shared
 13574  def _read_cache_for_listing
 13588  def _fold
 13593  def _dir_of
 13605  def _listing_sort_spec
 13611  def _listing_sorted
 13625  def _file_print_columns
 13669  def api_file_print_columns
 13683  def _enrich_listing_page
 13731  def _listing_visible
 13736  def _is_bigprint_entry
 13743  def _listing_bp_paths
 13754  def _files_page_fast
 13790  def api_files_summary
 13819  def api_files_lookup
 13851  def api_get_files
 14054  def api_check_changes
 14094  def api_invalidate_cache_route
 14100  def api_scan_status
 14106  def scan_delta
 14128  def api_create_share_link
 14164  def slicer_fetch_file
 14196  def download_shared_file
 14213  def _get_or_create_local_peer_key
 14220  def _get_primary_user_id
 14228  def require_peer_key
 14243  def api_peer_handshake
 14253  def api_peer_receive_file
 14328  class _bulk_source_scope
 14341  def _get_all_source_paths
 14362  def _is_path_within_sources
 14418  def _get_source_root_paths
 14431  def _cleanup_empty_parent_dirs
 14453  def _show_open_with_dialog_windows
 14492  def api_open_file_with
 14531  def api_file_exists
 14589  def api_restore_trash_batch
 14597  def api_restore_trash_batch_core
 14670  def api_rename_file
 14739  def api_find_duplicates
 14786  def _analysis_db_get_many
 14811  def _similar_signature
 14815  def _group_similar
 14834  def _geometric_signatures_match
 14853  def api_find_similar_duplicates
 14950  def api_get_stats
 15092  def api_get_print_history
 15197  def api_delete_print_history
 15215  def api_clear_print_history
 15230  def _sync_print_success_links
 15255  def api_manual_print_history
 15355  def api_printed_files
 15379  def api_print_history_delete_by_file
 15421  def _multiplate_sent_from_parts
 15444  def api_print_history_mark_sent
 15473  def api_print_history_by_file
 15505  def api_rate_print_history
 15546  def api_set_print_history_cost
 15590  def api_get_print_photos
 15620  def api_add_print_photo
 15672  def api_get_print_photo_image
 15691  def api_update_print_photo
 15709  def api_delete_print_photo
 15730  def api_browse_folder
 15752  def api_move_file
 15846  def api_decompress_archive
 15911  def api_archive_extract_entry
 15950  def api_cleanup_archive
 15965  def get_slice_temp_dir
 15979  def _export_reoriented_mesh
 16011  def _slicer_reads_cad_natively
 16019  def _prepare_model_for_slicer
 16051  def _popen_kwargs_silent
 16057  def _slicer_search_roots
 16070  def _find_exe_by_glob
 16081  def _find_exe_in_registry
 16100  def _locate_slicer
 16106  def _macos_search_roots
 16111  def _macos_bundle_executable
 16140  def _find_app_bundle
 16153  def _locate_slicer_macos
 16339  def locate_slicer_by_id
 16365  def _detect_cura
 16403  def detect_installed_slicers
 16439  def get_cached_installed_slicers
 16446  def _parse_duration_to_seconds
 16461  def _seconds_to_result
 16478  def _extract_gcode_from_gcode3mf
 16508  def _filament_length_m_to_weight_g
 16513  def _extract_weight_time_from_gcode_text
 16550  def parse_bambu_orca_gcode3mf
 16557  def parse_slic3r_derived_gcode
 16573  def parse_cura_gcode
 16584  def parse_generic_output
 16594  def _json_profile_type
 16602  def run_silent_slice
 16734  def _slice_cache_set
 16740  def process_slice_estimate_queue
 16845  def detect_platform_from_path
 16857  def find_slicer_by_name
 16869  def _clean_scale_pct
 16877  def _slice_estimate_key
 16885  def _attached_gcode_estimate
 16904  def api_request_slice_estimate
 16940  def _get_cached_slice_estimate_seconds
 16949  def api_get_slice_estimate
 16987  def _resolve_slicer_family
 17005  def _profile_fits_family
 17014  def _normalize_hex_colour
 17021  def _assigned_spool_for_files
 17038  def _filament_profiles_with_colour
 17086  def _resolve_slicer_profile_paths
 17151  def _is_resin_printer_row
 17156  def _installed_resin_slicer_value
 17169  def _slicer_for_printer
 17196  def api_slicer_process_profiles
 17229  def api_send_to_slicer
 17427  def api_slicer_send_batch
 17534  def api_pick_folder
 17554  def api_pick_file
 17579  def api_test_connection
 17644  def _find_covering_source
 17675  def api_create_download_folder
 17837  def api_download_progress
 17852  def api_download_cancel
 17870  def printables_get_model_files
 17908  def printables_get_download_link
 17958  class NexprintError
 17964  def _nexprint_clean_token
 17974  def _nexprint_json
 17998  def _nexprint_auth_strategies
 18008  def nexprint_get_model_files
 18162  def makerworld_get_model_files
 18373  def _makerworld_save_token
 18392  def makerworld_login_step1
 18425  def makerworld_login_step2
 18454  def makerworld_disconnect
 18472  class ModelPageError
 18478  def _is_public_http_url
 18496  def model_page_get_files
 18559  def _cookie_header_to_dict
 18568  def crealitycloud_get_model_files
 18640  def snapmaker_get_model_files
 18711  def _download_model_page_platform
 18817  def _makerworld_token_for_user
 18829  def _makerworld_url_parts
 18844  def _dl_tag
 18852  def _dl_select
 18857  def _dl_target_dir
 18879  def _dl_existing_names
 18887  def _dl_file_name
 18891  def _dl_choices
 18915  def _thingiverse_list_files
 18935  def _dl_account_secret
 18947  def _dl_listing
 18980  def _normalize_download_url
 18990  def api_download_preview
 19035  def api_download_file
 19736  def _ensure_download_folder_registered
 19771  def save_download_history
 19787  def api_get_download_history
 19806  def api_clear_download_history
 19822  def api_get_file_data
 19855  def _follow_model_notes
 19878  def api_model_notes_get
 19893  def api_model_notes_put
 19918  def api_get_favorites
 19938  def api_toggle_favorite
 19976  def api_get_print_queue
 19994  def api_add_to_print_queue
 20029  def api_remove_from_print_queue
 20052  def api_reorder_print_queue
 20076  def api_presence_heartbeat
 20102  def api_presence_active
 20122  def _notif_kind
 20130  def api_get_notifications
 20158  def _register_toast_identity
 20176  def _send_windows_toast
 20201  def _toast_worker
 20211  def _send_native_notification
 20227  def _send_native_notification_now
 20256  def _server_t
 20271  def _webhook_emit
 20292  def _webhook_active
 20303  def _push_notify_async
 20310  def _push_wanted
 20324  def _normalize_dedup_key
 20329  def _dedupe_notifications_once
 20358  def api_create_notification
 20400  def api_mark_notification_read
 20420  def _notif_category
 20442  def _notif_source
 20466  def api_notifications_all
 20499  def api_notifications_clear_read
 20511  def api_mark_all_notifications_read
 20530  def api_delete_notification
 20547  def _project_effective_status
 20559  def api_get_projects
 20601  def api_create_project
 20634  def api_get_project
 20680  def api_update_project
 20711  def api_delete_project
 20747  def api_restore_project
 20780  def api_add_project_files
 20814  def api_update_project_file
 20887  def _acct_redact
 20896  def _acct_log
 20902  def _acct_json_shape
 20910  def _acct_probe
 20942  def _acct_extract_list
 20960  def _acct_deep_items
 20982  def _acct_ts
 20987  def _acct_first
 20995  def _acct_norm_thingiverse
 21013  def _acct_norm_makerworld
 21040  def _acct_norm_generic
 21091  def _acct_token_for
 21112  def _acct_run_candidates
 21150  def _acct_cands
 21198  def _load_mesh_for_conversion
 21296  def _feedback_repo
 21300  def _feedback_relay
 21306  def _feedback_load
 21318  def _feedback_save
 21325  def _feedback_status
 21338  def _feedback_public
 21352  def _gh_headers
 21360  def _feedback_refresh
 21394  def _feedback_find
 21400  def api_feedback_config
 21411  def api_system_modules
 21440  def _redact_secrets
 21454  def _get_ram_info
 21480  def _printers_tech_summary
 21503  def _collect_diagnostic_info
 21587  def build_diagnostic_zip_bytes
 21603  def _log_tail_counts
 21626  def _collect_health_info
 21698  def api_diagnostic_health
 21710  def api_export_logs
 21722  def api_export_logs_native
 21755  def api_logs_tail
 21795  def api_debug_session_status
 21801  def api_debug_session_enable
 21814  def api_get_settings
 21849  def api_undo_settings
 21863  def api_save_settings
 21983  def load_changelog
 22003  def api_get_suggestions
 22064  def api_onboarding_status
 22098  def api_onboarding_dismiss
 22111  def api_changelog_latest
 22137  def api_changelog_recent
 22158  def api_changelog_seen
 22172  def _fetch_expected_sha256
 22203  def _extract_release_notes_for_lang
 22223  def get_current_app_language
 22231  def get_current_version
 22237  def _release_age_minutes
 22246  def check_for_updates
 22337  def _find_real_content_dir
 22349  def _ps_quote
 22353  def _build_windows_relay_batch
 22415  def _unix_guard_prepare
 22427  def _sh_quote
 22431  def _unix_guard_check_block
 22461  def _version_from_name
 22466  def install_update
 22771  def _update_private_dir
 22781  def _update_url_allowed
 22789  def _update_forbidden
 22803  def _update_file_sha256
 22811  def download_update
 22870  def _check_for_updates_cached
 22885  def api_check_update
 22909  def api_get_version
 22918  def api_download_update
 22946  def api_install_update
 22975  def api_update_last_failure
 22984  def api_update_last_failure_dismiss
 22991  def api_get_printers
 23012  def _extract_bed_config
 23031  def api_add_printer
 23093  def api_discover_printers
 23136  def _klipper_fetch_job_thumbnail
 23156  def api_printer_job_thumb
 23184  def api_printer_status
 23239  def api_printer_upload
 23270  def api_printer_set_brand
 23294  def api_printer_set_power
 23323  def api_printer_camera_stream
 23368  def api_edit_printer
 23455  def api_delete_printer
 23478  def _bambuddy_base
 23492  def _bambuddy_get
 23499  def _bambuddy_clean_config
 23516  def _bambuddy_printer_id
 23523  def _bambuddy_status
 23577  def api_bambuddy_printers
 23610  def api_printer_camera_bambuddy
 23642  def _resolve_printer_camera
 23796  def _ensure_v086_tables
 23839  def _printer_status_cached
 23857  def _extract_jpeg
 23866  def _grab_mjpeg_frame
 23889  def _timelapse_grab_frame
 23959  def _compute_quality_drift
 24013  def api_printer_camera
 24030  def _fetch_moonraker_total_print_hours
 24044  def _serialize_maintenance_task
 24081  def api_printer_maintenance_list
 24138  def api_printer_maintenance_create
 24177  def api_printer_maintenance_reset
 24217  def api_printer_maintenance_update
 24256  def api_printer_maintenance_delete
 24274  def api_printer_add_hours
 24300  def api_printer_maintenance_due
 24349  def _ensure_workshop_tables
 24392  def _least_loaded_printer
 24406  def _num
 24431  def _cleanup_before_exit
 24459  def _desktop_relaunch_command
 24468  def _spawn_delayed_relaunch
 24485  def api_quit_app
 24507  def api_save_cache
 24553  def _visual_ollama_opts
 24558  def _visual_local_check
 24563  def _material_ref_block
 24568  def _autofill_actual_print_time
 24606  def _sosprint_status_with_timeout
 24620  def _sosprint_printer_env_block
 24743  def api_sos_print_gcode_analyze
 24781  def api_ollama_sos_print_questions
 24897  def api_ollama_sos_print_next_question
 25120  def _prepare_sosprint_photo_b64
 25132  def _save_sosprint_conversation_photo
 25150  def api_ollama_sos_print
 25378  def _sosprint_serialize_conversation
 25417  def api_sos_print_conversations_list
 25440  def api_sos_print_conversation_get
 25449  def api_sos_print_conversation_delete
 25477  def api_sos_print_conversation_photo
 25499  def api_sos_print_conversation_add_photo
 25524  def api_sos_print_conversation_resolve
 25556  def api_sos_print_conversation_reopen
 25566  def api_ollama_semantic_search
 25686  def _analyze_mesh_for_recommendation
 25720  def _get_profile_success_stats
 25762  def _build_slim_profiles_with_history
 25774  def _resolve_recommended_profile_id
 25784  def _profile_matches_printer
 25790  def _filter_profiles_by_selection
 25802  def _find_selected_filament_profile
 25813  def _build_filament_context_note
 25831  def _format_duration_fr
 25837  def _estimate_print_seconds
 25875  def _build_process_filament_note
 25894  def api_ollama_recommend_profile
 26015  def _pack_footprints_shelf
 26050  def _pack_footprints
 26078  def _get_polygon_footprint
 26087  def _pack_polygons
 26145  def api_nesting_arrange
 26248  def api_ollama_recommend_profile_batch
 26338  def _get_spoolman_slots
 26343  def _slot_usable_g
 26352  def _slot_needs_spool_change
 26358  def _get_spool_remaining_g
 26382  def _check_restock_for_files
 26423  def api_ai_restock_check
 26435  def _get_required_weight_for_file
 26471  def _compute_estimated_cost
 26548  def _get_material_for_file
 26569  def _compute_eco_estimate
 26611  def api_eco_estimate
 26622  def _get_bambu_ams_slots
 26661  def _get_manual_filament_slots
 26721  def _tigertag_lookup_email
 26763  def _tigertag_login_throttled
 26777  def tigertag_password_login
 26843  def _tigertag_server_extra_roots
 26867  def _tigertag_studio_platform_bases
 26877  def _tigertag_studio_candidate_roots
 26905  def _tigertag_studio_scan_tokens
 26986  def tigertag_auto_detect_studio
 27068  def api_filament_spools
 27127  def _shop_site_key
 27139  def _load_ofd_shops
 27153  def _merge_ofd_shops
 27177  def load_useful_links
 27181  def _load_useful_links_base
 27202  def api_links
 27221  def _low_stock_thresholds
 27235  def _is_low_stock
 27244  def _spool_search_query
 27255  def _brand_key
 27260  def _shop_brand_aliases
 27277  def _shop_matches_brand
 27295  def _brand_shop_query
 27310  def _spool_buy_info
 27345  def api_filament_buy_links
 27386  def _prev_month
 27394  def _report_period_bounds
 27412  def _monthly_report_data
 27420  def _report_data_range
 27483  def api_report_monthly
 27502  def api_report_period
 27528  def build_report_pdf_bytes
 27610  def api_report_export
 27623  def api_report_export_native
 27657  def api_spool_report
 27714  def _model_ref_from_url
 27729  def _parse_remote_dt
 27746  def _fingerprint
 27751  def _printables_fetch_state
 27785  def _makerworld_fetch_state
 27810  def _thingiverse_fetch_state
 27830  def _insert_notification_once
 27846  def _model_updates_collect
 27866  def _thingiverse_token_for
 27880  def _check_one_model_update
 27946  def _model_updates_run
 27977  def api_model_updates_check
 27991  def api_model_updates_list
 28018  def api_model_updates_dismiss
 28039  def _append_stock_aware_warnings
 28120  def _filament_info_for_file
 28185  def _shop_norm
 28190  def _shop_tokens
 28194  def _hex_to_color_group
 28226  def _build_spool_spec
 28255  def _eval_product
 28276  def _shop_http_get
 28287  def _shop_platform
 28301  def _shop_origin
 28307  def _shop_base
 28317  def _price_str
 28325  def _shop_search_shopify
 28358  def _html_text
 28363  def _prestashop_parse_html
 28385  def _page_availability
 28397  def _shop_search_prestashop
 28445  def _shop_search_woocommerce
 28470  def _check_shop
 28502  def load_filament_shops
 28515  def _search_spool_in_shops
 28644  def api_filament_shop_availability
 28658  def api_filament_low_stock
 28718  def _restock_threshold_g
 28726  def _restock_key
 28730  def _restock_collect_spools
 28775  def _restock_forecast_days
 28783  def _forecast_daily_use
 28822  def api_filament_restock
 28891  def api_filament_restock_flag
 28918  def api_filament_restock_snooze
 28945  def _bed_fit
 28963  def _append_bed_fit_warnings
 29017  def api_pre_print_check
 29110  def api_filament_compatibility
 29180  def _slot_matches_material
 29192  def api_filament_printable_files
 29242  def api_filament_printable_now
 29315  def api_list_tigertag_spools
 29363  def _spool_import_norm
 29369  def _spool_import_color_hex
 29394  def _spool_import_read_table
 29432  def _spool_import_to_float
 29445  def _spool_import_cell_text
 29455  def _spool_import_parse
 29522  def api_manual_spools_import_preview
 29544  def api_manual_spools_import
 29587  def _consume_filament_slot
 29610  def get_local_ip
 29660  def api_slicers_installed
 29674  def api_slicers_discover
 29708  def api_slicers_discover_decline
 29716  def pwa_manifest
 29751  def api_network_info
 29761  def api_ping
 29789  def get_remote_state
 29794  def _set_remote_state
 29799  def _get_cloudflared_path
 29832  def start_remote_access
 29935  def restart_remote_access
 29941  def _kill_orphan_cloudflared
 29964  def stop_remote_access
 29984  def api_qrcode
 30054  def api_remote_access
 30064  def api_remote_access_toggle
 30086  def _remote_start_kwargs
 30094  def _normalize_custom_remote_url
 30122  def api_remote_access_custom
 30144  def api_remote_access_disable_custom
 30161  def api_remote_access_configure
 30189  def api_remote_access_disable_fixed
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
| `modules/open_filament_db.py` | 342 | Stellio — catalogue Open Filament Database (OFD) | `/api/ofd/status`, `/api/ofd/refresh`, `/api/ofd/import-file`, `/api/ofd/search` … (+2) |
| `modules/openprinttag.py` | 817 | Stellio — OpenPrintTag (étiquettes NFC de bobines, standard ouvert de Prusa Research, licence MIT) | `/api/openprinttag/decode`, `/api/openprinttag/import`, `/api/openprinttag/export/<int:spool_id>`, `/api/openprinttag/aux` |
| `modules/part_dossier.py` | 143 | Stellio — fiche pièce (1.1.7) : tout ce que Stellio sait d'un modèle, sur une seule page. | `/api/part-dossier` |
| `modules/plugin_host.py` | 503 | Stellio — plugins intégrés (1.1.7). | — |
| `modules/plugin_security.py` | 474 | Stellio — durcissement des plugins externes (1.1.8) : signature, audit automatique, restrictions. | `/api/plugins/security` |
| `modules/plugins.py` | 1168 | Stellio — plugins et SDK (1.1.7). | `/api/plugins`, `/api/plugins/features`, `/api/plugins/install`, `/api/plugins/log` … (+7) |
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
| `modules/slicer_profiles.py` | 413 | Stellio — profils de slicer (import, affectation, détection automatique, synchronisation) | `/api/slicer-profiles`, `/api/slicer-profiles/import`, `/api/slicer-profiles/import-json`, `/api/slicer-profiles/<profile_id>/printer` … (+4) |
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
| `interface/filament_tags.js` | 197 |
| `interface/index.html` | 6017 |
| `interface/loginlog.js` | 38 |
| `interface/management.js` | 371 |
| `interface/paged.js` | 217 |
| `interface/planning.js` | 248 |
| `interface/script.js` | 30107 |
| `interface/style.css` | 11387 |
| `interface/suite.js` | 1562 |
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
  2961  page-repair
  3027  page-trace
  3036  page-plugin-view
  3040  page-plugins
  3047  page-suite
  3054  page-planning
  3089  modal-planning-settings
  3096  page-bigprint
  3212  page-converter
  3288  page-sosprint
  3563  page-acct-likes
  3573  page-acct-creations
  3583  page-printers
  3598  page-resin
  3601  page-spoolman
  3801  modal-select-type
  3823  modal-backup-options
  3874  modal-local-manual
  3900  modal-smb
  3945  modal-nfs
  3982  modal-slicer-import-assign
  4001  modal-slicer
  4057  modal-merge3mf
  4095  modal-nesting
  4154  modal-confirm
  4172  modal-3d-viewer
  4235  modal-partners
  4247  modal-feedback-code
  4279  modal-feedback-code-view
  4296  modal-feedback
  4374  modal-about
  4442  modal-trash
  4466  modal-journal
  4491  modal-shortcuts
  4531  modal-source-types
  4560  modal-rename-source
  4584  modal-filters
  4728  modal-tag-manager
  4778  modal-bulk-tag
  4808  modal-download
  5019  modal-add-remote-instance
  5054  modal-add-printer
  5331  modal-already-printed
  5364  modal-file-actions
  5485  modal-file-metadata
  5495  modal-print-photos
  5527  modal-photo-source
  5550  modal-share-file
  5587  modal-move-file
  5616  modal-delete-file
  5634  modal-rename-file
  5656  modal-split-plates
  5694  modal-duplicates
  5729  modal-qrcode-remote
  5782  modal-qrcode-apk
  5828  modal-whats-new
  5859  modal-bulk-rename
  5930  modal-repair-diff
  5995  modal-bp-picker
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
 14391  renderSosprintGcode
 14414  clearSosprintGcode
 14421  setSosprintGcode
 14426  analyzeSosprintGcode
 14466  loadSosprintProfiles
 14490  onSosprintProfileChange
 14506  onSosprintProfileStateChange
 14510  setSosprintPrintSettings
 14542  setSosprintPhoto
 14568  clearSosprintPhoto
 14640  runSosprintDiagnosis
 14785  renderSosprintSuspects
 14814  renderSosprintQuestionStep
 14842  resetSosprintInvestigation
 14852  resetSosprintResolveBox
 14978  loadSosprintHistory
 15027  resumeSosprintConversation
 15092  deleteSosprintConversation
 15296  getSpoolmanUrl
 15307  loadSpoolmanPage
 15375  loadSpoolmanServer
 15411  loadManualSpoolInventory
 15445  _manualSpoolFilterValue
 15453  _manualSpoolFilterState
 15462  _populateManualSpoolFilterOptions
 15482  _applyManualSpoolFiltersAndSort
 15506  _bindManualSpoolFilterListeners
 15532  renderManualSpoolGrid
 15540  _renderManualSpoolCards
 15634  openSpoolInventoryModal
 15717  saveSpoolInventoryEntry
 15752  openSpoolImportModal
 15785  previewSpoolImport
 15821  confirmSpoolImport
 15843  toggleArchiveManualSpool
 15856  deleteManualSpoolFromInventory
 15873  _tf
 15879  applyRoleUI
 15899  _extrasGetPrinters
 15908  _extrasPrinterOptions
 15913  _extrasNumInput
 15917  _initSpoolDetailExtras
 15933  _extrasFmtDate
 15937  _loadSpoolDrying
 15948  _dryPost
 15962  _renderSpoolDrying
 16035  _calibSummary
 16047  _loadSpoolCalib
 16060  _renderSpoolCalib
 16120  _loadSlicerCalibBox
 16149  _partCatLabel
 16154  openPartsModal
 16184  loadParts
 16232  _partsShowForm
 16267  _maintenancePartOptions
 16276  _maintenancePartOptionsHtml
 16282  _refreshMaintenancePartSelect
 16288  _handleMaintenanceResetPart
 16298  checkPartsLowAlerts
 16312  checkDryingDueAlerts
 16327  checkStellioExtrasAlerts
 16334  loadGuests
 16372  loadAccounts
 16388  createAccount
 16413  createGuest
 16431  _prePrintWarningHtml
 16456  _pushShowProviderFields
 16461  loadPushSettings
 16476  _collectPushSettings
 16486  savePushSettings
 16494  testPush
 16504  _collectMqttSettings
 16520  loadMqttSettings
 16540  refreshMqttStatus
 16552  saveMqttSettings
 16560  testMqtt
 16578  _reportFmtGrams
 16579  _reportFmtHours
 16580  _reportDelta
 16592  _reportTitle
 16596  _reportLoadFreq
 16599  _reportSaveFreq
 16601  _reportIso
 16602  _reportParseIso
 16604  _reportModel
 16630  _reportPeriodLabel
 16646  openMonthlyReport
 16696  _reportShift
 16708  loadReport
 16745  exportReportCsv
 16758  exportReport
 16796  _loadSpoolReport
 16832  loadModelUpdates
 16852  _renderModelUpdates
 16904  autoCheckModelUpdates
 16920  _detailFromSpoolman
 16945  _detailFromManual
 16964  _detailFromTigerTag
 16986  _typicalTempsFor
 16991  showSpoolDetailPopup
 17101  renderSpoolmanGrid
 17154  updateAccountBadge
 17170  showAccountKeyConfigured
 17176  showAccountKeyInput
 17197  saveAccountKey
 17222  nexprintBrowserLogin
 17268  platformBrowserLogin
 17318  makerWorldStep1
 17348  makerWorldStep2
 17370  makerWorldReset
 17380  makerWorldShowLogin
 17388  makerWorldOnConnected
 17405  makerWorldDisconnect
 17421  tigerTagAutoDetectStudio
 17447  tigerTagPasswordLogin
 17476  loadTigerTagStudioDir
 17485  saveTigerTagStudioDir
 17516  tigerTagOnConnected
 17528  tigerTagShowLogin
 17536  tigerTagDisconnect
 17553  loadTigerTagSpools
 17572  startTigerTagAutoRefresh
 17587  _materialRank
 17602  _materialSections
 17624  _observeMaterialGrid
 17635  _fitMaterialBodies
 17669  _spoolGroupKey
 17673  _spoolGroupBadge
 17681  _openSpoolGroupPopup
 17707  _deleteSpoolFromGroup
 17723  renderTigerTagGrid
 17774  loadAccountBadges
 17821  setupNavDragAndDrop
 17858  getNavOrderFromList
 17861  applyNavOrderToSidebar
 17869  applyNavOrderToList
 17877  onNavOrderChanged
 17891  loadNavOrder
 17914  setupEventListeners
 17975  loadSecurityQuestionFor
 18056  showRecoveryCodeModal
 18116  updateHeaderVisibilityForPage
 18153  resetGlobalSearch
 18218  openMobileSidebar
 18223  closeMobileSidebar
 18228  toggleMobileSidebar
 18258  setPluginUpdatesBadge
 18270  refreshPluginUpdatesBadge
 18284  _pluginsSeenGet
 18287  setPluginNewBadge
 18295  _pluginsCheckNew
 18301  markPluginsSeen
 18315  applyLibraryView
 18375  _uploadDroppedFiles
 18412  window.__stellioHandleDroppedPaths
 18566  handleFilePicker
 18601  rebuildFilteredFiles
 18632  _photoErr
 18643  _photoResize
 18651  _photoRefreshIndex
 18673  window._photoIndexCtl
 18678  window.openPhotoSearch
 18739  cancelSemanticSearch
 18761  isSemanticQuery
 18769  setSearchMode
 18794  runSemanticSearch
 18871  handleSearchInput
 18920  clearSearchInput
 18932  getRecentSearches
 18940  saveRecentSearch
 18949  removeRecentSearch
 18954  clearRecentSearches
 18958  renderRecentSearchesDropdown
 18996  setupRecentSearches
 19025  openMobileSearch
 19030  closeMobileSearch
 19038  toggleNavItem
 19129  _openInPcSlicer
 19151  _confirmSendToSlicer
 19312  window.selectFolderFiles
 19329  updateFolderSelectionBar
 19350  window.sendFolderSelectionToSlicer
 19360  window.clearFolderSelection
 19371  window.testFolderFiles
 19372  window.testBatchSend
 19373  window.testBatchPreview
 19391  loadRepairFiles
 19412  _repairCountLabel
 19416  updateRepairHero
 19433  renderRepairFiles
 19451  scanUnanalyzedFiles
 19501  updateRepairBadge
 19509  showRepairDiff
 19554  window.repairFile
 19599  window.repairAndRegenThumb
 19648  loadConverterFiles
 19663  getConverterFilteredList
 19678  renderConverterFiles
 19710  window.toggleConverterFileSelection
 19718  updateConverterActionState
 19740  window.convertSingleFile
 20123  checkPrinterCompatibility
 20159  displayCompatibilityIndicator
 20209  window.addPrinter
 20304  window.loadBambuddyPrinters
 20325  window.editPrinter
 20393  window.loadStats
 20512  _getRatingReasonLabels
 20524  _renderHistoryCostBadge
 20538  toggleCostEditor
 20561  saveHistoryCost
 20597  _renderHistoryRatingBlock
 20620  _resetHistoryRating
 20635  toggleFailureReasonPicker
 20649  _onFailureReasonChange
 20662  confirmFailureRating
 20672  rateHistoryEntry
 20694  _populateHistoryPlatformFilter
 20707  window.applyHistoryFilters
 20711  window.resetHistoryFilters
 20723  _historyFilterParams
 20736  _historyWeekLabel
 20747  _renderHistoryPager
 20760  window.historyGoToWeek
 20766  window.loadHistory
 20881  _refreshHistoryDay
 20890  _historyTraceChip
 20898  _historyTraceButton
 20906  window.toggleHistoryDay
 20914  _checkHistoryFileExists
 20924  window.viewHistoryFile
 20932  window.reprintHistoryFile
 20941  loadDownloadHistory
 20987  _blinkFileCard
 21007  _resolveLibraryPath
 21017  window.goToFileInLibrary
 21085  window.clearDownloadHistory
 21097  window.deleteHistoryEntry
 21111  window.clearAllHistory
 21128  loadPrinters
 21139  formatDuration
 21149  renderPrinters
 21203  _setupPrinterCardCameras
 21221  _startPrinterCardCamera
 21238  _stopPrinterCardCamera
 21251  _isResin
 21252  _printerOfflineLogoHtml
 21258  _setPrinterCardOffline
 21279  stopAllPrinterCardCameras
 21285  _costElecLabel
 21287  getPrinterIcon
 21295  _renderSpoolChips
 21322  _miniWidgetSuppressed
 21326  _applyMiniWidgetVisibility
 21338  _updateMiniPrinterWidget
 21365  window.dismissMiniPrinterWidget
 21371  window._openMiniWidgetTarget
 21381  _normalizePrintJobName
 21391  _findLibraryFileForPrintJob
 21406  _printJobThumbError
 21412  _updatePrinterCardJob
 21443  initAccountCardsCollapsible
 21472  refreshAllPrinters
 21559  _checkMaintenanceBadge
 21582  openMaintenanceModal
 21731  renderMaintenanceBrandRecommendations
 21754  onMaintenanceBrandChange
 21770  quickAddRecommendedTask
 21787  loadMaintenanceTasks
 21815  renderMaintenanceTasks
 21858  toggleEditMaintenanceTask
 21882  saveMaintenanceTaskEdit
 21906  addMaintenanceTask
 21930  resetMaintenanceTask
 21944  deleteMaintenanceTask
 21958  addManualHours
 21980  startMaintenanceDueChecker
 21986  checkMaintenanceDueGlobal
 22003  showMaintenanceAlertPopup
 22027  checkLowStockOnStartup
 22039  showLowStockToast
 22075  showLowStockListPopup
 22109  _openShopUrl
 22113  showLowStockShopPopup
 22251  openPrinterMonitor
 22275  initMonitorUI
 22337  fetchAndUpdateMonitor
 22344  updateMonitorUI
 22419  _formatPrinterFinishedAt
 22432  loadPrinterCamera
 22466  closePrinterMonitor
 22480  renderTempRow
 22489  refreshPrinterStatus
 22494  deletePrinter
 22512  window.openAddPrinterModal
 22529  _printerTypeLabel
 22534  window.discoverPrinters
 22574  window.applyDiscoveredPrinter
 22600  window.togglePrinterFields
 22649  window.manualCheckUpdate
 22984  window.showQuitConfirmation
 23031  loadAppVersion
 23057  onDiagnosticAccordToggle
 23072  refreshDebugSessionStatus
 23086  enableDebugSessionAndRestart
 23114  startDiagnosticConsolePoll
 23124  stopDiagnosticConsolePoll
 23130  pollDiagnosticConsole
 23165  _journalFolder
 23171  openJournalModal
 23177  loadJournal
 23208  undoJournalEntry
 23220  _loadDashboardHealth
 23241  openHealthAlertsPopup
 23275  _trashKindLabel
 23279  _trashLeft
 23285  _trashSub
 23294  _fetchTrashItems
 23303  _updateTrashBadge
 23309  refreshTrashBadge
 23315  showTrashedToast
 23330  _loadDashboardTrash
 23350  _trashRefreshViews
 23359  restoreTrashItem
 23375  window.restoreTrashBatch
 23377  purgeTrashItem
 23390  emptyTrash
 23403  saveTrashRetention
 23411  openTrashModal
 23417  loadTrashModal
 23446  _loadDashboardChangelog
 23466  _healthDuration
 23471  _healthRows
 23493  refreshDiagnosticHealth
 23514  copyDiagnosticHealth
 23532  cancelIntegrityCheck
 23538  cancelThumbQueue
 23550  clearDiagnosticConsole
 23556  exportDiagnosticLogs
 25508  _applyCostSpoolSelection
 25520  _applyCostPrinterSelection
 26413  _isHiddenPlatePath
 26417  projectFileThumb
 26428  window.openProjectFile3D
 26443  window.openProjectFileInSlicer
 26449  refreshProjectsViews
 26458  _pickerShowError
 26464  _pickerClearError
 26476  renderProjectsGrid
 26512  window.setProjectsFilter
 26519  loadProjects
 26539  renderProjectCard
 26573  window.openProjectFormModal
 26617  window.saveProjectForm
 26655  window.deleteProjectConfirm
 26669  window.openProjectDetailModal
 26693  _gcodeItemHtml
 26723  window.openProjectGcodeInSlicer
 26736  window.downloadProjectGcode
 26762  _projectGcodeSectionHtml
 26775  window.uploadProjectGcodes
 26796  window.openFileGcodesModal
 26818  _renderFileGcodes
 26836  window.uploadFileGcodes
 26857  window.deleteFileGcode
 26867  window.saveProjectGcodeNotes
 26875  window.deleteProjectGcode
 26884  refreshProjectDetail
 26938  _scheduleProjectDetailRefresh
 26967  window.updateProjectFileQty
 26987  window.setProjectFileNeeded
 27002  window.removeProjectFile
 27016  window.openProjectFilePicker
 27023  window.openAddToProjectModal
 27102  window.openProjectFormForFile
 27109  window.confirmAddFileToProjects
 27129  window.confirmAddFilesToProject
 27150  window.openSelectionProjectModal
 27183  window.selectionOpenNewProject
 27190  window.selectionOpenExistingProjectList
 27219  window.confirmSendSelectionToProjects
 27241  _detectMobileBrowserContext
 27256  _renderPwaBrowserHint
 27288  window.openRemoteQRModal
 27294  window.openApkQRModal
 27316  window.copyApkDownloadUrl
 27327  window.setQrFormat
 27339  _loadQrCode
 27372  window.toggleRemoteAccessEnabled
 27399  window.loadRemoteAccess
 27478  window.saveFixedRemoteAccess
 27510  window.disableFixedRemoteAccess
 27531  window.saveCustomRemoteAccess
 27564  window.disableCustomRemoteAccess
 27585  window.copyRemoteUrl
 27728  suggestBedSize
 27738  applyBedSizeSuggestion
 27765  _reportRoundRect
 27769  _reportFit
 27775  _reportLoadImage
 27783  _renderPrintReportCanvas
 27875  window.openPrintReport
 27935  _workshopStatusInfo
 27942  _workshopTileHtml
 27969  _workshopRefresh
 27991  _workshopTick
 27995  _workshopKeepAwake
 27998  window.openWorkshopMode
 28055  window.onPrinterMeterKindChange
 28068  _collectMeterConfig
 28081  _fillMeterFields
 28094  window.testPrinterMeter
 28125  _refreshMeters
 28142  _startMeterPolling
 28147  window.openEnergyModal
 28167  _renderEnergy
 28200  window.deleteEnergySession
 28209  _fmtBytes
 28210  window.openTimelapseModal
 28230  _renderTimelapseList
 28265  window.saveTimelapseInterval
 28273  window.deleteTimelapse
 28281  loadTimelapsesPage
 28310  window.openStatusLinksModal
 28379  _acctCollapsedState
 28380  _acctSaveCollapsed
 28381  _acctResetOpen
 28383  refreshAcctModelsNav
 28410  _acctDate
 28416  _acctCard
 28444  loadAcctModels
 28490  _acctDestPopup
 28567  _acctDownloadUrls
 28629  runAcctDiagnostic
 28653  loadPrintablesAccount
 28665  savePrintablesAccount
 28678  disconnectPrintables
 28688  exportSpoolTag
 28701  _ofdLoadStatus
 28725  _ofdSearch
 28751  _ofdAdd
 28766  _ofdRefresh
 28778  _ofdImportFile
 28793  _optPick
 28812  _optImport
 28827  _ofdTab
 28838  openFilamentCatalogModal
 29024  _fetchPrintedFiles
 29030  _printedBaseName
 29031  _printedBadges
 29038  _printedWhen
 29043  removePrintedFile
 29059  loadPrintedPage
 29066  renderPrintedPage
 29110  _loadDashboardPrinted
 29201  runMerge3mf
 29277  _refreshLicenseBadge
 29291  _initLicenseBadge
 29386  _getUsageProfile
 29387  applyUsageProfile
 29571  window.StellioServerSlice
 29717  window.StellioExt
 30069  _collapseAllSections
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
| `de.json` | 4321 |
| `en.json` | 4321 |
| `es.json` | 4321 |
| `fr.json` | 4321 |
| `it.json` | 4321 |
| `ja.json` | 4321 |
| `pt.json` | 4321 |
| `zh.json` | 4321 |

## 8. Autres dossiers

| Dossier | Contenu | Fichiers |
|---|---|---|
| `tests/` | tests Pytest (API, navigateur avec Playwright) et vérifications du relais en Node (`*.mjs`) | 142 |
| `tools/` | outils de maintenance (génération de cartes, signature de plugins, notes de version, démarrage à blanc) | 450 |
| `sdk/` | SDK Python et JavaScript de l'API publique | 15 |
| `browser-extension/` | extension « Envoyer vers Stellio » (Chrome, Edge, Firefox) | 9 |
| `relay/` | relais Cloudflare Worker des signalements (issues GitHub) et nettoyage des pièces jointes | 5 |
| `apk-src/` | application Android compagnon (Java) | 22 |
| `packaging/` | lanceur et fichiers de construction des installateurs | 3 |
| `docs/` | documentation (architecture, sécurité, API, plugins, confidentialité, traductions du README) | 265 |
| `.github/` | workflows de construction, de signature et de publication | 14 |

Tests : 131 fichiers `tests/test_*.py`. Instantané des routes : `docs/routes.json` (`python tests/route_contract.py --update` après un ajout de route).
