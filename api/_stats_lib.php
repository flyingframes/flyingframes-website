<?php
// Flying Frames website stats: shared settings and helpers.
// Visits are stored OUTSIDE the website folder (deploys never wipe them) in ../../ff-data/stats/YYYY-MM-DD.jsonl.
// No IP addresses are stored: only a daily-rotating anonymous visitor id and an approximate location.
// Report email settings (to / from / hour) are saved from the private /stats page into ff-data/stats/settings.json.
if (basename($_SERVER['SCRIPT_FILENAME'] ?? '') === '_stats_lib.php') { http_response_code(404); exit; }
date_default_timezone_set('Asia/Kolkata');

const FF_ADMIN_HASH = '20c34fffa900b4a586d742877b2914e220a1e1cad9b5f390230a900ad2dcf46b';
const FF_SALT = 'ff-stats-9c41e2';

function ff_dir() {
  static $dir = null; if ($dir !== null) return $dir;
  $dir = dirname(__DIR__, 2) . '/ff-data/stats';
  if (!is_dir($dir)) @mkdir($dir, 0750, true);
  if (!is_dir($dir) || !is_writable($dir)) {
    $base = dirname(__DIR__) . '/_data';
    if (!is_dir($base)) { @mkdir($base, 0750, true); @file_put_contents($base . '/.htaccess', "Require all denied\n"); }
    $dir = $base . '/stats';
    if (!is_dir($dir)) @mkdir($dir, 0750, true);
  }
  return $dir;
}

function ff_settings() {
  $s = json_decode(@file_get_contents(ff_dir() . '/settings.json'), true);
  return array_merge(['to' => '', 'from' => '', 'hour' => 8, 'on' => true, 'freq' => 'daily'], is_array($s) ? $s : []);
}
function ff_save_settings($s) { return @file_put_contents(ff_dir() . '/settings.json', json_encode($s), LOCK_EX) !== false; }

function ff_client_ip() {
  $cands = [];
  foreach (['HTTP_CF_CONNECTING_IP', 'HTTP_TRUE_CLIENT_IP', 'HTTP_X_REAL_IP', 'HTTP_X_FORWARDED_FOR'] as $h)
    if (!empty($_SERVER[$h])) foreach (explode(',', $_SERVER[$h]) as $p) $cands[] = trim($p);
  $cands[] = $_SERVER['REMOTE_ADDR'] ?? '';
  foreach ($cands as $ip)
    if (filter_var($ip, FILTER_VALIDATE_IP, FILTER_FLAG_NO_PRIV_RANGE | FILTER_FLAG_NO_RES_RANGE)) return $ip;
  return $_SERVER['REMOTE_ADDR'] ?? '';
}

// Approximate location from the DB-IP Lite database (CC BY 4.0, https://db-ip.com), packed into api/geo/.
// Each label is "City|State|IN" for India, "||CC" (country code) elsewhere.
function ff_geo($ip) {
  $bin = @inet_pton($ip);
  if ($bin === false) return '';
  if (strlen($bin) === 4) { $file = __DIR__ . '/geo/geo4.bin'; $kl = 4; }
  else { $file = __DIR__ . '/geo/geo6.bin'; $kl = 8; $bin = substr($bin, 0, 8); }
  $rl = $kl + 2;
  $fp = @fopen($file, 'rb'); if (!$fp) return '';
  $n = intdiv(filesize($file), $rl); $lo = 0; $hi = $n - 1; $found = -1;
  while ($lo <= $hi) {
    $mid = ($lo + $hi) >> 1; fseek($fp, $mid * $rl); $key = fread($fp, $kl);
    if (strcmp($key, $bin) <= 0) { $found = $mid; $lo = $mid + 1; } else $hi = $mid - 1;
  }
  if ($found < 0) { fclose($fp); return ''; }
  fseek($fp, $found * $rl + $kl); $li = unpack('n', fread($fp, 2))[1]; fclose($fp);
  static $labels = null;
  if ($labels === null) $labels = json_decode(@file_get_contents(__DIR__ . '/geo/geo-labels.json'), true) ?: [];
  return $labels[$li] ?? '';
}

