<?php
// Daily stats email. Run by an hourly cron job; sends once a day at the hour set on the stats page (IST).
// Command line only.
if (PHP_SAPI !== 'cli') { http_response_code(404); exit; }
require __DIR__ . '/_stats_lib.php';
$cfg = ff_settings();
$force = in_array('--now', $argv ?? [], true);
if (!$force && (empty($cfg['on']) || (int)date('G') !== (int)$cfg['hour'])) exit(0);
$today = date('Y-m-d');
$mark = ff_dir() . '/sent-' . $today;
if (!$force && is_file($mark)) exit(0);
$y = date('Y-m-d', strtotime('-1 day'));
$ok = ff_send_report([$y], 'Yesterday, ' . date('D j M Y', strtotime($y)));
if ($ok && !$force) @touch($mark);
// tidy old markers
foreach (glob(ff_dir() . '/sent-*') ?: [] as $f) if (filemtime($f) < time() - 7 * 86400) @unlink($f);
echo $ok ? "sent\n" : "not sent\n";
