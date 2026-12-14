<?php
// Stats emails. Run by an hourly cron job (Hostinger). Command line only.
// Daily mode: yesterday's report once a day at the hour set on the stats page (India time).
// Hourly mode: the hour that just ended, every hour, plus the daily report at the set hour.
if (PHP_SAPI !== 'cli') { http_response_code(404); exit; }
require __DIR__ . '/_stats_lib.php';
$cfg = ff_settings();
$dir = ff_dir(); $out = [];
if (($cfg['freq'] ?? 'daily') === 'hourly') {
  $t0 = strtotime(date('Y-m-d H:00:00')) - 3600;
  $mark = $dir . '/sent-h-' . date('Y-m-d-H', $t0);
  if (!is_file($mark)) { $e = ''; $ok = ff_send_hourly($t0, $e); if ($ok) @touch($mark); $out[] = 'hourly ' . ($ok ? 'sent' : 'not sent: ' . $e); }
}
if (!empty($cfg['on']) && (int)date('G') === (int)$cfg['hour']) {
  $mark = $dir . '/sent-' . date('Y-m-d');
  if (!is_file($mark)) { $y = date('Y-m-d', strtotime('-1 day')); $e = ''; $ok = ff_send_report([$y], 'Yesterday, ' . date('D j M Y', strtotime($y)), $e); if ($ok) @touch($mark); $out[] = 'daily ' . ($ok ? 'sent' : 'not sent: ' . $e); }
}
foreach (glob($dir . '/sent-*') ?: [] as $f) if (filemtime($f) < time() - 7 * 86400) @unlink($f);
echo $out ? implode("\n", $out) . "\n" : "nothing due\n";