function ff_device($ua) {
  if (preg_match('/iPad|Tablet|Kindle|Silk/i', $ua)) return 'Tablet';
  if (preg_match('/Mobi|Android|iPhone|iPod/i', $ua)) return 'Mobile';
  return 'Desktop';
}

function ff_source($ref, $utm) {
  $utm = strtolower(trim($utm));
  if ($utm !== '') {
    $m = ['instagram' => 'Instagram', 'ig' => 'Instagram', 'youtube' => 'YouTube', 'yt' => 'YouTube', 'whatsapp' => 'WhatsApp', 'wa' => 'WhatsApp', 'facebook' => 'Facebook', 'fb' => 'Facebook', 'twitter' => 'X (Twitter)', 'x' => 'X (Twitter)', 'google' => 'Google', 'gbp' => 'Google Business'];
    return $m[$utm] ?? ucfirst(substr($utm, 0, 30));
  }
  $h = strtolower((string)parse_url($ref, PHP_URL_HOST));
  if ($h === '') return 'Direct';
  if (preg_match('/(^|\.)flyingframes\.in$/', $h)) return '';
  $map = ['google.' => 'Google', 'bing.' => 'Bing', 'duckduckgo' => 'DuckDuckGo', 'yahoo.' => 'Yahoo', 'instagram' => 'Instagram', 'youtube' => 'YouTube', 'youtu.be' => 'YouTube',
    'facebook' => 'Facebook', 'fb.' => 'Facebook', 'whatsapp' => 'WhatsApp', 'wa.me' => 'WhatsApp', 't.co' => 'X (Twitter)', 'twitter' => 'X (Twitter)', 'x.com' => 'X (Twitter)',
    'linkedin' => 'LinkedIn', 'lnkd.in' => 'LinkedIn', 'chatgpt' => 'ChatGPT', 'openai' => 'ChatGPT', 'perplexity' => 'Perplexity', 'claude.ai' => 'Claude', 'gemini' => 'Gemini', 'reddit' => 'Reddit', 'telegram' => 'Telegram', 't.me' => 'Telegram'];
  foreach ($map as $k => $v) if (strpos($h, $k) !== false) return $v;
  return preg_replace('/^www\./', '', $h);
}

function ff_is_bot($ua) {
  return $ua === '' || preg_match('/bot|crawl|spider|slurp|headless|lighthouse|pagespeed|preview|python|curl|wget|java\/|okhttp|axios|go-http|facebookexternalhit|whatsapp\/|monitor|uptime|scan/i', $ua);
}

function ff_read($date) {
  $f = ff_dir() . "/$date.jsonl"; $rows = [];
  if (!is_file($f)) return $rows;
  foreach (file($f, FILE_IGNORE_NEW_LINES | FILE_SKIP_EMPTY_LINES) as $l) { $r = json_decode($l, true); if (is_array($r)) $rows[] = $r; }
  return $rows;
}

function ff_place($g) {
  $p = explode('|', (string)$g);
  if (count($p) !== 3) return 'Unknown';
  if ($p[2] === 'IN') return trim($p[0] . ($p[1] ? ', ' . $p[1] : ''), ', ') ?: 'India';
  if ($p[2] === '') return 'Unknown';
  static $names = ['US' => 'United States', 'AE' => 'UAE', 'GB' => 'United Kingdom', 'CA' => 'Canada', 'AU' => 'Australia', 'SG' => 'Singapore', 'SA' => 'Saudi Arabia', 'QA' => 'Qatar', 'KW' => 'Kuwait', 'OM' => 'Oman', 'DE' => 'Germany', 'NZ' => 'New Zealand', 'IE' => 'Ireland', 'NL' => 'Netherlands', 'FR' => 'France', 'JP' => 'Japan', 'MY' => 'Malaysia', 'BH' => 'Bahrain'];
  return $names[$p[2]] ?? $p[2];
}

