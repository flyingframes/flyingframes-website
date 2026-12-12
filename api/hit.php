<?php
// Records one page view or click from flyingframes.in (sent by assets/site.js). Returns 204.
require __DIR__ . '/_stats_lib.php';
header('Cache-Control: no-store');
header('X-Robots-Tag: noindex');
function done() { http_response_code(204); exit; }
if (($_SERVER['REQUEST_METHOD'] ?? '') !== 'POST') done();
$origin = $_SERVER['HTTP_ORIGIN'] ?? ($_SERVER['HTTP_REFERER'] ?? '');
if (!preg_match('#^https://(www\.)?flyingframes\.in(/|$)|^http://localhost(:\d+)?(/|$)#', $origin)) done();
if (($_COOKIE['ff_me'] ?? '') === '1') done();
$ua = (string)($_SERVER['HTTP_USER_AGENT'] ?? '');
if (ff_is_bot($ua)) done();
$raw = file_get_contents('php://input', false, null, 0, 4096);
$in = json_decode($raw, true);
if (!is_array($in)) done();
$k = ($in['k'] ?? '') === 'ev' ? 'ev' : 'pv';
$clip = function ($s, $n) { return mb_substr(preg_replace('/[\x00-\x1f]/u', '', (string)$s), 0, $n); };
$path = $clip($in['p'] ?? '/', 120);
if ($path === '' || $path[0] !== '/') $path = '/';
$ip = ff_client_ip();
$row = ['t' => time(), 'k' => $k, 'p' => $path, 'v' => substr(hash('sha256', $ip . '|' . $ua . '|' . date('Y-m-d') . '|' . FF_SALT), 0, 12)];
if ($k === 'ev') {
  $n = preg_replace('/[^a-z_]/', '', strtolower((string)($in['n'] ?? '')));
  if ($n === '' || strlen($n) > 40) done();
  $row['n'] = $n; $row['x'] = $clip($in['x'] ?? '', 90);
} else {
  $row['x'] = $clip($in['x'] ?? '', 120);
  $row['s'] = ff_source((string)($in['r'] ?? ''), (string)($in['u'] ?? ''));
  $row['d'] = ff_device($ua);
  $row['g'] = ff_geo($ip);
}
@file_put_contents(ff_dir() . '/' . date('Y-m-d') . '.jsonl', json_encode($row, JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES) . "\n", FILE_APPEND | LOCK_EX);
done();
