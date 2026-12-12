<?php
// Flying Frames poll counter.
// GET  /api/poll.php?ids=a,b      -> vote counts for those polls
// POST /api/poll.php {poll, option} -> records one vote, returns counts
// Votes are stored OUTSIDE the website folder (so deploys never wipe them), in ../../ff-data/poll-votes.json.
header('Content-Type: application/json; charset=utf-8');
header('Cache-Control: no-store');
header('X-Robots-Tag: noindex');

function out($code, $data) { http_response_code($code); echo json_encode($data); exit; }

$polls = json_decode(@file_get_contents(__DIR__ . '/polls.json'), true);
if (!is_array($polls)) out(500, ['error' => 'config']);

// storage location: outside public_html; fall back to a locked folder inside it
$dir = dirname(__DIR__, 2) . '/ff-data';
if (!is_dir($dir)) @mkdir($dir, 0750, true);
if (!is_dir($dir) || !is_writable($dir)) {
  $dir = dirname(__DIR__) . '/_data';
  if (!is_dir($dir)) { @mkdir($dir, 0750, true); @file_put_contents($dir . '/.htaccess', "Require all denied\n"); }
}
$file = $dir . '/poll-votes.json';

$fp = @fopen($file, 'c+');
if (!$fp) out(500, ['error' => 'storage']);
$method = $_SERVER['REQUEST_METHOD'] ?? 'GET';
flock($fp, $method === 'POST' ? LOCK_EX : LOCK_SH);
$raw = stream_get_contents($fp);
$db = $raw ? json_decode($raw, true) : [];
if (!is_array($db)) $db = [];
if (!isset($db['votes'])) $db['votes'] = [];
if (!isset($db['ip'])) $db['ip'] = [];

function counts($db, $polls, $id) {
  $n = count($polls[$id]['options']);
  $c = array_fill(0, $n, 0);
  foreach (($db['votes'][$id] ?? []) as $i => $v) if (isset($c[$i])) $c[$i] = (int)$v;
  return ['counts' => $c, 'total' => array_sum($c)];
}

if ($method === 'POST') {
  // only accept votes sent from the site itself
  $origin = $_SERVER['HTTP_ORIGIN'] ?? ($_SERVER['HTTP_REFERER'] ?? '');
  if (!preg_match('#^https?://(www\.)?flyingframes\.in|^http://localhost(:\d+)?#', $origin)) { flock($fp, LOCK_UN); out(403, ['error' => 'origin']); }
  $in = json_decode(file_get_contents('php://input'), true);
  $id = is_array($in) ? (string)($in['poll'] ?? '') : '';
  $opt = is_array($in) && isset($in['option']) ? (int)$in['option'] : -1;
  if (!isset($polls[$id]) || ($polls[$id]['status'] ?? '') !== 'ongoing' || $opt < 0 || $opt >= count($polls[$id]['options'])) {
    flock($fp, LOCK_UN); out(400, ['error' => 'invalid']);
  }
  // light abuse limit: at most 30 votes per network per poll per day (many phones share one IP)
  $key = $id . ':' . gmdate('Ymd') . ':' . substr(hash('sha256', ($_SERVER['REMOTE_ADDR'] ?? '') . 'ff-salt-2026'), 0, 16);
  foreach (array_keys($db['ip']) as $k) if (substr($k, strpos($k, ':') + 1, 8) !== gmdate('Ymd')) unset($db['ip'][$k]);
  $db['ip'][$key] = ($db['ip'][$key] ?? 0) + 1;
  if ($db['ip'][$key] > 30) { flock($fp, LOCK_UN); out(429, ['error' => 'limit', 'result' => counts($db, $polls, $id)]); }
  if (!isset($db['votes'][$id])) $db['votes'][$id] = [];
  $db['votes'][$id][$opt] = ($db['votes'][$id][$opt] ?? 0) + 1;
  ftruncate($fp, 0); rewind($fp); fwrite($fp, json_encode($db)); fflush($fp);
  flock($fp, LOCK_UN);
  out(200, ['ok' => true, 'result' => counts($db, $polls, $id)]);
}

flock($fp, LOCK_UN);
$ids = array_filter(explode(',', $_GET['ids'] ?? ''));
if (!$ids) $ids = array_keys($polls);
$res = [];
foreach ($ids as $id) if (isset($polls[$id])) $res[$id] = counts($db, $polls, $id);
out(200, $res);