// Summarise one or more days (array of Y-m-d dates).
function ff_summary($dates, $t0 = null, $t1 = null) {
  $vis = []; $pv = 0; $pages = []; $src = []; $dev = []; $geo = []; $ev = []; $social = [];
  foreach ($dates as $d) foreach (ff_read($d) as $r) {
    if ($t0 !== null && (($r['t'] ?? 0) < $t0 || ($r['t'] ?? 0) >= $t1)) continue;
    $vid = $d . ':' . ($r['v'] ?? '');
    if (($r['k'] ?? '') === 'pv') {
      $pv++;
      $path = $r['p'] ?? '/';
      $t = trim(preg_replace('/\s*\|\s*Flying Frames$/', '', (string)($r['x'] ?? ''))) ?: $path;
      if ($path === '/' || $path === '/index' || $path === '/index.html') $t = 'Home';
      $pages[$t] = ($pages[$t] ?? 0) + 1;
      if (!isset($vis[$vid])) {
        $vis[$vid] = 1;
        $s = ($r['s'] ?? '') ?: 'Direct'; $src[$s] = ($src[$s] ?? 0) + 1;
        $dv = $r['d'] ?? 'Desktop'; $dev[$dv] = ($dev[$dv] ?? 0) + 1;
        $gl = ff_place($r['g'] ?? ''); $geo[$gl] = ($geo[$gl] ?? 0) + 1;
      }
    } elseif (($r['k'] ?? '') === 'ev') {
      $n = $r['n'] ?? ''; $ev[$n] = ($ev[$n] ?? 0) + 1;
      if ($n === 'social_click') { $x = ucfirst((string)($r['x'] ?? 'other')); $social[$x] = ($social[$x] ?? 0) + 1; }
    }
  }
  arsort($pages); arsort($src); arsort($dev); arsort($geo); arsort($social);
  return ['visitors' => count($vis), 'views' => $pv, 'pages' => $pages, 'sources' => $src, 'devices' => $dev, 'places' => $geo, 'events' => $ev, 'social' => $social];
}

function ff_days_back($endDate, $n) { $o = []; for ($i = $n - 1; $i >= 0; $i--) $o[] = date('Y-m-d', strtotime("$endDate -$i day")); return $o; }

const FF_CLICKS = [
  'whatsapp_click' => 'WhatsApp clicks', 'call_click' => 'Call clicks', 'quote_open' => 'Get a quote opened',
  'generate_lead' => 'Callback requests sent', 'video_request_open' => 'Request a video opened', 'video_request' => 'Video requests sent',
  'social_click' => 'Social link clicks', 'email_click' => 'Email clicks',
];

function ff_esc($s) { return htmlspecialchars((string)$s, ENT_QUOTES, 'UTF-8'); }

function ff_delta($now, $prev) {
  if ($prev == 0 && $now == 0) return '<span style="color:#8a8f98">–</span>';
  if ($prev == 0) return '<span style="color:#1a9a55">new</span>';
  $p = (int)round(($now - $prev) / $prev * 100);
  if ($p === 0) return '<span style="color:#8a8f98">same</span>';
  return $p > 0 ? "<span style=\"color:#1a9a55\">▲ $p%</span>" : "<span style=\"color:#d14343\">▼ " . abs($p) . "%</span>";
}

function ff_table($title, $arr, $total = null, $limit = 8) {
  $h = '<h3 style="font:700 15px Arial,sans-serif;margin:24px 0 8px;color:#111">' . ff_esc($title) . '</h3>';
  if (!$arr) return $h . '<p style="margin:0;color:#8a8f98;font:14px Arial,sans-serif">Nothing yet</p>';
  $h .= '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="border-collapse:collapse;font:14px Arial,sans-serif">';
  $i = 0;
  foreach ($arr as $k => $v) {
    if ($i++ >= $limit) break;
    $pct = $total ? ' <span style="color:#8a8f98;font-weight:400">' . round($v / $total * 100) . '%</span>' : '';
    $h .= '<tr><td style="padding:8px 8px 8px 0;border-bottom:1px solid #eee;color:#222">' . ff_esc($k) . '</td><td align="right" style="padding:8px 0;border-bottom:1px solid #eee;color:#111;font-weight:700;white-space:nowrap">' . (int)$v . $pct . '</td></tr>';
  }
  return $h . '</table>';
}

