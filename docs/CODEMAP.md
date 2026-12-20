# CODEMAP — Stellio v1.4.3

Carte de navigation du code, **générée** par `tools/gen_codemap.py` (numéros de ligne exacts pour cette version). Ne pas la modifier à la main : relancer le script. L'ancienne carte rédigée à la main (jusqu'à la 1.0.7, numéros de ligne périmés) est conservée dans `docs/CODEMAP-historique.md`.

## 1. Vue d'ensemble

| Élément | Fichier | Lignes |
|---|---|---|
| Serveur Flask (routes, base SQLite, services) | `main.py` | 31024 |
| Interface (une seule page) | `interface/index.html` | 6070 |
| Logique de l'interface | `interface/script.js` | 30238 |
| Styles | `interface/style.css` | 11519 |

- Version : `CURRENT_VERSION = "1.4.3"` (`main.py` l.22057).
- Pas de framework front : les pages sont des `<div class="page" id="page-*">` affichées/masquées, les fenêtres ont l'id `modal-*`.
- Toutes les chaînes de l'interface passent par l'i18n (`languages/*.json`, `data-i18n` / `I18N.t`).

## 2. `main.py` — routes

| Ligne | Méthodes | Chemin | Fonction |
|---|---|---|---|
| 6112 | POST | `/api/csp-report` | `api_csp_report` |
| 9596 | POST | `/api/files/analyze` | `api_analyze_file` |
| 9688 | GET | `/` | `index` |
| 9688 | GET | `/index.html` | `index` |
| 9693 | GET | `/script.js` | `ui_script` |
| 9698 | GET | `/paged.js` | `ui_paged_script` |
| 9703 | GET | `/v113.js` | `ui_v113_script` |
| 9709 | GET | `/planning.js` | `ui_planning_script` |
| 9716 | GET | `/suite.js` | `suite_js` |
| 9721 | GET | `/assistant.js` | `ui_assistant_script` |
| 9726 | GET | `/api_tokens.js` | `ui_api_tokens_script` |
| 9731 | GET | `/loginlog.js` | `ui_loginlog_script` |
| 9736 | GET | `/trace.js` | `ui_trace_script` |
| 9740 | GET | `/management.js` | `ui_management_script` |
| 9744 | GET | `/filament_tags.js` | `ui_filament_tags_script` |
| 9749 | GET | `/style.css` | `ui_style` |
| 9754 | GET | `/sw.js` | `ui_service_worker` |
| 9814 | GET | `/api/auth/first-launch` | `api_first_launch` |
| 9870 | POST | `/api/auth/register` | `api_register` |
| 9926 | POST | `/api/auth/login` | `api_login` |
| 9974 | POST | `/api/auth/logout` | `api_logout` |
| 9981 | GET | `/api/auth/me` | `api_me` |
| 10001 | POST | `/api/auth/first-login` | `api_first_login` |
| 10039 | GET | `/api/auth/accounts` | `api_accounts_list` |
| 10055 | POST | `/api/auth/accounts` | `api_accounts_create` |
| 10092 | GET | `/api/auth/guests` | `api_guests_list` |
| 10107 | POST | `/api/auth/guests` | `api_guests_create` |
| 10131 | PUT | `/api/auth/guests/<int:guest_id>` | `api_guests_update` |
| 10152 | DELETE | `/api/auth/guests/<int:guest_id>` | `api_guests_delete` |
| 10168 | GET | `/api/auth/security-question` | `api_get_security_question` |
| 10186 | POST | `/api/auth/recovery-code/regenerate` | `api_regenerate_recovery_code` |
| 10206 | POST | `/api/auth/reset-with-recovery` | `api_reset_with_recovery` |
| 10253 | GET | `/api/app-config` | `api_app_config` |
| 10263 | GET | `/api/sources` | `api_get_sources` |
| 10342 | GET | `/api/sources/status` | `api_sources_status` |
| 10396 | GET | `/api/sources/suggestions` | `api_source_suggestions` |
| 10448 | POST | `/api/sources` | `api_add_source` |
| 10490 | POST | `/api/sources/drop` | `api_add_sources_from_drop` |
| 10561 | POST | `/api/files/upload-drop` | `api_upload_dropped_files` |
| 10641 | PUT | `/api/sources/<int:source_id>` | `api_update_source` |
| 10694 | DELETE | `/api/sources/<int:source_id>` | `api_delete_source` |
| 10768 | GET | `/api/accounts` | `api_get_accounts` |
| 10786 | GET | `/api/accounts/<platform>` | `api_get_account` |
| 10809 | GET | `/api/accounts/<platform>/key` | `api_get_account_key` |
| 10833 | POST | `/api/accounts/thingiverse/validate` | `validate_thingiverse_account` |
| 10920 | POST | `/api/accounts` | `api_save_account` |
| 11098 | POST | `/api/accounts/nexprint/browser-login` | `api_nexprint_browser_login` |
| 11181 | GET | `/api/accounts/nexprint/browser-login/status` | `api_nexprint_browser_login_status` |
| 11353 | POST | `/api/accounts/<platform>/browser-login` | `api_platform_browser_login` |
| 11460 | GET | `/api/accounts/<platform>/browser-login/status` | `api_platform_browser_login_status` |
| 11469 | POST | `/api/accounts/printables` | `api_save_printables_account` |
| 11493 | DELETE | `/api/accounts/<platform>` | `api_delete_account` |
| 11567 | GET | `/api/file/mesh` | `api_file_mesh` |
| 11706 | GET | `/api/file/plate-count` | `api_file_plate_count` |
| 11943 | POST | `/api/files/split-plates` | `api_split_plates` |
| 12022 | GET | `/api/files/split-plates/<job_id>` | `api_split_plates_status` |
| 12033 | POST | `/api/files/split-plates/<job_id>/cancel` | `api_split_plates_cancel` |
| 12191 | POST | `/api/ui/activity` | `api_ui_activity` |
| 12200 | GET | `/api/thumb` | `api_get_thumb` |
| 12375 | GET | `/api/thumb/failures` | `api_thumb_failures` |
| 12387 | POST | `/api/thumb/check` | `api_check_thumb` |
| 12530 | GET | `/api/journal` | `api_journal_list` |
| 12560 | POST | `/api/journal/undo` | `api_journal_undo` |
| 12603 | POST | `/api/thumb/cancel` | `api_thumb_cancel` |
| 12629 | GET | `/api/thumb/progress` | `api_thumb_progress` |
| 12668 | POST | `/api/thumb/pause` | `api_thumb_pause` |
| 12679 | GET | `/api/thumb/summary` | `api_thumb_summary` |
| 12689 | POST | `/api/thumb/generate-now` | `api_generate_thumb_now` |
| 12728 | POST | `/api/thumb/regen-batch` | `api_regen_thumb_batch` |
| 12769 | POST | `/api/analysis/run` | `api_analysis_run` |
| 12777 | POST | `/api/files/analyze-now` | `api_analyze_now` |
| 12789 | GET | `/api/tags` | `api_get_tags` |
| 12801 | POST | `/api/tags` | `api_create_tag` |
| 12825 | PUT | `/api/tags/<int:tag_id>` | `api_update_tag` |
| 12850 | DELETE | `/api/tags/<int:tag_id>` | `api_delete_tag` |
| 12868 | POST | `/api/tags/restore` | `api_restore_tag` |
| 12893 | POST | `/api/files/tags` | `api_assign_tags` |
| 12921 | POST | `/api/files/tags/bulk-add` | `api_assign_tags_bulk_add` |
| 13676 | GET | `/api/files/print-columns` | `api_file_print_columns` |
| 13798 | GET | `/api/files/summary` | `api_files_summary` |
| 13827 | POST | `/api/files/lookup` | `api_files_lookup` |
| 13859 | GET | `/api/files` | `api_get_files` |
| 14063 | GET | `/api/files/changes` | `api_check_changes` |
| 14103 | POST | `/api/files/invalidate-cache` | `api_invalidate_cache_route` |
| 14109 | GET | `/api/scan/status` | `api_scan_status` |
| 14115 | GET | `/api/scan/delta` | `scan_delta` |
| 14137 | POST | `/api/files/share` | `api_create_share_link` |
| 14173 | GET | `/api/slicer-fetch/<token>/<path:fname>` | `slicer_fetch_file` |
| 14205 | GET | `/share/<token>` | `download_shared_file` |
| 14252 | GET | `/api/peer/handshake` | `api_peer_handshake` |
| 14262 | POST | `/api/peer/receive-file` | `api_peer_receive_file` |
| 14501 | POST | `/api/files/open-with` | `api_open_file_with` |
| 14540 | GET | `/api/files/exists` | `api_file_exists` |
| 14598 | POST | `/api/files/restore-batch` | `api_restore_trash_batch` |
| 14679 | POST | `/api/files/rename` | `api_rename_file` |
| 14748 | GET | `/api/files/duplicates` | `api_find_duplicates` |
| 14862 | GET | `/api/files/duplicates/similar` | `api_find_similar_duplicates` |
| 14959 | GET | `/api/stats` | `api_get_stats` |
| 15101 | GET | `/api/print-history` | `api_get_print_history` |
| 15206 | DELETE | `/api/print-history/<int:entry_id>` | `api_delete_print_history` |
| 15224 | DELETE | `/api/print-history/clear` | `api_clear_print_history` |
| 15264 | POST | `/api/print-history/manual` | `api_manual_print_history` |
| 15364 | GET | `/api/printed-files` | `api_printed_files` |
| 15388 | DELETE | `/api/print-history/by-file` | `api_print_history_delete_by_file` |
| 15453 | POST | `/api/print-history/sent` | `api_print_history_mark_sent` |
| 15482 | GET | `/api/print-history/by-file` | `api_print_history_by_file` |
| 15514 | POST | `/api/print-history/<int:entry_id>/rate` | `api_rate_print_history` |
| 15555 | POST | `/api/print-history/<int:entry_id>/cost` | `api_set_print_history_cost` |
| 15599 | GET | `/api/print-photos` | `api_get_print_photos` |
| 15629 | POST | `/api/print-photos` | `api_add_print_photo` |
| 15681 | GET | `/api/print-photos/<int:photo_id>/image` | `api_get_print_photo_image` |
| 15700 | PATCH | `/api/print-photos/<int:photo_id>` | `api_update_print_photo` |
| 15718 | DELETE | `/api/print-photos/<int:photo_id>` | `api_delete_print_photo` |
| 15739 | POST | `/api/browse-folder` | `api_browse_folder` |
| 15761 | POST | `/api/files/move` | `api_move_file` |
| 15855 | POST | `/api/files/decompress` | `api_decompress_archive` |
| 15920 | POST | `/api/archive/extract-entry` | `api_archive_extract_entry` |
| 15959 | POST | `/api/files/cleanup-archive` | `api_cleanup_archive` |
| 16922 | POST | `/api/slicer/pre-slice-estimate` | `api_request_slice_estimate` |
| 16967 | GET | `/api/slicer/pre-slice-estimate` | `api_get_slice_estimate` |
| 17256 | GET | `/api/slicer/process-profiles` | `api_slicer_process_profiles` |
| 17289 | POST | `/api/slicer/send` | `api_send_to_slicer` |
| 17502 | POST | `/api/slicer/send-batch` | `api_slicer_send_batch` |
| 17612 | POST | `/api/picker/folder` | `api_pick_folder` |
| 17632 | POST | `/api/picker/file` | `api_pick_file` |
| 17657 | POST | `/api/test-connection` | `api_test_connection` |
| 17753 | POST | `/api/download/create-folder` | `api_create_download_folder` |
| 17915 | GET | `/api/download/progress/<int:download_id>` | `api_download_progress` |
| 17930 | POST | `/api/download/cancel/<int:download_id>` | `api_download_cancel` |
| 18470 | POST | `/api/accounts/makerworld/login` | `makerworld_login_step1` |
| 18503 | POST | `/api/accounts/makerworld/verify` | `makerworld_login_step2` |
| 18532 | DELETE | `/api/accounts/makerworld/disconnect` | `makerworld_disconnect` |
| 19068 | POST | `/api/download/preview` | `api_download_preview` |
| 19113 | POST | `/api/download` | `api_download_file` |
| 19865 | GET | `/api/download-history` | `api_get_download_history` |
| 19884 | DELETE | `/api/download-history/clear` | `api_clear_download_history` |
| 19900 | GET | `/api/file/data` | `api_get_file_data` |
| 19956 | GET | `/api/model-notes` | `api_model_notes_get` |
| 19971 | PUT | `/api/model-notes` | `api_model_notes_put` |
| 19996 | GET | `/api/favorites` | `api_get_favorites` |
| 20016 | POST | `/api/favorites` | `api_toggle_favorite` |
| 20054 | GET | `/api/print-queue` | `api_get_print_queue` |
| 20072 | POST | `/api/print-queue` | `api_add_to_print_queue` |
| 20107 | DELETE | `/api/print-queue` | `api_remove_from_print_queue` |
| 20130 | POST | `/api/print-queue/reorder` | `api_reorder_print_queue` |
| 20154 | POST | `/api/presence/heartbeat` | `api_presence_heartbeat` |
| 20180 | GET | `/api/presence/active` | `api_presence_active` |
| 20208 | GET | `/api/notifications` | `api_get_notifications` |
| 20436 | POST | `/api/notifications` | `api_create_notification` |
| 20478 | POST | `/api/notifications/<int:notif_id>/read` | `api_mark_notification_read` |
| 20544 | GET | `/api/notifications/all` | `api_notifications_all` |
| 20577 | POST | `/api/notifications/clear-read` | `api_notifications_clear_read` |
| 20589 | POST | `/api/notifications/read-all` | `api_mark_all_notifications_read` |
| 20608 | DELETE | `/api/notifications/<int:notif_id>` | `api_delete_notification` |
| 20637 | GET | `/api/projects` | `api_get_projects` |
| 20679 | POST | `/api/projects` | `api_create_project` |
| 20712 | GET | `/api/projects/<int:project_id>` | `api_get_project` |
| 20758 | PUT | `/api/projects/<int:project_id>` | `api_update_project` |
| 20789 | DELETE | `/api/projects/<int:project_id>` | `api_delete_project` |
| 20825 | POST | `/api/projects/restore` | `api_restore_project` |
| 20858 | POST | `/api/projects/<int:project_id>/files` | `api_add_project_files` |
| 20892 | PUT | `/api/projects/<int:project_id>/files` | `api_update_project_file` |
| 21478 | GET | `/api/feedback/config` | `api_feedback_config` |
| 21489 | GET | `/api/system/modules` | `api_system_modules` |
| 21776 | GET | `/api/diagnostic/health` | `api_diagnostic_health` |
| 21788 | GET | `/api/logs/export` | `api_export_logs` |
| 21800 | POST | `/api/logs/export-native` | `api_export_logs_native` |
| 21833 | GET | `/api/logs/tail` | `api_logs_tail` |
| 21873 | GET | `/api/debug/session` | `api_debug_session_status` |
| 21879 | POST | `/api/debug/enable` | `api_debug_session_enable` |
| 21892 | GET | `/api/settings` | `api_get_settings` |
| 21927 | POST | `/api/settings/undo` | `api_undo_settings` |
| 21941 | POST | `/api/settings` | `api_save_settings` |
| 22081 | GET | `/api/suggestions` | `api_get_suggestions` |
| 22142 | GET | `/api/onboarding/status` | `api_onboarding_status` |
| 22176 | POST | `/api/onboarding/dismiss` | `api_onboarding_dismiss` |
| 22189 | GET | `/api/changelog/latest` | `api_changelog_latest` |
| 22215 | GET | `/api/changelog/recent` | `api_changelog_recent` |
| 22236 | POST | `/api/changelog/seen` | `api_changelog_seen` |
| 22963 | GET | `/api/update/check` | `api_check_update` |
| 22987 | GET | `/api/update/version` | `api_get_version` |
| 22996 | POST | `/api/update/download` | `api_download_update` |
| 23024 | POST | `/api/update/install` | `api_install_update` |
| 23053 | GET | `/api/update/last-failure` | `api_update_last_failure` |
| 23062 | POST | `/api/update/last-failure/dismiss` | `api_update_last_failure_dismiss` |
| 23069 | GET | `/api/printers` | `api_get_printers` |
| 23109 | POST | `/api/printers` | `api_add_printer` |
| 23171 | GET | `/api/printers/discover` | `api_discover_printers` |
| 23234 | GET | `/api/printers/<int:pid>/job-thumb` | `api_printer_job_thumb` |
| 23262 | GET | `/api/printers/<int:pid>/status` | `api_printer_status` |
| 23317 | POST | `/api/printers/<int:pid>/upload` | `api_printer_upload` |
| 23348 | PUT | `/api/printers/<int:pid>/brand` | `api_printer_set_brand` |
| 23372 | PUT | `/api/printers/<int:pid>/power` | `api_printer_set_power` |
| 23401 | GET | `/api/printers/<int:pid>/camera/stream` | `api_printer_camera_stream` |
| 23446 | PUT | `/api/printers/<int:pid>` | `api_edit_printer` |
| 23533 | DELETE | `/api/printers/<int:pid>` | `api_delete_printer` |
| 23655 | POST | `/api/bambuddy/printers` | `api_bambuddy_printers` |
| 23688 | GET | `/api/printers/<int:pid>/camera/bambuddy` | `api_printer_camera_bambuddy` |
| 24091 | GET | `/api/printers/<int:pid>/camera` | `api_printer_camera` |
| 24159 | GET | `/api/printers/<int:pid>/maintenance` | `api_printer_maintenance_list` |
| 24216 | POST | `/api/printers/<int:pid>/maintenance` | `api_printer_maintenance_create` |
| 24255 | POST | `/api/printers/maintenance/<int:task_id>/reset` | `api_printer_maintenance_reset` |
| 24295 | PUT | `/api/printers/maintenance/<int:task_id>` | `api_printer_maintenance_update` |
| 24334 | DELETE | `/api/printers/maintenance/<int:task_id>` | `api_printer_maintenance_delete` |
| 24352 | POST | `/api/printers/<int:pid>/hours/add` | `api_printer_add_hours` |
| 24378 | GET | `/api/printers/maintenance/due` | `api_printer_maintenance_due` |
| 24575 | POST | `/api/app/quit` | `api_quit_app` |
| 24603 | POST | `/api/app/save-cache` | `api_save_cache` |
| 24839 | POST | `/api/sos-print/gcode/analyze` | `api_sos_print_gcode_analyze` |
| 24877 | POST | `/api/ollama/sos-print/questions` | `api_ollama_sos_print_questions` |
| 24993 | POST | `/api/ollama/sos-print/next-question` | `api_ollama_sos_print_next_question` |
| 25246 | POST | `/api/ollama/sos-print` | `api_ollama_sos_print` |
| 25513 | GET | `/api/sos-print/conversations` | `api_sos_print_conversations_list` |
| 25536 | GET | `/api/sos-print/conversations/<int:conv_id>` | `api_sos_print_conversation_get` |
| 25545 | DELETE | `/api/sos-print/conversations/<int:conv_id>` | `api_sos_print_conversation_delete` |
| 25573 | GET | `/api/sos-print/conversations/photo/<path:filename>` | `api_sos_print_conversation_photo` |
| 25595 | POST | `/api/sos-print/conversations/<int:conv_id>/photo` | `api_sos_print_conversation_add_photo` |
| 25620 | POST | `/api/sos-print/conversations/<int:conv_id>/resolve` | `api_sos_print_conversation_resolve` |
| 25652 | POST | `/api/sos-print/conversations/<int:conv_id>/reopen` | `api_sos_print_conversation_reopen` |
| 25662 | POST | `/api/ollama/semantic-search` | `api_ollama_semantic_search` |
| 25990 | POST | `/api/ollama/recommend-profile` | `api_ollama_recommend_profile` |
| 26241 | POST | `/api/nesting/arrange` | `api_nesting_arrange` |
| 26344 | POST | `/api/ollama/recommend-profile-batch` | `api_ollama_recommend_profile_batch` |
| 26519 | GET | `/api/ai/restock-check` | `api_ai_restock_check` |
| 26707 | GET | `/api/eco/estimate` | `api_eco_estimate` |
| 26873 | POST | `/api/accounts/tigertag/login` | `tigertag_password_login` |
| 27082 | POST | `/api/accounts/tigertag/auto-detect-studio` | `tigertag_auto_detect_studio` |
| 27164 | GET | `/api/filament/spools` | `api_filament_spools` |
| 27298 | GET | `/api/links` | `api_links` |
| 27441 | GET | `/api/filament/buy-links` | `api_filament_buy_links` |
| 27579 | GET | `/api/reports/monthly` | `api_report_monthly` |
| 27598 | GET | `/api/reports/period` | `api_report_period` |
| 27706 | POST | `/api/reports/export` | `api_report_export` |
| 27719 | POST | `/api/reports/export-native` | `api_report_export_native` |
| 27753 | GET | `/api/filament/spool-report` | `api_spool_report` |
| 28073 | POST | `/api/model-updates/check` | `api_model_updates_check` |
| 28087 | GET | `/api/model-updates` | `api_model_updates_list` |
| 28114 | POST | `/api/model-updates/<int:item_id>/dismiss` | `api_model_updates_dismiss` |
| 28740 | GET | `/api/filament/shop-availability` | `api_filament_shop_availability` |
| 28754 | GET | `/api/filament/low-stock` | `api_filament_low_stock` |
| 28918 | GET | `/api/filament/restock` | `api_filament_restock` |
| 28987 | POST | `/api/filament/restock/flag` | `api_filament_restock_flag` |
| 29014 | POST | `/api/filament/restock/snooze` | `api_filament_restock_snooze` |
| 29113 | POST | `/api/files/pre-print-check` | `api_pre_print_check` |
| 29206 | GET | `/api/filament/compatibility` | `api_filament_compatibility` |
| 29288 | GET | `/api/filament/printable-files` | `api_filament_printable_files` |
| 29338 | GET | `/api/filament/printable-now` | `api_filament_printable_now` |
| 29411 | GET | `/api/filament/tigertag` | `api_list_tigertag_spools` |
| 29618 | POST | `/api/filament/manual/import/preview` | `api_manual_spools_import_preview` |
| 29640 | POST | `/api/filament/manual/import` | `api_manual_spools_import` |
| 29757 | GET | `/api/slicers/installed` | `api_slicers_installed` |
| 29771 | GET | `/api/slicers/discover` | `api_slicers_discover` |
| 29805 | POST | `/api/slicers/discover/decline` | `api_slicers_discover_decline` |
| 29813 | GET | `/manifest.json` | `pwa_manifest` |
| 29848 | GET | `/api/network-info` | `api_network_info` |
| 29858 | GET | `/api/ping` | `api_ping` |
| 30081 | GET | `/api/qrcode` | `api_qrcode` |
| 30151 | GET | `/api/remote-access` | `api_remote_access` |
| 30161 | POST | `/api/remote-access/toggle` | `api_remote_access_toggle` |
| 30219 | POST | `/api/remote-access/custom` | `api_remote_access_custom` |
| 30241 | POST | `/api/remote-access/disable-custom` | `api_remote_access_disable_custom` |
| 30258 | POST | `/api/remote-access/configure` | `api_remote_access_configure` |
| 30286 | POST | `/api/remote-access/disable-fixed` | `api_remote_access_disable_fixed` |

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
  2193  def _update_guard_restart
  2223  def _check_required_modules
  2289  def _modules_report_get
  2299  def _modules_report_background
  2314  def formatSize
  2325  def _setup_rar_tool
  2355  def _setup_ffmpeg_tool
  2404  def load_settings
  2414  def save_settings
  2425  def _get_startup_launch_command
  2436  def _get_startup_launch_args
  2447  def _macos_launch_agent_path
  2450  def _linux_autostart_desktop_path
  2453  def _read_startup_registry_command
  2467  def is_startup_enabled
  2475  def is_startup_minimized
  2489  def set_startup_enabled
  2573  def save_cache_on_exit
  2605  def _cleanup_expired_shares
  2617  def _cleanup_slicer_fetch_links
  2624  def _smb_kwargs_for_path
  2648  def encrypt_password
  2659  def _decrypt_v2
  2667  def decrypt_password
  2715  def _is_encrypted_format
  2718  def _is_legacy_encrypted
  2721  def decrypt_account_secret
  2729  def _safe_int
  2737  def migrate_account_passwords_to_random_iv
  2778  def upgrade_legacy_secrets_to_gcm
  2822  def migrate_printer_api_keys
  2844  def get_db
  2853  def _tags_for_paths
  2869  def init_db
  3258  def migrate_print_history
  3302  def migrate_printer_maintenance
  3335  def migrate_stellio_extras
  3452  def migrate_print_photos
  3466  def migrate_manual_filament_spools
  3498  def migrate_users_recovery_code
  3523  def stamp_schema_version
  3589  def _build_bambu_result_from_state
  3657  class BambuPersistentConnection
  3745  def _ensure_bambu_connection
  3765  def _stop_bambu_connection
  3772  def _generate_bambu_mjpeg_stream
  3837  def _generate_bambu_auto_stream
  3848  def _generate_bambu_rtsp_mjpeg_stream
  3902  def _elegoo_sdcp_discover
  3923  def _elegoo_cc2_serial_from_http
  3938  def _elegoo_cc2_deep_merge
  3946  def _elegoo_cc2_register_ok
  3953  def _elegoo_cc2_discover
  3972  def _hosted
  3982  def _safe_quote_pdf_filename
  3991  def _ensure_quote_columns
  3998  def _migrate_legacy_quote_logo
  4004  def _discover_usb_if_loaded
  4009  def _discover_bambu_ssdp
  4056  def _sdcp_is_resin
  4066  def _discover_photon
  4109  def _discover_elegoo_broadcast
  4182  def _discover_flashforge
  4221  def _get_all_lan_prefixes
  4240  def _scan_lan_for_printers
  4327  def _build_elegoo_sdcp_result
  4351  class ElegooSDCPConnection
  4488  def _ensure_elegoo_sdcp_connection
  4508  def _stop_elegoo_sdcp_connection
  4515  def _build_creality_result
  4550  class CrealityConnection
  4635  def _ensure_creality_connection
  4650  def _stop_creality_connection
  4657  def _build_flashforge_result
  4680  class FlashForgePersistentConnection
  4755  def _ensure_flashforge_connection
  4775  def _stop_flashforge_connection
  4792  def _klipper_gcode_meta
  4818  def _klipper_gcode_bounds
  4825  def _build_elegoo_cc2_result
  4853  class ElegooCC2Connection
  4996  def _ensure_elegoo_cc2_connection
  5021  def _fetch_klipper_spoolman_active_spool
  5057  def _stop_elegoo_cc2_connection
  5071  def _clean_external_url
  5087  def _printers_ext_reload
  5114  def _local_printer_reachable
  5129  def _pbase
  5140  def _pbase_is_external
  5144  def _extra_printer_port
  5152  class PrinterManager
  5638  def parse_printer_config
  5657  def is_first_launch
  5665  def hash_pw
  5670  def _scrypt_hex
  5673  def hash_pw_strong
  5677  def verify_pw_strong
  5698  def _is_legacy_hash
  5707  def generate_recovery_code
  5714  def normalize_answer
  5717  def hash_answer
  5720  def verify_answer
  5723  def login_required
  5741  def _block_source_files
  5765  def _request_is_https
  5775  class _AutoSecureSessionInterface
  5788  def _desktop_url
  5795  def _own_ip_addresses
  5820  def _browser_blocked_response
  5839  def _is_extension_origin
  5844  def _extension_cors_preflight
  5857  def _extension_cors_headers
  5865  def _desktop_only_guard
  5889  def _desktop_only_cookie
  5896  def _csrf_protect
  5941  def _is_viewer
  5944  def _viewer_sanitize
  5953  def _viewer_guard
  5993  def _gzip_big_json
  6021  def _gzip_static_files
  6061  def _set_security_headers
  6112  def api_csp_report
  6125  def _handle_payload_too_large
  6129  def _handle_internal_error
  6139  def _step_to_trimesh
  6168  def _amf_to_trimesh
  6243  def _stl_huge_limit
  6258  class ModelTooLargeError
  6262  def _stl_is_huge
  6272  def _stl_binary_count
  6289  def _stl_looks_ascii
  6294  def _stl_is_ascii
  6307  def _stl_ascii_chunks
  6351  def _stl_iter_chunks
  6370  def stl_stream_stats
  6391  def stl_cluster_decimate
  6429  def _check_mesh_fits_in_memory
  6444  def load_model_mesh
  6483  class UnsafeArchiveError
  6486  def _assert_safe_member_path
  6503  def _assert_archive_limits
  6509  def _assert_member_sizes
  6516  def safe_extract_zip
  6524  def safe_extract_tar
  6542  def safe_extract_rar
  6552  def safe_extract_7z
  6566  def is_virtual_archive_path
  6569  def split_virtual_archive_path
  6573  def read_archive_entry_bytes
  6594  def get_cache_key
  6598  def load_file_cache
  6625  def _read_cache_json_safe
  6646  def _atomic_replace
  6664  def save_file_cache
  6692  def note_deleted_paths
  6704  def drop_recently_deleted
  6724  def invalidate_cache
  6732  def _migrate_file_cache_schema
  6804  def _backfill_multiplate_tags
  6866  def _norm_source_path
  6870  def _cache_add_downloaded_file
  6934  def _invalidate_cache_after_download
  6946  def mark_download_complete_and_refresh_thumbnail
  6964  def process_generation_queue
  7169  def _get_transformed_scene_geometries
  7189  def _concatenate_filtering_outliers
  7227  def _parse_3mf_plate_object_ids
  7259  def get_3mf_plate_count
  7268  def _plate_count_memoized
  7281  def _hex_to_rgb
  7292  def _decode_paint_state
  7326  def _read_3mf_color_context
  7373  def _read_3mf_material_groups
  7391  def _export_colored_stl
  7415  def _fast_parse_mesh_block
  7478  def _resolve_3mf_plate_mesh
  7815  def load_3mf_mesh
  7957  def _build_multiplate_overview_mesh
  8022  def create_fallback_thumbnail
  8060  def _draw_fallback_cube
  8075  def _thumb_base_rgb
  8086  def _clean_preview_background
  8120  def _prusa_mono_filament_rgb
  8140  def _extract_3mf_embedded_preview
  8190  def _extract_3mf_plate_montage
  8257  def _consume_thumb_timeout
  8266  def _live_thumb_ghosts
  8273  def _render_cancelled
  8278  def _wait_for_thumb_ghosts
  8302  def _thumb_sig
  8310  def _thumb_json_load
  8319  def _thumb_json_save
  8329  def _thumb_crash_init
  8349  def _thumb_crashed_before
  8358  def _thumb_inflight_mark
  8373  def _thumb_isolate_all_default
  8388  def _thumb_ui_gate_open
  8392  def _thumb_ui_gate_open_later
  8404  def _thumb_ui_gate_wait
  8409  def _thumb_worker_cmd
  8415  def _thumb_crash_record
  8423  def _render_thumb_isolated
  8472  def generate_thumbnail_pyrender
  8552  def _thumb_tmp_path
  8562  def _thumb_tmp_dir
  8573  def _sweep_thumb_tmp
  8596  def _thumb_tmp_space_ok
  8605  def _generate_thumbnail_pyrender_impl
  8890  def _raster_zbuffer
  8961  def _generate_thumbnail_raster
  9068  def _mesh_open_edge_count
  9095  def mesh_really_needs_repair
  9114  def _analysis_hash
  9118  def _analysis_stat
  9126  def analysis_db_get
  9147  def analysis_db_put
  9167  def analyze_3d_file_stored
  9182  def analysis_background_worker
  9245  def thumb_render_migration_worker
  9356  def _record_integrity_hint
  9372  def _take_integrity_hint
  9381  def _analyze_huge_stl
  9402  def _unc_host_unavailable
  9416  def _smb_kwargs_for_any_path
  9434  def analyze_3d_file
  9503  def _flush_analysis_pending
  9527  def _queue_analysis_for_cache
  9548  def get_cached_3d_analysis
  9596  def api_analyze_file
  9680  def _ui_file
  9688  def index
  9693  def ui_script
  9698  def ui_paged_script
  9703  def ui_v113_script
  9709  def ui_planning_script
  9716  def suite_js
  9721  def ui_assistant_script
  9726  def ui_api_tokens_script
  9731  def ui_loginlog_script
  9736  def ui_trace_script
  9740  def ui_management_script
  9744  def ui_filament_tags_script
  9749  def ui_style
  9754  def ui_service_worker
  9765  def _macos_ui_lang
  9777  def _system_ui_lang
  9814  def api_first_launch
  9825  def _check_rate_limit
  9839  def _record_failed_attempt
  9844  def _client_ip
  9847  def _check_ip_rate_limit
  9860  def _record_ip_failure
  9864  def _clear_attempts
  9870  def api_register
  9926  def api_login
  9974  def api_logout
  9981  def api_me
  9991  def _first_login_guard
 10001  def api_first_login
 10025  def _first_account_id
 10030  def _is_account_owner
 10039  def api_accounts_list
 10055  def api_accounts_create
 10092  def api_guests_list
 10107  def api_guests_create
 10131  def api_guests_update
 10152  def api_guests_delete
 10168  def api_get_security_question
 10186  def api_regenerate_recovery_code
 10206  def api_reset_with_recovery
 10253  def api_app_config
 10263  def api_get_sources
 10279  def _network_up
 10303  def _smb_host_reachable
 10315  def _check_one_source_available
 10342  def api_sources_status
 10377  def _count_3d_files
 10396  def api_source_suggestions
 10448  def api_add_source
 10490  def api_add_sources_from_drop
 10561  def api_upload_dropped_files
 10641  def api_update_source
 10694  def api_delete_source
 10768  def api_get_accounts
 10786  def api_get_account
 10809  def api_get_account_key
 10833  def validate_thingiverse_account
 10920  def api_save_account
 10991  def _nexprint_save_token
 11006  def _nexprint_save_credentials
 11022  def _nexprint_load_credentials
 11040  def _nexprint_autofill_js
 11080  def _nexprint_cookie_from_window
 11098  def api_nexprint_browser_login
 11181  def api_nexprint_browser_login_status
 11209  def _host_matches
 11214  def _clean_cookie_header
 11221  def _bl_save_token
 11236  def _bl_save_credentials
 11251  def _bl_load_credentials
 11268  def _bl_autofill_js
 11321  def _bl_scan_jwt
 11331  def _bl_cookies_from_window
 11353  def api_platform_browser_login
 11460  def api_platform_browser_login_status
 11469  def api_save_printables_account
 11493  def api_delete_account
 11508  def _viewer_cache_file
 11521  def _viewer_cache_store
 11553  def _viewer_build_3mf
 11567  def api_file_mesh
 11706  def api_file_plate_count
 11741  def _unique_file_path
 11751  def _rewrite_3mf_model_settings
 11792  def _rewrite_3mf_build_items
 11812  def _rewrite_3mf_xml_parts
 11839  def _split_3mf_plate_to_3mf
 11880  def _split_3mf_plate_to_stl
 11892  class _JobCancelled
 11899  def _purge_split_jobs
 11907  def _run_split_plates
 11943  def api_split_plates
 12022  def api_split_plates_status
 12033  def api_split_plates_cancel
 12047  def _is_hidden_plate_path
 12051  def _thumb_base_path
 12056  def _has_thumb_on_disk
 12061  def _write_thumb_from_3mf_preview
 12081  def _hide_dir_on_windows
 12090  def _rescan_sources_in_background
 12111  def _expand_multiplate_3mf_for_project
 12170  def _expand_project_file_items
 12191  def api_ui_activity
 12200  def api_get_thumb
 12229  def update_cache_thumb_status
 12249  def _schedule_trailing_thumb_flush
 12261  def _run_trailing_thumb_flush
 12271  def flush_pending_thumb_updates
 12308  def pregenerate_thumbnails_on_startup
 12375  def api_thumb_failures
 12387  def api_check_thumb
 12430  def reconcile_thumbnails_with_disk
 12515  def _journal_entry_can_undo
 12530  def api_journal_list
 12560  def api_journal_undo
 12603  def api_thumb_cancel
 12629  def api_thumb_progress
 12668  def api_thumb_pause
 12679  def api_thumb_summary
 12689  def api_generate_thumb_now
 12728  def api_regen_thumb_batch
 12769  def api_analysis_run
 12777  def api_analyze_now
 12789  def api_get_tags
 12801  def api_create_tag
 12825  def api_update_tag
 12850  def api_delete_tag
 12868  def api_restore_tag
 12893  def api_assign_tags
 12921  def api_assign_tags_bulk_add
 12951  def extract_archive_to_disk
 13023  def scan_local_folder
 13086  def scan_smb_folder_recursive
 13174  def _get_or_create_tag
 13188  def _auto_tag_new_files
 13240  def _source_allowed_exts
 13257  def _filter_files_for_source
 13264  def _drop_disabled_type_files
 13286  def _do_background_scan
 13511  def _auto_scan_scheduler
 13545  def _md5_path
 13555  def _cache_listing_shared
 13581  def _read_cache_for_listing
 13595  def _fold
 13600  def _dir_of
 13612  def _listing_sort_spec
 13618  def _listing_sorted
 13632  def _file_print_columns
 13676  def api_file_print_columns
 13690  def _enrich_listing_page
 13739  def _listing_visible
 13744  def _is_bigprint_entry
 13751  def _listing_bp_paths
 13762  def _files_page_fast
 13798  def api_files_summary
 13827  def api_files_lookup
 13859  def api_get_files
 14063  def api_check_changes
 14103  def api_invalidate_cache_route
 14109  def api_scan_status
 14115  def scan_delta
 14137  def api_create_share_link
 14173  def slicer_fetch_file
 14205  def download_shared_file
 14222  def _get_or_create_local_peer_key
 14229  def _get_primary_user_id
 14237  def require_peer_key
 14252  def api_peer_handshake
 14262  def api_peer_receive_file
 14337  class _bulk_source_scope
 14350  def _get_all_source_paths
 14371  def _is_path_within_sources
 14427  def _get_source_root_paths
 14440  def _cleanup_empty_parent_dirs
 14462  def _show_open_with_dialog_windows
 14501  def api_open_file_with
 14540  def api_file_exists
 14598  def api_restore_trash_batch
 14606  def api_restore_trash_batch_core
 14679  def api_rename_file
 14748  def api_find_duplicates
 14795  def _analysis_db_get_many
 14820  def _similar_signature
 14824  def _group_similar
 14843  def _geometric_signatures_match
 14862  def api_find_similar_duplicates
 14959  def api_get_stats
 15101  def api_get_print_history
 15206  def api_delete_print_history
 15224  def api_clear_print_history
 15239  def _sync_print_success_links
 15264  def api_manual_print_history
 15364  def api_printed_files
 15388  def api_print_history_delete_by_file
 15430  def _multiplate_sent_from_parts
 15453  def api_print_history_mark_sent
 15482  def api_print_history_by_file
 15514  def api_rate_print_history
 15555  def api_set_print_history_cost
 15599  def api_get_print_photos
 15629  def api_add_print_photo
 15681  def api_get_print_photo_image
 15700  def api_update_print_photo
 15718  def api_delete_print_photo
 15739  def api_browse_folder
 15761  def api_move_file
 15855  def api_decompress_archive
 15920  def api_archive_extract_entry
 15959  def api_cleanup_archive
 15974  def get_slice_temp_dir
 15988  def _export_reoriented_mesh
 16020  def _slicer_reads_cad_natively
 16028  def _prepare_model_for_slicer
 16060  def _popen_kwargs_silent
 16066  def _slicer_search_roots
 16079  def _find_exe_by_glob
 16090  def _find_exe_in_registry
 16109  def _locate_slicer
 16115  def _macos_search_roots
 16120  def _macos_bundle_executable
 16149  def _find_app_bundle
 16162  def _locate_slicer_macos
 16357  def locate_slicer_by_id
 16383  def _detect_cura
 16421  def detect_installed_slicers
 16457  def get_cached_installed_slicers
 16464  def _parse_duration_to_seconds
 16479  def _seconds_to_result
 16496  def _extract_gcode_from_gcode3mf
 16526  def _filament_length_m_to_weight_g
 16531  def _extract_weight_time_from_gcode_text
 16568  def parse_bambu_orca_gcode3mf
 16575  def parse_slic3r_derived_gcode
 16591  def parse_cura_gcode
 16602  def parse_generic_output
 16612  def _json_profile_type
 16620  def run_silent_slice
 16752  def _slice_cache_set
 16758  def process_slice_estimate_queue
 16863  def detect_platform_from_path
 16875  def find_slicer_by_name
 16887  def _clean_scale_pct
 16895  def _slice_estimate_key
 16903  def _attached_gcode_estimate
 16922  def api_request_slice_estimate
 16958  def _get_cached_slice_estimate_seconds
 16967  def api_get_slice_estimate
 17011  def _resolve_slicer_family
 17031  def _profile_fits_family
 17040  def _normalize_hex_colour
 17047  def _assigned_spool_for_files
 17064  def _filament_profiles_with_colour
 17112  def _embed_profiles_for_slicer
 17146  def _resolve_slicer_profile_paths
 17211  def _is_resin_printer_row
 17216  def _installed_resin_slicer_value
 17229  def _slicer_for_printer
 17256  def api_slicer_process_profiles
 17289  def api_send_to_slicer
 17502  def api_slicer_send_batch
 17612  def api_pick_folder
 17632  def api_pick_file
 17657  def api_test_connection
 17722  def _find_covering_source
 17753  def api_create_download_folder
 17915  def api_download_progress
 17930  def api_download_cancel
 17948  def printables_get_model_files
 17986  def printables_get_download_link
 18036  class NexprintError
 18042  def _nexprint_clean_token
 18052  def _nexprint_json
 18076  def _nexprint_auth_strategies
 18086  def nexprint_get_model_files
 18240  def makerworld_get_model_files
 18451  def _makerworld_save_token
 18470  def makerworld_login_step1
 18503  def makerworld_login_step2
 18532  def makerworld_disconnect
 18550  class ModelPageError
 18556  def _is_public_http_url
 18574  def model_page_get_files
 18637  def _cookie_header_to_dict
 18646  def crealitycloud_get_model_files
 18718  def snapmaker_get_model_files
 18789  def _download_model_page_platform
 18895  def _makerworld_token_for_user
 18907  def _makerworld_url_parts
 18922  def _dl_tag
 18930  def _dl_select
 18935  def _dl_target_dir
 18957  def _dl_existing_names
 18965  def _dl_file_name
 18969  def _dl_choices
 18993  def _thingiverse_list_files
 19013  def _dl_account_secret
 19025  def _dl_listing
 19058  def _normalize_download_url
 19068  def api_download_preview
 19113  def api_download_file
 19814  def _ensure_download_folder_registered
 19849  def save_download_history
 19865  def api_get_download_history
 19884  def api_clear_download_history
 19900  def api_get_file_data
 19933  def _follow_model_notes
 19956  def api_model_notes_get
 19971  def api_model_notes_put
 19996  def api_get_favorites
 20016  def api_toggle_favorite
 20054  def api_get_print_queue
 20072  def api_add_to_print_queue
 20107  def api_remove_from_print_queue
 20130  def api_reorder_print_queue
 20154  def api_presence_heartbeat
 20180  def api_presence_active
 20200  def _notif_kind
 20208  def api_get_notifications
 20236  def _register_toast_identity
 20254  def _send_windows_toast
 20279  def _toast_worker
 20289  def _send_native_notification
 20305  def _send_native_notification_now
 20334  def _server_t
 20349  def _webhook_emit
 20370  def _webhook_active
 20381  def _push_notify_async
 20388  def _push_wanted
 20402  def _normalize_dedup_key
 20407  def _dedupe_notifications_once
 20436  def api_create_notification
 20478  def api_mark_notification_read
 20498  def _notif_category
 20520  def _notif_source
 20544  def api_notifications_all
 20577  def api_notifications_clear_read
 20589  def api_mark_all_notifications_read
 20608  def api_delete_notification
 20625  def _project_effective_status
 20637  def api_get_projects
 20679  def api_create_project
 20712  def api_get_project
 20758  def api_update_project
 20789  def api_delete_project
 20825  def api_restore_project
 20858  def api_add_project_files
 20892  def api_update_project_file
 20965  def _acct_redact
 20974  def _acct_log
 20980  def _acct_json_shape
 20988  def _acct_probe
 21020  def _acct_extract_list
 21038  def _acct_deep_items
 21060  def _acct_ts
 21065  def _acct_first
 21073  def _acct_norm_thingiverse
 21091  def _acct_norm_makerworld
 21118  def _acct_norm_generic
 21169  def _acct_token_for
 21190  def _acct_run_candidates
 21228  def _acct_cands
 21276  def _load_mesh_for_conversion
 21374  def _feedback_repo
 21378  def _feedback_relay
 21384  def _feedback_load
 21396  def _feedback_save
 21403  def _feedback_status
 21416  def _feedback_public
 21430  def _gh_headers
 21438  def _feedback_refresh
 21472  def _feedback_find
 21478  def api_feedback_config
 21489  def api_system_modules
 21518  def _redact_secrets
 21532  def _get_ram_info
 21558  def _printers_tech_summary
 21581  def _collect_diagnostic_info
 21665  def build_diagnostic_zip_bytes
 21681  def _log_tail_counts
 21704  def _collect_health_info
 21776  def api_diagnostic_health
 21788  def api_export_logs
 21800  def api_export_logs_native
 21833  def api_logs_tail
 21873  def api_debug_session_status
 21879  def api_debug_session_enable
 21892  def api_get_settings
 21927  def api_undo_settings
 21941  def api_save_settings
 22061  def load_changelog
 22081  def api_get_suggestions
 22142  def api_onboarding_status
 22176  def api_onboarding_dismiss
 22189  def api_changelog_latest
 22215  def api_changelog_recent
 22236  def api_changelog_seen
 22250  def _fetch_expected_sha256
 22281  def _extract_release_notes_for_lang
 22301  def get_current_app_language
 22309  def get_current_version
 22315  def _release_age_minutes
 22324  def check_for_updates
 22415  def _find_real_content_dir
 22427  def _ps_quote
 22431  def _build_windows_relay_batch
 22493  def _unix_guard_prepare
 22505  def _sh_quote
 22509  def _unix_guard_check_block
 22539  def _version_from_name
 22544  def install_update
 22849  def _update_private_dir
 22859  def _update_url_allowed
 22867  def _update_forbidden
 22881  def _update_file_sha256
 22889  def download_update
 22948  def _check_for_updates_cached
 22963  def api_check_update
 22987  def api_get_version
 22996  def api_download_update
 23024  def api_install_update
 23053  def api_update_last_failure
 23062  def api_update_last_failure_dismiss
 23069  def api_get_printers
 23090  def _extract_bed_config
 23109  def api_add_printer
 23171  def api_discover_printers
 23214  def _klipper_fetch_job_thumbnail
 23234  def api_printer_job_thumb
 23262  def api_printer_status
 23317  def api_printer_upload
 23348  def api_printer_set_brand
 23372  def api_printer_set_power
 23401  def api_printer_camera_stream
 23446  def api_edit_printer
 23533  def api_delete_printer
 23556  def _bambuddy_base
 23570  def _bambuddy_get
 23577  def _bambuddy_clean_config
 23594  def _bambuddy_printer_id
 23601  def _bambuddy_status
 23655  def api_bambuddy_printers
 23688  def api_printer_camera_bambuddy
 23720  def _resolve_printer_camera
 23874  def _ensure_v086_tables
 23917  def _printer_status_cached
 23935  def _extract_jpeg
 23944  def _grab_mjpeg_frame
 23967  def _timelapse_grab_frame
 24037  def _compute_quality_drift
 24091  def api_printer_camera
 24108  def _fetch_moonraker_total_print_hours
 24122  def _serialize_maintenance_task
 24159  def api_printer_maintenance_list
 24216  def api_printer_maintenance_create
 24255  def api_printer_maintenance_reset
 24295  def api_printer_maintenance_update
 24334  def api_printer_maintenance_delete
 24352  def api_printer_add_hours
 24378  def api_printer_maintenance_due
 24427  def _ensure_workshop_tables
 24470  def _least_loaded_printer
 24484  def _num
 24509  def _cleanup_before_exit
 24537  def _desktop_relaunch_command
 24554  def _spawn_delayed_relaunch
 24575  def api_quit_app
 24603  def api_save_cache
 24649  def _visual_ollama_opts
 24654  def _visual_local_check
 24659  def _material_ref_block
 24664  def _autofill_actual_print_time
 24702  def _sosprint_status_with_timeout
 24716  def _sosprint_printer_env_block
 24839  def api_sos_print_gcode_analyze
 24877  def api_ollama_sos_print_questions
 24993  def api_ollama_sos_print_next_question
 25216  def _prepare_sosprint_photo_b64
 25228  def _save_sosprint_conversation_photo
 25246  def api_ollama_sos_print
 25474  def _sosprint_serialize_conversation
 25513  def api_sos_print_conversations_list
 25536  def api_sos_print_conversation_get
 25545  def api_sos_print_conversation_delete
 25573  def api_sos_print_conversation_photo
 25595  def api_sos_print_conversation_add_photo
 25620  def api_sos_print_conversation_resolve
 25652  def api_sos_print_conversation_reopen
 25662  def api_ollama_semantic_search
 25782  def _analyze_mesh_for_recommendation
 25816  def _get_profile_success_stats
 25858  def _build_slim_profiles_with_history
 25870  def _resolve_recommended_profile_id
 25880  def _profile_matches_printer
 25886  def _filter_profiles_by_selection
 25898  def _find_selected_filament_profile
 25909  def _build_filament_context_note
 25927  def _format_duration_fr
 25933  def _estimate_print_seconds
 25971  def _build_process_filament_note
 25990  def api_ollama_recommend_profile
 26111  def _pack_footprints_shelf
 26146  def _pack_footprints
 26174  def _get_polygon_footprint
 26183  def _pack_polygons
 26241  def api_nesting_arrange
 26344  def api_ollama_recommend_profile_batch
 26434  def _get_spoolman_slots
 26439  def _slot_usable_g
 26448  def _slot_needs_spool_change
 26454  def _get_spool_remaining_g
 26478  def _check_restock_for_files
 26519  def api_ai_restock_check
 26531  def _get_required_weight_for_file
 26567  def _compute_estimated_cost
 26644  def _get_material_for_file
 26665  def _compute_eco_estimate
 26707  def api_eco_estimate
 26718  def _get_bambu_ams_slots
 26757  def _get_manual_filament_slots
 26817  def _tigertag_lookup_email
 26859  def _tigertag_login_throttled
 26873  def tigertag_password_login
 26939  def _tigertag_server_extra_roots
 26963  def _tigertag_studio_platform_bases
 26973  def _tigertag_studio_candidate_roots
 27001  def _tigertag_studio_scan_tokens
 27082  def tigertag_auto_detect_studio
 27164  def api_filament_spools
 27223  def _shop_site_key
 27235  def _load_ofd_shops
 27249  def _merge_ofd_shops
 27273  def load_useful_links
 27277  def _load_useful_links_base
 27298  def api_links
 27317  def _low_stock_thresholds
 27331  def _is_low_stock
 27340  def _spool_search_query
 27351  def _brand_key
 27356  def _shop_brand_aliases
 27373  def _shop_matches_brand
 27391  def _brand_shop_query
 27406  def _spool_buy_info
 27441  def api_filament_buy_links
 27482  def _prev_month
 27490  def _report_period_bounds
 27508  def _monthly_report_data
 27516  def _report_data_range
 27579  def api_report_monthly
 27598  def api_report_period
 27624  def build_report_pdf_bytes
 27706  def api_report_export
 27719  def api_report_export_native
 27753  def api_spool_report
 27810  def _model_ref_from_url
 27825  def _parse_remote_dt
 27842  def _fingerprint
 27847  def _printables_fetch_state
 27881  def _makerworld_fetch_state
 27906  def _thingiverse_fetch_state
 27926  def _insert_notification_once
 27942  def _model_updates_collect
 27962  def _thingiverse_token_for
 27976  def _check_one_model_update
 28042  def _model_updates_run
 28073  def api_model_updates_check
 28087  def api_model_updates_list
 28114  def api_model_updates_dismiss
 28135  def _append_stock_aware_warnings
 28216  def _filament_info_for_file
 28281  def _shop_norm
 28286  def _shop_tokens
 28290  def _hex_to_color_group
 28322  def _build_spool_spec
 28351  def _eval_product
 28372  def _shop_http_get
 28383  def _shop_platform
 28397  def _shop_origin
 28403  def _shop_base
 28413  def _price_str
 28421  def _shop_search_shopify
 28454  def _html_text
 28459  def _prestashop_parse_html
 28481  def _page_availability
 28493  def _shop_search_prestashop
 28541  def _shop_search_woocommerce
 28566  def _check_shop
 28598  def load_filament_shops
 28611  def _search_spool_in_shops
 28740  def api_filament_shop_availability
 28754  def api_filament_low_stock
 28814  def _restock_threshold_g
 28822  def _restock_key
 28826  def _restock_collect_spools
 28871  def _restock_forecast_days
 28879  def _forecast_daily_use
 28918  def api_filament_restock
 28987  def api_filament_restock_flag
 29014  def api_filament_restock_snooze
 29041  def _bed_fit
 29059  def _append_bed_fit_warnings
 29113  def api_pre_print_check
 29206  def api_filament_compatibility
 29276  def _slot_matches_material
 29288  def api_filament_printable_files
 29338  def api_filament_printable_now
 29411  def api_list_tigertag_spools
 29459  def _spool_import_norm
 29465  def _spool_import_color_hex
 29490  def _spool_import_read_table
 29528  def _spool_import_to_float
 29541  def _spool_import_cell_text
 29551  def _spool_import_parse
 29618  def api_manual_spools_import_preview
 29640  def api_manual_spools_import
 29683  def _consume_filament_slot
 29706  def get_local_ip
 29757  def api_slicers_installed
 29771  def api_slicers_discover
 29805  def api_slicers_discover_decline
 29813  def pwa_manifest
 29848  def api_network_info
 29858  def api_ping
 29886  def get_remote_state
 29891  def _set_remote_state
 29896  def _get_cloudflared_path
 29929  def start_remote_access
 30032  def restart_remote_access
 30038  def _kill_orphan_cloudflared
 30061  def stop_remote_access
 30081  def api_qrcode
 30151  def api_remote_access
 30161  def api_remote_access_toggle
 30183  def _remote_start_kwargs
 30191  def _normalize_custom_remote_url
 30219  def api_remote_access_custom
 30241  def api_remote_access_disable_custom
 30258  def api_remote_access_configure
 30286  def api_remote_access_disable_fixed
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
| `modules/integrity_check.py` | 333 | Stellio — Vérification d'intégrité des fichiers (état, progression, annulation) | `/api/integrity/check`, `/api/integrity/cancel`, `/api/integrity/progress` |
| `modules/intelligence.py` | 508 | Stellio Intelligence (v1.1.7) — recommandation de réglages et causes probables d'échec, apprises de TES impressions notées. | `/api/intelligence/feedback`, `/api/intelligence/feedback/add`, `/api/intelligence/overview`, `/api/intelligence/recommend` … (+1) |
| `modules/job_manager.py` | 299 | Stellio — gestionnaire central des tâches de fond (1.1.7). | `/api/jobs`, `/api/jobs/<job_id>`, `/api/jobs/<job_id>/cancel`, `/api/jobs/<job_id>/pause` … (+1) |
| `modules/license_watch.py` | 198 | Stellio — alertes d'expiration de licence (1.1.7). | `/api/licenses/expiring`, `/api/files/license-expiry` |
| `modules/login_log.py` | 151 | Stellio — journal des connexions (1.1.6) : qui s'est connecté, quand, depuis quelle adresse, et les tentatives échouées. | `/api/auth/log` |
| `modules/migrations.py` | 224 | Stellio — migrations de base de données versionnées (1.1.7). | `/api/db/migrations` |
| `modules/model_diff.py` | 326 | Stellio — diff 3D visuel entre deux versions d'un modèle (1.1.7). | `/api/model-diff` |
| `modules/model_facts.py` | 328 | Stellio — faits sur chaque modèle (1.4.3). | `/api/facts/status`, `/api/facts/build`, `/api/facts/slicer-check` |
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
| `modules/slicer_project.py` | 196 | Stellio — projet 3MF temporaire pour l'envoi au slicer. | — |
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
| `interface/index.html` | 6070 |
| `interface/loginlog.js` | 38 |
| `interface/management.js` | 371 |
| `interface/paged.js` | 217 |
| `interface/planning.js` | 248 |
| `interface/script.js` | 30238 |
| `interface/style.css` | 11519 |
| `interface/suite.js` | 1580 |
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
  4781  modal-tag-manager
  4831  modal-bulk-tag
  4861  modal-download
  5072  modal-add-remote-instance
  5107  modal-add-printer
  5384  modal-already-printed
  5417  modal-file-actions
  5538  modal-file-metadata
  5548  modal-print-photos
  5580  modal-photo-source
  5603  modal-share-file
  5640  modal-move-file
  5669  modal-delete-file
  5687  modal-rename-file
  5709  modal-split-plates
  5747  modal-duplicates
  5782  modal-qrcode-remote
  5835  modal-qrcode-apk
  5881  modal-whats-new
  5912  modal-bulk-rename
  5983  modal-repair-diff
  6048  modal-bp-picker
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
  3158  showApp
  3236  checkWhatsNew
  3252  dismissWhatsNew
  3266  _syncAppHeight
  3281  loadDashboard
  3319  _loadOnboardingChecklist
  3350  window._runOnboardingAction
  3354  window.dismissOnboardingChecklist
  3363  _getStoredDashboardConfig
  3374  _normalizeDashboardConfig
  3380  _paintDashboardConfig
  3399  applyDashboardConfig
  3437  _getCurrentDashboardOrder
  3441  _getCurrentDashboardHidden
  3447  _saveDashboardConfig
  3466  _widgetLabel
  3471  _renderHiddenWidgetsPanel
  3490  window.hideDashboardWidget
  3495  window.showDashboardWidget
  3500  window.toggleDashboardEditMode
  3522  _setupDashboardDragAndDrop
  3562  _loadDashboardSos
  3595  _loadDashboardFavorites
  3628  _loadDashboardGcodes
  3658  window.openGcodeDetails
  3718  _loadDashboardProjects
  3745  _isProjectDone
  3749  _loadDashboardDoneProjects
  3785  _dashGalleryStop
  3789  _dashGalleryStart
  3801  _dashGalleryGo
  3812  window.dashboardGalleryStep
  3818  window.dashboardGalleryOpen
  3823  _loadDashboardGallery
  3866  _quoteDateLabel
  3872  _loadDashboardQuotes
  3919  _quoteLabels
  3947  _quoteDiscountCalc
  3955  _quoteApplyTotals
  3978  _quoteParseMoney
  3983  _quoteLongDate
  3987  _quoteFormOverlay
  4009  _quoteFetchPayload
  4015  _quoteBaseValues
  4028  window.openQuoteEditModal
  4097  window.openQuoteInvoiceModal
  4175  _quoteStatusLabel
  4176  _quoteTypeLabel
  4177  _isoOffset
  4181  _isoToLong
  4182  _isoToShort
  4185  _quoteClientsLoad
  4198  _quoteClientDetails
  4205  _quoteClientInfo
  4212  _quotePost
  4218  _quoteRefreshViews
  4222  window.setQuoteStatus
  4230  window.openQuoteRowMenu
  4258  window.openQuoteDepositModal
  4329  window.openQuoteCreditModal
  4381  window.openQuoteEmailModal
  4454  window.openClientsModal
  4470  _clientsRenderList
  4493  window._clientsImport
  4499  window._clientsRenderForm
  4555  window.openAccountingExportModal
  4586  _collectSmtpSettings
  4593  loadSmtpSettings
  4606  window.saveSmtpSettings
  4610  window.testSmtp
  4619  _ordersApi
  4625  _orderStatusLabel
  4628  window.openOrdersModal
  4643  _ordersRender
  4691  _orderMarginHtml
  4703  window._orderAdd
  4714  window._orderSet
  4719  window._orderTrack
  4791  window._orderDelete
  4798  loadWorkshopSettings
  4807  window.saveWorkshopSettings
  4817  _renderQuoteHistory
  4861  window.openQuoteHistoryModal
  4886  window.openQuotePdf
  4911  window.downloadStoredQuote
  4936  window.deleteStoredQuote
  4954  _loadDashboardTimelapses
  4993  _loadDashboardMqtt
  5032  window.openMqttEntitiesModal
  5088  _loadDashboardStats
  5113  _loadDashboardMaintenance
  5149  _loadDashboardQueue
  5177  _loadDashboardDownloads
  5210  _loadDashboardInstances
  5242  _loadDashboardAccounts
  5294  _loadDashboardUpdate
  5313  _filamentSwatchStyle
  5323  _renderDashboardUpdate
  5339  _loadDashboardSuggestions
  5395  goToFileInLibrary
  5410  loadNotifications
  5429  _updateNotifBadge
  5436  _notifText
  5452  _renderNotifList
  5483  _formatRelativeTime
  5491  window.toggleNotificationPanel
  5515  window.handleNotificationClick
  5528  window.openAllNotifications
  5534  window.markAllNotificationsRead
  5544  window.deleteNotificationItem
  5554  createNotification
  5569  startNotificationPolling
  5576  _getPresenceClientId
  5589  _currentPageName
  5593  _sendPresenceHeartbeat
  5614  _renderPresenceIndicator
  5630  startPresence
  5637  isFileViewedByOther
  5644  updateBrowserNotifStatus
  5662  window.requestBrowserNotifPermission
  5670  maybeFireBrowserNotifications
  5689  getTourSteps
  5766  window.startTour
  5774  _tourDemoThumb
  5779  _tourDemoData
  5795  _tourAddDemoCard
  5814  _tourRemoveDemo
  5821  _tourOpenDemoModal
  5841  _showTourStepAt
  5874  _isTourTargetVisible
  5880  _positionTourStep
  5922  window.nextTourStep
  5926  window.prevTourStep
  5930  window.skipTour
  5934  endTour
  5945  _markWhatsNewSeen
  5954  maybePromptAddSource
  5981  window.closeAddSourcePrompt
  5982  window.confirmAddSourcePrompt
  5987  maybeAutoStartTour
  5996  _staticCommands
  6010  _navCommands
  6026  _fileCommands
  6041  _tagCommands
  6062  _filamentCommands
  6076  _slicerProfileCommands
  6090  _loadCommandPaletteCaches
  6105  _filterAndScore
  6113  _rebuildCommandResults
  6160  _highlightSelectedCommand
  6167  _executeCommand
  6174  window.openCommandPalette
  6184  window.closeCommandPalette
  6207  _loadDashboardPrinters
  6255  _stopDashboardCameras
  6264  _renderDashboardCameras
  6312  _ensureModal
  6326  _closeCameraPopup
  6332  openCameraPopup
  6367  openCameraPicker
  6403  _loadDashboardHistory
  6432  _ensureLowStockThresholds
  6449  _isLowStockUI
  6456  loadLowStockSettings
  6469  window.saveLowStockSettings
  6498  _loadDashboardStock
  6548  _restockKeyOf
  6552  window.toggleRestockFlag
  6569  _loadDashboardRestock
  6621  _restockLabel
  6626  window.restockOrder
  6633  window.restockSnooze
  6653  _recentAdded
  6654  _recentRank
  6655  _recentFilesTop
  6656  _recentSignature
  6657  _recentTrackNewFiles
  6674  _loadDashboardRecentFiles
  6707  _ensureBigPrint
  6729  showToast
  6746  showProgressToast
  6774  postFormWithProgress
  6796  showUndoToast
  6842  showGenericUndoToast
  6938  checkSpoolmanAutoDiscovery
  6970  checkSlicerDefaultDiscovery
  6980  showSlicerDefaultPopup
  7056  checkAccountsStatusOnStartup
  7091  startAutoFileMonitor
  7130  escapeHtml
  7136  escapeJs
  7146  formatSize
  7152  openLinksModal
  7189  openModal
  7195  loadSourceSuggestions
  7242  closeModal
  7250  pickPhoto
  7287  loadFileMetadata
  7298  addSource
  7317  loadRemoteInstances
  7334  discoverRemoteInstances
  7366  addDiscoveredRemoteInstance
  7374  _renderRemoteInstances
  7398  copyLocalPeerKey
  7407  openAddRemoteInstanceModal
  7452  pingRemoteInstance
  7469  deleteRemoteInstance
  7481  sendFileToRemoteInstance
  7499  _openSendToInstancePicker
  7531  _doSendToRemoteInstance
  7535  _sendToRemoteInstanceNow
  7551  _openRemoteFolderPicker
  7641  loadSources
  7653  renderSources
  7664  window.openSourceTypes
  7678  window.toggleAllSourceTypes
  7683  window.saveSourceTypes
  7708  window.editSourceName
  7719  showConfirmModal
  7732  deleteSource
  7763  _kickFileAnalysis
  7774  loadFiles
  7850  warnUnavailableSources
  7857  pollScanProgress
  7931  updateScanBadge
  7949  showScanBadge
  7969  hideScanBadge
  7981  updateFooterCounts
  8006  _detailSortFn
  8026  _folderFilesSort
  8031  _headerSortValue
  8035  refreshFilePrintColumns
  8058  _detailDate
  8063  _detailDuration
  8080  buildDetailsHeader
  8109  applySorting
  8145  _applyThumbPausedUI
  8159  toggleThumbPause
  8170  startThumbProgressMonitor
  8242  _applySourceMap
  8252  _markNetworkSourcesDown
  8258  loadSourceStatus
  8280  _sourceStateHtml
  8284  _refreshSourceBadges
  8294  _loadDashboardSources
  8302  _renderDashboardSources
  8348  _fileInfoFetchMeta
  8368  _fileInfoLoadCostSettings
  8389  window.openFileInfoModal
  8696  renderFileCard
  8789  window.toggleSelectionMode
  8804  window.toggleFileSelection
  8826  window.selectAllFiles
  8832  updateSelectionCount
  8838  _stockConfirmMessage
  8842  _batchSpoolStep
  8912  _slicerBatchPost
  8926  window.sendSelectedToSlicer
  8953  window.deleteSelectedFiles
  8996  _pollRegeneratedThumbs
  9040  window.regenSelectedThumbnails
  9073  buildLibraryEmptyStateHTML
  9103  _libFolderCollapsed
  9104  _libFolderSave
  9124  renderFiles
  9184  buildFolderBlock
  9208  armMoreSentinel
  9235  renderChunk
  9275  window._libRenderEnsure
  9291  startPendingThumbPolling
  9337  startThumbnailGeneration
  9343  processBatch
  9384  updateFileThumbnail
  9408  startThumbAutoRefresh
  9444  startThumbFailureMonitor
  9465  showThumbSummaryModal
  9518  loadTags
  9529  renderTagFilters
  9540  updateSidebarCounts
  9554  openTagModal
  9557  openTagManagerModal
  9616  createGlobalTag
  9647  applyTagsToFile
  9676  openBulkTagModal
  9693  openBulkRenameModal
  9712  _toggleBulkRenameFields
  9718  _computeBulkRenameName
  9746  window.updateBulkRenamePreview
  9768  window.applyBulkRename
  9814  applyTagsToSelection
  9844  window.deleteTag
  9872  window.editTag
  9897  updateThingiverseFooterStatus
  9904  _fillDownloadSources
  9920  loadDownloadSources
  9943  openDownloadModal
  9956  chooseDownloadFiles
  9998  handleDownload
 10026  startDownload
 10077  createDownloadToast
 10090  updateDownloadToast
 10107  removeDownloadToast
 10117  reorganizeDownloadToasts
 10128  cancelDownload
 10141  window.openCreateFolderModal
 10282  window.browseDownloadLocation
 10297  _factsFilterFromDom
 10304  _factsFilterToDom
 10312  _filterByFacts
 10332  refreshFactsStatus
 10340  runFactsIndex
 10363  _filterByAdvancedFilters
 10382  applyFilters
 10402  toggleAstuceSubmenu
 10415  openFiltersModal
 10437  applyFiltersFromModal
 10476  resetFilters
 10520  renderSmartCollections
 10536  window.toggleSmartCollection
 10543  _loadSavedFilters
 10551  _persistSavedFilters
 10555  renderSavedFiltersList
 10572  window.saveCurrentFilterSet
 10595  window.applySavedFilterSet
 10619  window.deleteSavedFilterSet
 10625  renderFilterTagsModal
 10646  openFileWith
 10672  _fillPrinterSlicerSelect
 10685  _slicerLabelFor
 10690  _refreshSlicerPrinterHint
 10712  sendToSlicer
 10731  _loadSlicerQuickEstimate
 10772  _runPrePrintCheck
 10796  _loadProcessProfileSelect
 10834  _spoolDotHex
 10838  _spoolDotGradient
 10845  _spoolDotStyle
 10852  _slicerSpoolRefresh
 10878  _slicerSpoolRenderOptions
 10887  window.filterSlicerSpools
 10890  _loadSlicerSpoolBox
 10923  window.onSlicerSpoolChange
 10950  recenterViewerCamera
 10959  disposeViewer3D
 11019  _sourceUnavailableReason
 11037  showSourceUnavailablePopup
 11060  open3DViewer
 11085  sendViewerFileToSlicer
 11093  updatePlateNavUI
 11110  goToPlate
 11118  close3DViewer
 11143  makeAxisLabelSprite
 11165  buildAxisGizmo
 11189  _getViewerOrientationMatrix
 11201  setViewerOrientation
 11231  computeOverhangVertexColors
 11274  _scoreMeshOrientation
 11324  computeOrientationSuggestions
 11356  suggestBestOrientation
 11393  _explainOrientationSuggestion
 11419  _applySuggestedOrientation
 11430  toggleOverhangView
 11442  _viewerLiftRGB
 11449  _viewerLiftColorArray
 11460  _syncViewerColorAttr
 11468  _createViewerRenderer
 11488  load3DModel
 11665  loadSlicerSettings
 11706  _profileTypeMeta
 11714  loadSlicerProfiles
 11729  showSlicerAutoImportPopup
 11775  filterSlicerProfiles
 11780  filterSlicerProfilesByType
 11785  _populatePrinterSelects
 11811  _populateMaterialSelects
 11846  renderSlicerProfiles
 11919  reassignSlicerProfilePrinter
 11933  confirmSlicerProfileMatch
 11937  reassignSlicerProfileType
 11952  importSlicerProfiles
 11977  _confirmSlicerImportWithoutPrinters
 11990  window.openSlicerProfileFilePicker
 11998  window.openSlicerImportAssignModal
 12022  confirmSlicerImportAssign
 12072  autoDetectSlicerProfiles
 12101  importSlicerProfileJson
 12129  saveSlicerProfilesWatchDir
 12163  refreshSlicerProfiles
 12187  deleteSlicerProfile
 12206  _t3
 12214  requestProfileRecommendation
 12252  _fmtDurationSec
 12260  renderProfileSuggestions
 12299  _useSuggestedProfile
 12318  _refineSuggestionTime
 12353  renderProfileRecommendation
 12383  openNestingModal
 12396  runNesting
 12429  renderNestingPreview
 12465  requestBatchProfileRecommendation
 12504  sendNestedPlateToSlicer
 12511  _hexToRgb
 12515  _shadeColor
 12522  applyCustomAccent
 12529  clearCustomAccent
 12535  _getPaletteId
 12540  _getCustomColors
 12548  _saveCustomColors
 12554  applyCustomColors
 12559  _syncThemeColorMeta
 12565  applyPalette
 12572  _rgb2hsl
 12583  _hsl2hex
 12589  _paletteFromPixels
 12614  _buildPalette
 12632  _getMatchedPalette
 12639  _isMatchedActive
 12644  _applyMatchedPalette
 12651  _syncMatchedCard
 12662  _matchColorsToBackground
 12685  _cssColorToHex
 12695  _currentBgUrl
 12701  _getBgOpts
 12709  _bgFocusX
 12719  applyBackgroundImage
 12742  _downscaleImageToDataUrl
 12758  setBackgroundImageFromFile
 12772  resetBackgroundImage
 12776  removeBackgroundImage
 12781  refreshBackgroundControls
 12793  _wireBackgroundControls
 12818  buildThemeEditor
 12942  refreshThemeEditor
 12960  applyTheme
 12970  applyFabricant
 12973  initSettings
 13057  _accordIsPopup
 13060  _accordPopupKey
 13061  _accordClosePopup
 13071  _accordOpenPopup
 13084  toggleAccord
 13111  normalizeSpoolmanUrl
 13126  saveSpoolmanUrl
 13152  loadSpoolmanSettings
 13176  deleteSpoolmanUrl
 13200  loadOllamaSettings
 13228  applyAiEnabledUI
 13258  applyOrientationSuggestAiState
 13267  applyProfileRecommendAiState
 13279  applySosprintAiState
 13292  toggleAiEnabled
 13311  applyAutoScanUI
 13319  toggleAutoScanEnabled
 13338  saveAutoScanInterval
 13361  loadAutoScanSettings
 13375  loadThumbColorSetting
 13386  loadThumbPerfSetting
 13396  window.applyThumbPerf
 13409  _syncSplashTheme
 13427  _thumbIsManual
 13428  _syncThumbColorControls
 13436  window.setThumbManual
 13448  _followThumbColor
 13460  resetThumbColor
 13467  applyThumbColor
 13500  loadManualInventorySettings
 13512  toggleManualInventoryEnabled
 13538  applyLaunchAtStartupUI
 13547  toggleLaunchAtStartup
 13573  toggleLaunchMinimized
 13595  loadStartupSettings
 13625  formatCost
 13631  applyCurrencySymbols
 13637  _sourceLabelFor
 13644  renderSpoolsList
 13675  loadCostSpoolsFromInventory
 13709  updateSpoolPrice
 13716  setDefaultSpool
 13723  applyCommercialFlag
 13736  window.onCommercialToggle
 13746  onSettingsPrinterPowerSelectChange
 13756  loadPrintCostSettings
 13792  savePrintCostSettings
 13858  _renderQuoteLogoPreview
 13881  _fillQuoteSettingsForm
 13897  onQuoteLogoSelected
 13926  removeQuoteLogo
 13932  window.fillQuoteTermsDefault
 13934  saveQuoteSettings
 13975  toggleOllamaGuide
 13982  copyOllamaCmd
 13993  copyOllamaGuideCmd
 13999  ollamaErrorMessage
 14013  _aiProviderInfo
 14017  loadAiProviderSettings
 14028  refreshAiProviderUI
 14060  onAiProviderChange
 14090  saveAiProviderKey
 14111  deleteAiProviderKey
 14125  saveAiProviderModel
 14138  _aiCloudStatus
 14148  listAiProviderModels
 14168  testAiProvider
 14192  testOllamaConnection
 14242  recommendOllamaModel
 14308  saveOllamaSettings
 14324  ollamaAutoTag
 14385  ollamaAddSuggestedTag
 14430  mergeSosprintHypotheses
 14440  getSosprintFormValues
 14451  _sosprintSettingsMode
 14456  _sosprintProfileState
 14460  updateSosprintSettingsVisibility
 14474  getSosprintPrintSettings
 14499  renderSosprintGcode
 14522  clearSosprintGcode
 14529  setSosprintGcode
 14534  analyzeSosprintGcode
 14574  loadSosprintProfiles
 14598  onSosprintProfileChange
 14614  onSosprintProfileStateChange
 14618  setSosprintPrintSettings
 14650  setSosprintPhoto
 14676  clearSosprintPhoto
 14748  runSosprintDiagnosis
 14893  renderSosprintSuspects
 14922  renderSosprintQuestionStep
 14950  resetSosprintInvestigation
 14960  resetSosprintResolveBox
 15086  loadSosprintHistory
 15135  resumeSosprintConversation
 15200  deleteSosprintConversation
 15404  getSpoolmanUrl
 15415  loadSpoolmanPage
 15483  loadSpoolmanServer
 15519  loadManualSpoolInventory
 15553  _manualSpoolFilterValue
 15561  _manualSpoolFilterState
 15570  _populateManualSpoolFilterOptions
 15590  _applyManualSpoolFiltersAndSort
 15614  _bindManualSpoolFilterListeners
 15640  renderManualSpoolGrid
 15648  _renderManualSpoolCards
 15742  openSpoolInventoryModal
 15825  saveSpoolInventoryEntry
 15860  openSpoolImportModal
 15893  previewSpoolImport
 15929  confirmSpoolImport
 15951  toggleArchiveManualSpool
 15964  deleteManualSpoolFromInventory
 15981  _tf
 15987  applyRoleUI
 16007  _extrasGetPrinters
 16016  _extrasPrinterOptions
 16021  _extrasNumInput
 16025  _initSpoolDetailExtras
 16041  _extrasFmtDate
 16045  _loadSpoolDrying
 16056  _dryPost
 16070  _renderSpoolDrying
 16143  _calibSummary
 16155  _loadSpoolCalib
 16168  _renderSpoolCalib
 16228  _loadSlicerCalibBox
 16257  _partCatLabel
 16262  openPartsModal
 16292  loadParts
 16340  _partsShowForm
 16375  _maintenancePartOptions
 16384  _maintenancePartOptionsHtml
 16390  _refreshMaintenancePartSelect
 16396  _handleMaintenanceResetPart
 16406  checkPartsLowAlerts
 16420  checkDryingDueAlerts
 16435  checkStellioExtrasAlerts
 16442  loadGuests
 16480  loadAccounts
 16496  createAccount
 16521  createGuest
 16539  _prePrintWarningHtml
 16564  _pushShowProviderFields
 16569  loadPushSettings
 16584  _collectPushSettings
 16594  savePushSettings
 16602  testPush
 16612  _collectMqttSettings
 16628  loadMqttSettings
 16648  refreshMqttStatus
 16660  saveMqttSettings
 16668  testMqtt
 16686  _reportFmtGrams
 16687  _reportFmtHours
 16688  _reportDelta
 16700  _reportTitle
 16704  _reportLoadFreq
 16707  _reportSaveFreq
 16709  _reportIso
 16710  _reportParseIso
 16712  _reportModel
 16738  _reportPeriodLabel
 16754  openMonthlyReport
 16804  _reportShift
 16816  loadReport
 16853  exportReportCsv
 16866  exportReport
 16904  _loadSpoolReport
 16940  loadModelUpdates
 16960  _renderModelUpdates
 17012  autoCheckModelUpdates
 17028  _detailFromSpoolman
 17053  _detailFromManual
 17072  _detailFromTigerTag
 17094  _typicalTempsFor
 17099  showSpoolDetailPopup
 17209  renderSpoolmanGrid
 17262  updateAccountBadge
 17278  showAccountKeyConfigured
 17284  showAccountKeyInput
 17305  saveAccountKey
 17330  nexprintBrowserLogin
 17376  platformBrowserLogin
 17426  makerWorldStep1
 17456  makerWorldStep2
 17478  makerWorldReset
 17488  makerWorldShowLogin
 17496  makerWorldOnConnected
 17513  makerWorldDisconnect
 17529  tigerTagAutoDetectStudio
 17555  tigerTagPasswordLogin
 17584  loadTigerTagStudioDir
 17593  saveTigerTagStudioDir
 17624  tigerTagOnConnected
 17636  tigerTagShowLogin
 17644  tigerTagDisconnect
 17661  loadTigerTagSpools
 17680  startTigerTagAutoRefresh
 17695  _materialRank
 17710  _materialSections
 17732  _observeMaterialGrid
 17743  _fitMaterialBodies
 17777  _spoolGroupKey
 17781  _spoolGroupBadge
 17789  _openSpoolGroupPopup
 17815  _deleteSpoolFromGroup
 17831  renderTigerTagGrid
 17882  loadAccountBadges
 17929  setupNavDragAndDrop
 17966  getNavOrderFromList
 17969  applyNavOrderToSidebar
 17977  applyNavOrderToList
 17985  onNavOrderChanged
 17999  loadNavOrder
 18022  setupEventListeners
 18083  loadSecurityQuestionFor
 18164  showRecoveryCodeModal
 18224  updateHeaderVisibilityForPage
 18261  resetGlobalSearch
 18326  openMobileSidebar
 18331  closeMobileSidebar
 18336  toggleMobileSidebar
 18366  setPluginUpdatesBadge
 18380  refreshPluginUpdatesBadge
 18397  _pluginsSeenGet
 18400  setPluginNewBadge
 18408  _pluginsCheckNew
 18414  markPluginsSeen
 18430  applyLibraryView
 18490  _uploadDroppedFiles
 18527  window.__stellioHandleDroppedPaths
 18681  handleFilePicker
 18716  rebuildFilteredFiles
 18747  _photoErr
 18758  _photoResize
 18766  _photoRefreshIndex
 18788  window._photoIndexCtl
 18793  window.openPhotoSearch
 18854  cancelSemanticSearch
 18876  isSemanticQuery
 18884  setSearchMode
 18909  runSemanticSearch
 18986  handleSearchInput
 19035  clearSearchInput
 19047  getRecentSearches
 19055  saveRecentSearch
 19064  removeRecentSearch
 19069  clearRecentSearches
 19073  renderRecentSearchesDropdown
 19111  setupRecentSearches
 19140  openMobileSearch
 19145  closeMobileSearch
 19153  toggleNavItem
 19244  _openInPcSlicer
 19267  _slicerLabel
 19269  _confirmSendToSlicer
 19436  window.selectFolderFiles
 19453  updateFolderSelectionBar
 19474  window.sendFolderSelectionToSlicer
 19484  window.clearFolderSelection
 19495  window.testFolderFiles
 19496  window.testBatchSend
 19497  window.testBatchPreview
 19515  loadRepairFiles
 19536  _repairCountLabel
 19540  updateRepairHero
 19557  renderRepairFiles
 19575  scanUnanalyzedFiles
 19625  updateRepairBadge
 19633  showRepairDiff
 19678  window.repairFile
 19723  window.repairAndRegenThumb
 19772  loadConverterFiles
 19787  getConverterFilteredList
 19802  renderConverterFiles
 19834  window.toggleConverterFileSelection
 19842  updateConverterActionState
 19864  window.convertSingleFile
 20247  checkPrinterCompatibility
 20283  displayCompatibilityIndicator
 20333  window.addPrinter
 20428  window.loadBambuddyPrinters
 20449  window.editPrinter
 20517  window.loadStats
 20636  _getRatingReasonLabels
 20648  _renderHistoryCostBadge
 20662  toggleCostEditor
 20685  saveHistoryCost
 20721  _renderHistoryRatingBlock
 20744  _resetHistoryRating
 20759  toggleFailureReasonPicker
 20773  _onFailureReasonChange
 20786  confirmFailureRating
 20796  rateHistoryEntry
 20818  _populateHistoryPlatformFilter
 20831  window.applyHistoryFilters
 20835  window.resetHistoryFilters
 20847  _historyFilterParams
 20860  _historyWeekLabel
 20871  _renderHistoryPager
 20884  window.historyGoToWeek
 20890  window.loadHistory
 21005  _refreshHistoryDay
 21014  _historyTraceChip
 21022  _historyTraceButton
 21030  window.toggleHistoryDay
 21038  _checkHistoryFileExists
 21048  window.viewHistoryFile
 21056  window.reprintHistoryFile
 21065  loadDownloadHistory
 21111  _blinkFileCard
 21131  _resolveLibraryPath
 21141  window.goToFileInLibrary
 21210  window.clearDownloadHistory
 21222  window.deleteHistoryEntry
 21236  window.clearAllHistory
 21253  loadPrinters
 21264  formatDuration
 21274  renderPrinters
 21328  _setupPrinterCardCameras
 21346  _startPrinterCardCamera
 21363  _stopPrinterCardCamera
 21376  _isResin
 21377  _printerOfflineLogoHtml
 21383  _setPrinterCardOffline
 21404  stopAllPrinterCardCameras
 21410  _costElecLabel
 21412  getPrinterIcon
 21420  _renderSpoolChips
 21447  _miniWidgetSuppressed
 21451  _applyMiniWidgetVisibility
 21463  _updateMiniPrinterWidget
 21490  window.dismissMiniPrinterWidget
 21496  window._openMiniWidgetTarget
 21506  _normalizePrintJobName
 21516  _findLibraryFileForPrintJob
 21531  _printJobThumbError
 21537  _updatePrinterCardJob
 21568  initAccountCardsCollapsible
 21597  refreshAllPrinters
 21684  _checkMaintenanceBadge
 21707  openMaintenanceModal
 21856  renderMaintenanceBrandRecommendations
 21879  onMaintenanceBrandChange
 21895  quickAddRecommendedTask
 21912  loadMaintenanceTasks
 21940  renderMaintenanceTasks
 21983  toggleEditMaintenanceTask
 22007  saveMaintenanceTaskEdit
 22031  addMaintenanceTask
 22055  resetMaintenanceTask
 22069  deleteMaintenanceTask
 22083  addManualHours
 22105  startMaintenanceDueChecker
 22111  checkMaintenanceDueGlobal
 22128  showMaintenanceAlertPopup
 22152  checkLowStockOnStartup
 22164  showLowStockToast
 22200  showLowStockListPopup
 22234  _openShopUrl
 22238  showLowStockShopPopup
 22376  openPrinterMonitor
 22400  initMonitorUI
 22462  fetchAndUpdateMonitor
 22469  updateMonitorUI
 22544  _formatPrinterFinishedAt
 22557  loadPrinterCamera
 22591  closePrinterMonitor
 22605  renderTempRow
 22614  refreshPrinterStatus
 22619  deletePrinter
 22637  window.openAddPrinterModal
 22654  _printerTypeLabel
 22659  window.discoverPrinters
 22699  window.applyDiscoveredPrinter
 22725  window.togglePrinterFields
 22774  window.manualCheckUpdate
 23109  window.showQuitConfirmation
 23156  loadAppVersion
 23182  onDiagnosticAccordToggle
 23197  refreshDebugSessionStatus
 23211  enableDebugSessionAndRestart
 23239  startDiagnosticConsolePoll
 23249  stopDiagnosticConsolePoll
 23255  pollDiagnosticConsole
 23290  _journalFolder
 23296  openJournalModal
 23302  loadJournal
 23333  undoJournalEntry
 23345  _loadDashboardHealth
 23366  openHealthAlertsPopup
 23400  _trashKindLabel
 23404  _trashLeft
 23410  _trashSub
 23419  _fetchTrashItems
 23428  _updateTrashBadge
 23434  refreshTrashBadge
 23440  showTrashedToast
 23455  _loadDashboardTrash
 23475  _trashRefreshViews
 23484  restoreTrashItem
 23500  window.restoreTrashBatch
 23502  purgeTrashItem
 23515  emptyTrash
 23528  saveTrashRetention
 23536  openTrashModal
 23542  loadTrashModal
 23571  _loadDashboardChangelog
 23591  _healthDuration
 23596  _healthRows
 23618  refreshDiagnosticHealth
 23639  copyDiagnosticHealth
 23657  cancelIntegrityCheck
 23663  cancelThumbQueue
 23675  clearDiagnosticConsole
 23681  exportDiagnosticLogs
 25639  _applyCostSpoolSelection
 25651  _applyCostPrinterSelection
 26544  _isHiddenPlatePath
 26548  projectFileThumb
 26559  window.openProjectFile3D
 26574  window.openProjectFileInSlicer
 26580  refreshProjectsViews
 26589  _pickerShowError
 26595  _pickerClearError
 26607  renderProjectsGrid
 26643  window.setProjectsFilter
 26650  loadProjects
 26670  renderProjectCard
 26704  window.openProjectFormModal
 26748  window.saveProjectForm
 26786  window.deleteProjectConfirm
 26800  window.openProjectDetailModal
 26824  _gcodeItemHtml
 26854  window.openProjectGcodeInSlicer
 26867  window.downloadProjectGcode
 26893  _projectGcodeSectionHtml
 26906  window.uploadProjectGcodes
 26927  window.openFileGcodesModal
 26949  _renderFileGcodes
 26967  window.uploadFileGcodes
 26988  window.deleteFileGcode
 26998  window.saveProjectGcodeNotes
 27006  window.deleteProjectGcode
 27015  refreshProjectDetail
 27069  _scheduleProjectDetailRefresh
 27098  window.updateProjectFileQty
 27118  window.setProjectFileNeeded
 27133  window.removeProjectFile
 27147  window.openProjectFilePicker
 27154  window.openAddToProjectModal
 27233  window.openProjectFormForFile
 27240  window.confirmAddFileToProjects
 27260  window.confirmAddFilesToProject
 27281  window.openSelectionProjectModal
 27314  window.selectionOpenNewProject
 27321  window.selectionOpenExistingProjectList
 27350  window.confirmSendSelectionToProjects
 27372  _detectMobileBrowserContext
 27387  _renderPwaBrowserHint
 27419  window.openRemoteQRModal
 27425  window.openApkQRModal
 27447  window.copyApkDownloadUrl
 27458  window.setQrFormat
 27470  _loadQrCode
 27503  window.toggleRemoteAccessEnabled
 27530  window.loadRemoteAccess
 27609  window.saveFixedRemoteAccess
 27641  window.disableFixedRemoteAccess
 27662  window.saveCustomRemoteAccess
 27695  window.disableCustomRemoteAccess
 27716  window.copyRemoteUrl
 27859  suggestBedSize
 27869  applyBedSizeSuggestion
 27896  _reportRoundRect
 27900  _reportFit
 27906  _reportLoadImage
 27914  _renderPrintReportCanvas
 28006  window.openPrintReport
 28066  _workshopStatusInfo
 28073  _workshopTileHtml
 28100  _workshopRefresh
 28122  _workshopTick
 28126  _workshopKeepAwake
 28129  window.openWorkshopMode
 28186  window.onPrinterMeterKindChange
 28199  _collectMeterConfig
 28212  _fillMeterFields
 28225  window.testPrinterMeter
 28256  _refreshMeters
 28273  _startMeterPolling
 28278  window.openEnergyModal
 28298  _renderEnergy
 28331  window.deleteEnergySession
 28340  _fmtBytes
 28341  window.openTimelapseModal
 28361  _renderTimelapseList
 28396  window.saveTimelapseInterval
 28404  window.deleteTimelapse
 28412  loadTimelapsesPage
 28441  window.openStatusLinksModal
 28510  _acctCollapsedState
 28511  _acctSaveCollapsed
 28512  _acctResetOpen
 28514  refreshAcctModelsNav
 28541  _acctDate
 28547  _acctCard
 28575  loadAcctModels
 28621  _acctDestPopup
 28698  _acctDownloadUrls
 28760  runAcctDiagnostic
 28784  loadPrintablesAccount
 28796  savePrintablesAccount
 28809  disconnectPrintables
 28819  exportSpoolTag
 28832  _ofdLoadStatus
 28856  _ofdSearch
 28882  _ofdAdd
 28897  _ofdRefresh
 28909  _ofdImportFile
 28924  _optPick
 28943  _optImport
 28958  _ofdTab
 28969  openFilamentCatalogModal
 29155  _fetchPrintedFiles
 29161  _printedBaseName
 29162  _printedBadges
 29169  _printedWhen
 29174  removePrintedFile
 29190  loadPrintedPage
 29197  renderPrintedPage
 29241  _loadDashboardPrinted
 29332  runMerge3mf
 29408  _refreshLicenseBadge
 29422  _initLicenseBadge
 29517  _getUsageProfile
 29518  applyUsageProfile
 29702  window.StellioServerSlice
 29848  window.StellioExt
 30200  _collapseAllSections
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

