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
  return array_merge(['to' => '', 'from' => '', 'hour' => 8, 'on' => true], is_array($s) ? $s : []);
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
function ff_summary($dates) {
  $vis = []; $pv = 0; $pages = []; $src = []; $dev = []; $geo = []; $ev = []; $social = [];
  foreach ($dates as $d) foreach (ff_read($d) as $r) {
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

// Send through the flyingframes.in mailbox over SMTP (signed, trusted by Gmail). Falls back to PHP mail() if no mailbox password is saved.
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

function ff_send_report($dates, $label, &$err = null) {
  $err = '';
  $cfg = ff_settings();
  if (!filter_var($cfg['to'], FILTER_VALIDATE_EMAIL)) { $err = 'Save a valid report email first.'; return false; }
  $from = filter_var($cfg['from'], FILTER_VALIDATE_EMAIL) ? $cfg['from'] : '';
  $html = '<!DOCTYPE html><html><body style="margin:0;padding:12px 0;background:#f1f1ef">' . ff_report_html($dates, $label) . '</body></html>';
  $s = ff_summary($dates);
  $subject = 'Flying Frames stats · ' . $label . ' · ' . $s['visitors'] . ' visitors';
  if ($from && !empty($cfg['pass'])) return ff_smtp_send($from, $cfg['pass'], $cfg['to'], $subject, $html, $err);
  $headers = "MIME-Version: 1.0\r\nContent-Type: text/html; charset=UTF-8\r\n";
  if ($from) $headers .= "From: Flying Frames Stats <$from>\r\nReply-To: $from\r\n";
  $ok = @mail($cfg['to'], '=?UTF-8?B?' . base64_encode($subject) . '?=', $html, $headers, $from ? '-f' . $from : '');
  if (!$ok) $err = 'The server could not send the email. Add the mailbox password and try again.';
  return $ok;
}