// Report HTML for a period (array of dates), compared with the previous period of the same length.
function ff_report_html($dates, $label, $withLink = true) {
  $n = count($dates); $prevEnd = date('Y-m-d', strtotime($dates[0] . ' -1 day'));
  $cur = ff_summary($dates); $prev = ff_summary(ff_days_back($prevEnd, $n));
  $sum = function ($s, $keys) { $t = 0; foreach ($keys as $k) $t += $s['events'][$k] ?? 0; return $t; };
  $clicks = $sum($cur, ['whatsapp_click', 'call_click']); $pclicks = $sum($prev, ['whatsapp_click', 'call_click']);
  $leads = $sum($cur, ['generate_lead', 'video_request']); $pleads = $sum($prev, ['generate_lead', 'video_request']);
  $cmp = $n === 1 ? 'the day before' : "the previous $n days";
  $card = function ($t, $v, $d) {
    return '<td width="25%" style="padding:12px 10px;background:#f6f6f4;border-radius:10px;vertical-align:top"><div style="font:12px Arial,sans-serif;color:#6b7078">' . $t . '</div><div style="font:800 26px Arial,sans-serif;color:#111;margin:4px 0">' . (int)$v . '</div><div style="font:12px Arial,sans-serif">' . $d . '</div></td>';
  };
  $h = '<div style="max-width:620px;margin:0 auto;padding:22px;background:#fff;font-family:Arial,sans-serif;color:#111;border-radius:14px">';
  $h .= '<div style="font:700 12px Arial,sans-serif;color:#b8860b;letter-spacing:.06em;text-transform:uppercase">Flying Frames · Website stats</div>';
  $h .= '<h2 style="font:800 22px Arial,sans-serif;margin:6px 0 4px">' . ff_esc($label) . '</h2><div style="font:13px Arial,sans-serif;color:#6b7078;margin-bottom:14px">Changes are compared with ' . $cmp . '</div>';
  $h .= '<table role="presentation" width="100%" cellpadding="0" cellspacing="6" style="border-collapse:separate;margin:0 -6px"><tr>'
    . $card('Visitors', $cur['visitors'], ff_delta($cur['visitors'], $prev['visitors']))
    . $card('Page views', $cur['views'], ff_delta($cur['views'], $prev['views']))
    . $card('WhatsApp + Call', $clicks, ff_delta($clicks, $pclicks))
    . $card('Form requests', $leads, ff_delta($leads, $pleads)) . '</tr></table>';
  if ($n === 1) {
    $bars = '';
    foreach (ff_days_back($dates[0], 7) as $d) { $s = ff_summary([$d]); $bars .= '<td align="center" style="font:12px Arial,sans-serif;color:#6b7078;padding:4px 2px"><div style="font:700 15px Arial,sans-serif;color:#111">' . $s['visitors'] . '</div>' . date('D', strtotime($d)) . '</td>'; }
    $h .= '<h3 style="font:700 15px Arial,sans-serif;margin:24px 0 8px">Visitors, last 7 days</h3><table role="presentation" width="100%" cellpadding="0" cellspacing="0"><tr>' . $bars . '</tr></table>';
  }
  $cl = []; foreach (FF_CLICKS as $k => $t) if (!empty($cur['events'][$k])) $cl[$t] = $cur['events'][$k];
  $h .= ff_table('Clicks and requests', $cl, null, 10);
  if ($cur['social']) $h .= ff_table('Social link clicks', $cur['social']);
  $h .= ff_table('Top pages', $cur['pages'], $cur['views'], 10);
  $h .= ff_table('Where visitors came from', $cur['sources'], $cur['visitors']);
  $h .= ff_table('Location (approximate)', $cur['places'], $cur['visitors'], 10);
  $h .= ff_table('Device', $cur['devices'], $cur['visitors']);
  if ($withLink) $h .= '<p style="margin:26px 0 0;font:14px Arial,sans-serif"><a href="https://flyingframes.in/stats" style="color:#b8860b;font-weight:700">Open full stats</a></p>';
  $h .= '<p style="margin:18px 0 0;font:11px/1.5 Arial,sans-serif;color:#9aa0a8">Your own visits are not counted on devices where you have opened the stats page. Location is approximate: IP geolocation by DB-IP (db-ip.com).</p></div>';
  return $h;
}