### `interface/suite.js` (41 fonctions de premier niveau)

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
   556  openSkipped
   602  installFlow
   888  plateEditor
  1126  refreshSvgLibNav
  1135  svglFiltered
  1140  svglCard
  1150  svglPaint
  1160  svglOpenInPlugin
  1167  svglEditName
  1187  svglEditTags
  1343  serverEdition
  1345  build
  1348  addReset
  1363  show
  1378  onShow
  1387  onShowPlugins
  1396  open
  1413  pvTheme
  1418  pvPost
  1419  pvApi
  1441  pvOpenPlugin
  1478  busyRunning
  1508  openPluginView
  1524  paintPluginNav
  1530  refreshPluginNav
  1539  wirePluginNav
  1551  applyHostFeatures
  1577  registerTab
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
| `de.json` | 4344 |
| `en.json` | 4344 |
| `es.json` | 4344 |
| `fr.json` | 4344 |
| `it.json` | 4344 |
| `ja.json` | 4344 |
| `pt.json` | 4344 |
| `zh.json` | 4344 |

## 8. Autres dossiers

| Dossier | Contenu | Fichiers |
|---|---|---|
| `tests/` | tests Pytest (API, navigateur avec Playwright) et vérifications du relais en Node (`*.mjs`) | 148 |
| `tools/` | outils de maintenance (génération de cartes, signature de plugins, notes de version, démarrage à blanc) | 451 |
| `sdk/` | SDK Python et JavaScript de l'API publique | 15 |
| `browser-extension/` | extension « Envoyer vers Stellio » (Chrome, Edge, Firefox) | 9 |
| `relay/` | relais Cloudflare Worker des signalements (issues GitHub) et nettoyage des pièces jointes | 5 |
| `apk-src/` | application Android compagnon (Java) | 22 |
| `packaging/` | lanceur et fichiers de construction des installateurs | 3 |
| `docs/` | documentation (architecture, sécurité, API, plugins, confidentialité, traductions du README) | 265 |
| `.github/` | workflows de construction, de signature et de publication | 14 |

Tests : 137 fichiers `tests/test_*.py`. Instantané des routes : `docs/routes.json` (`python tests/route_contract.py --update` après un ajout de route).