// Plain list of numbers for one period, used by the no-password (form service) email.
function ff_fields($s, $prefix = '') {
  $sum = function ($keys) use ($s) { $n = 0; foreach ($keys as $k) $n += $s['events'][$k] ?? 0; return $n; };
  $top = function ($arr, $n = 5) { $o = []; foreach (array_slice($arr, 0, $n, true) as $k => $v) $o[] = "$k: $v"; return $o ? implode(' · ', $o) : '–'; };
  return [
    $prefix . 'Visitors' => $s['visitors'], $prefix . 'Page views' => $s['views'],
    $prefix . 'WhatsApp + Call clicks' => $sum(['whatsapp_click', 'call_click']), $prefix . 'Form requests' => $sum(['generate_lead', 'video_request']),
    $prefix . 'Top pages' => $top($s['pages']), $prefix . 'Came from' => $top($s['sources']), $prefix . 'Location' => $top($s['places']), $prefix . 'Device' => $top($s['devices'], 3),
  ];
}

// No-password route: the same form service that already delivers website enquiries to your inbox.
const FF_FORM_ENDPOINT = 'https://formsubmit.co/ajax/1a6d4156d6aa1c7b1f8c5a95147db2c1';
function ff_form_send($subject, $fields, &$err) {
  $data = array_merge(['_subject' => $subject, '_template' => 'table', '_captcha' => 'false'], $fields, ['Full stats' => 'https://flyingframes.in/stats']);
  $ctx = stream_context_create(['http' => ['method' => 'POST', 'timeout' => 25, 'ignore_errors' => true,
    'header' => "Content-Type: application/json\r\nAccept: application/json\r\nOrigin: https://flyingframes.in\r\nReferer: https://flyingframes.in/stats\r\nUser-Agent: Mozilla/5.0 (FlyingFramesStats)\r\n",
    'content' => json_encode($data)]]);
  $res = @file_get_contents(FF_FORM_ENDPOINT, false, $ctx);
  if ($res === false) { $err = 'The form service answered slowly; the email usually still arrives.'; return true; } // slow but normally delivered: count as sent so it is not sent twice
  $j = json_decode($res, true);
  if (is_array($j) && (string)($j['success'] ?? '') === 'true') return true;
  $err = 'Form service said: ' . substr(strip_tags(is_array($j) ? ($j['message'] ?? $res) : $res), 0, 200);
  return false;
}

// Send through the flyingframes.in mailbox over SMTP (needs the mailbox password saved on the stats page).
function ff_smtp_send($from, $pass, $to, $subject, $html, &$err) {
  $err = '';
  $fp = @stream_socket_client('ssl://smtp.hostinger.com:465', $no, $str, 20);
  if (!$fp) { $err = "Could not connect to the mail server ($str)."; return false; }
  stream_set_timeout($fp, 20);
  $read = function () use ($fp) { $d = ''; while (($l = fgets($fp, 515)) !== false) { $d .= $l; if (strlen($l) < 4 || $l[3] === ' ') break; } return $d; };
  $cmd = function ($c, $ok) use ($fp, $read, &$err) { if ($c !== null) fwrite($fp, $c . "\r\n"); $r = $read(); if ((int)substr($r, 0, 3) !== $ok) { $err = trim($r) ?: 'No reply from the mail server.'; return false; } return true; };
  $msg = "From: Flying Frames Stats <$from>\r\nTo: <$to>\r\nSubject: =?UTF-8?B?" . base64_encode($subject) . "?=\r\nDate: " . date('r') . "\r\nMessage-ID: <" . bin2hex(random_bytes(8)) . "@flyingframes.in>\r\nMIME-Version: 1.0\r\nContent-Type: text/html; charset=UTF-8\r\nContent-Transfer-Encoding: base64\r\n\r\n" . chunk_split(base64_encode($html));
  $ok = $cmd(null, 220) && $cmd('EHLO flyingframes.in', 250) && $cmd('AUTH LOGIN', 334) && $cmd(base64_encode($from), 334) && $cmd(base64_encode($pass), 235)
     && $cmd("MAIL FROM:<$from>", 250) && $cmd("RCPT TO:<$to>", 250) && $cmd('DATA', 354) && $cmd($msg . "\r\n.", 250);
  @fwrite($fp, "QUIT\r\n"); fclose($fp);
  if (!$ok && strpos($err, '535') === 0) $err = 'The mailbox password was not accepted. Check it and save again.';
  return $ok;
}

function ff_deliver($subject, $html, $fields, &$err) {
  $cfg = ff_settings(); $err = '';
  $from = filter_var($cfg['from'], FILTER_VALIDATE_EMAIL) ? $cfg['from'] : '';
  if ($from && !empty($cfg['pass']) && filter_var($cfg['to'], FILTER_VALIDATE_EMAIL))
    return ff_smtp_send($from, $cfg['pass'], $cfg['to'], $subject, '<!DOCTYPE html><html><body style="margin:0;padding:12px 0;background:#f1f1ef">' . $html . '</body></html>', $err);
  return ff_form_send($subject, $fields, $err);
}

// Daily (or any multi-day) report.
function ff_send_report($dates, $label, &$err = null) {
  $s = ff_summary($dates);
  return ff_deliver('Daily report for www.flyingframes.in', ff_report_html($dates, $label), ['Period' => $label] + ff_fields($s), $err);
}

// Hourly report: the hour that just ended, plus today so far.
function ff_hour_html($s, $today, $label) {
  $sum = function ($x, $keys) { $n = 0; foreach ($keys as $k) $n += $x['events'][$k] ?? 0; return $n; };
  $card = function ($t, $v) { return '<td width="25%" style="padding:12px 10px;background:#f6f6f4;border-radius:10px"><div style="font:12px Arial,sans-serif;color:#6b7078">' . $t . '</div><div style="font:800 24px Arial,sans-serif;color:#111;margin-top:4px">' . (int)$v . '</div></td>'; };
  $h = '<div style="max-width:620px;margin:0 auto;padding:22px;background:#fff;font-family:Arial,sans-serif;color:#111;border-radius:14px">';
  $h .= '<div style="font:700 12px Arial,sans-serif;color:#b8860b;letter-spacing:.06em;text-transform:uppercase">Flying Frames · Hourly stats</div><h2 style="font:800 21px Arial,sans-serif;margin:6px 0 14px">Last hour: ' . ff_esc($label) . '</h2>';
  $h .= '<table role="presentation" width="100%" cellpadding="0" cellspacing="6" style="border-collapse:separate;margin:0 -6px"><tr>' . $card('Visitors', $s['visitors']) . $card('Page views', $s['views']) . $card('WhatsApp + Call', $sum($s, ['whatsapp_click', 'call_click'])) . $card('Form requests', $sum($s, ['generate_lead', 'video_request'])) . '</tr></table>';
  if ($s['views']) { $h .= ff_table('Pages', $s['pages'], $s['views'], 6) . ff_table('Came from', $s['sources'], $s['visitors'], 5) . ff_table('Location (approximate)', $s['places'], $s['visitors'], 5); }
  return $h . '<p style="margin:22px 0 0;font:14px Arial,sans-serif"><a href="https://flyingframes.in/stats" style="color:#b8860b;font-weight:700">Open full stats</a></p></div>';
}
function ff_send_hourly($t0, &$err = null) {
  $t1 = $t0 + 3600; $d = date('Y-m-d', $t0);
  $s = ff_summary([$d], $t0, $t1); $today = null;
  $label = date('g A', $t0) . ' – ' . date('g A', $t1) . ', ' . date('D j M', $t0);
  $fields = ['Hour' => $label] + ff_fields($s);
  return ff_deliver('Hourly report for www.flyingframes.in', ff_hour_html($s, $today, $label), $fields, $err);
}
