<?php
// Private stats page: https://flyingframes.in/stats (open once with ?k=KEY on each device).
require __DIR__ . '/_stats_lib.php';
header('Cache-Control: no-store');
header('X-Robots-Tag: noindex, nofollow');
$cookieOpts = ['expires' => time() + 2 * 365 * 86400, 'path' => '/', 'secure' => true, 'samesite' => 'Lax'];
if (isset($_GET['k']) && hash_equals(FF_ADMIN_HASH, hash('sha256', (string)$_GET['k']))) {
  setcookie('ff_admin', (string)$_GET['k'], $cookieOpts + ['httponly' => true]);
  setcookie('ff_me', '1', $cookieOpts);
  header('Location: /stats'); exit;
}
$authed = isset($_COOKIE['ff_admin']) && hash_equals(FF_ADMIN_HASH, hash('sha256', (string)$_COOKIE['ff_admin']));
if (!$authed) { http_response_code(404); echo '<!DOCTYPE html><meta name="robots" content="noindex"><title>Page not found</title><p style="font-family:sans-serif;padding:40px">Page not found.</p>'; exit; }
if (($_COOKIE['ff_me'] ?? '') !== '1') setcookie('ff_me', '1', $cookieOpts);

$msg = '';
if (($_SERVER['REQUEST_METHOD'] ?? '') === 'POST') {
  $origin = $_SERVER['HTTP_ORIGIN'] ?? ($_SERVER['HTTP_REFERER'] ?? '');
  if (preg_match('#^https://(www\.)?flyingframes\.in(/|$)|^http://localhost(:\d+)?(/|$)#', $origin)) {
    $cfg = ff_settings();
    if (isset($_POST['save'])) {
      $to = trim((string)($_POST['to'] ?? '')); $from = trim((string)($_POST['from'] ?? ''));
      $cfg['to'] = filter_var($to, FILTER_VALIDATE_EMAIL) ? $to : '';
      $cfg['from'] = filter_var($from, FILTER_VALIDATE_EMAIL) ? $from : '';
      $cfg['hour'] = max(0, min(23, (int)($_POST['hour'] ?? 8)));
      $cfg['on'] = !empty($_POST['on']);
      $cfg['freq'] = !empty($_POST['hourly']) ? 'hourly' : 'daily';
      $pw = (string)($_POST['pass'] ?? '');
      if ($pw !== '') $cfg['pass'] = $pw;
      $msg = ff_save_settings($cfg) ? 'Settings saved.' : 'Could not save settings.';
      if ($to !== '' && !$cfg['to']) $msg = 'That report email address does not look right.';
    } elseif (isset($_POST['test'])) {
      $e1 = $e2 = ''; $y = date('Y-m-d', strtotime('-1 day'));
      $a = ff_send_report([$y], 'Yesterday, ' . date('D j M Y', strtotime($y)), $e1);
      $b = ff_send_hourly(strtotime(date('Y-m-d H:00:00')) - 3600, $e2);
      $msg = 'Daily report: ' . ($a ? 'sent' : 'not sent (' . $e1 . ')') . ' · Hourly report: ' . ($b ? 'sent' : 'not sent (' . $e2 . ')') . '. Check your inbox and spam folder in a minute.';
    }
  }
}
$cfg = ff_settings();
$range = $_GET['r'] ?? 'today';
$today = date('Y-m-d');
switch ($range) {
  case 'yesterday': $dates = [date('Y-m-d', strtotime('-1 day'))]; $label = 'Yesterday, ' . date('D j M', strtotime('-1 day')); break;
  case '7': $dates = ff_days_back($today, 7); $label = 'Last 7 days'; break;
  case '30': $dates = ff_days_back($today, 30); $label = 'Last 30 days'; break;
  default: $range = 'today'; $dates = [$today]; $label = 'Today so far, ' . date('D j M');
}
$tabs = ['today' => 'Today', 'yesterday' => 'Yesterday', '7' => '7 days', '30' => '30 days'];
$myPlace = ff_place(ff_geo(ff_client_ip()));
?><!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,nofollow">
<title>Stats | Flying Frames</title>
<script>try{localStorage.setItem('ff-me','1')}catch(e){}</script>
<style>
body{margin:0;background:#f1f1ef;font-family:Arial,sans-serif;color:#111}
.top{max-width:620px;margin:0 auto;padding:18px 20px 6px;display:flex;flex-direction:column;align-items:flex-start;gap:12px}
.top a.home{font:800 15px Arial,sans-serif;color:#111;text-decoration:none}
.tabs{display:flex;gap:6px;flex-wrap:wrap}
.tabs a{padding:8px 13px;border-radius:99px;background:#fff;border:1px solid #ddd;color:#333;text-decoration:none;font-size:13px}
.tabs a.on{background:#FFC72C;border-color:#FFC72C;color:#111;font-weight:700}
.wrap{padding:8px 0 10px}
.box{max-width:620px;margin:14px auto 30px;padding:20px 22px;background:#fff;border-radius:14px;font-size:14px}
.box h3{margin:0 0 12px;font-size:15px}
.box label{display:block;margin:10px 0 4px;color:#555;font-size:13px}
.box input[type=email],.box input[type=password],.box select{width:100%;box-sizing:border-box;padding:10px;border:1px solid #ccc;border-radius:8px;font-size:14px}
.box .row{display:flex;gap:8px;margin-top:14px;flex-wrap:wrap}
.box button{padding:10px 16px;border:0;border-radius:8px;background:#111;color:#fff;font-weight:700;cursor:pointer}
.box button.alt{background:#FFC72C;color:#111}
.msg{max-width:620px;margin:10px auto 0;padding:10px 14px;background:#fff7d6;border-radius:10px;font-size:14px;box-sizing:border-box}
.note{color:#777;font-size:12px;line-height:1.5;margin-top:14px}
</style></head><body>
<div class="top"><a class="home" href="/">Flying Frames</a><nav class="tabs"><?php foreach ($tabs as $k => $t) echo '<a class="' . ($k === $range ? 'on' : '') . '" href="/stats?r=' . $k . '">' . $t . '</a>'; ?></nav></div>
<?php if ($msg) echo '<div class="msg">' . ff_esc($msg) . '</div>'; ?>
<div class="wrap"><?= ff_report_html($dates, $label, false) ?></div>
<form class="box" method="post" action="/stats?r=<?= ff_esc($range) ?>">
  <h3>Daily email</h3>
  <label>Send the report to</label><input type="email" name="to" value="<?= ff_esc($cfg['to']) ?>" placeholder="you@example.com">
  <label>Send from (a mailbox on flyingframes.in)</label><input type="email" name="from" value="<?= ff_esc($cfg['from']) ?>" placeholder="name@flyingframes.in">
  <label>Password of that mailbox <span style="color:#999">(optional: for a nicer email layout. Saved privately, never shown)</span></label><input type="password" name="pass" autocomplete="new-password" placeholder="<?= !empty($cfg['pass']) ? 'Saved. Leave blank to keep it' : 'Mailbox password' ?>">

  <label>Daily report time (India time) · covers the previous day</label><select name="hour"><?php for ($h = 0; $h < 24; $h++) echo '<option value="' . $h . '"' . ($h == $cfg['hour'] ? ' selected' : '') . '>' . date('g A', mktime($h, 0, 0)) . '</option>'; ?></select>
  <label><input type="checkbox" name="on" value="1" <?= !empty($cfg['on']) ? 'checked' : '' ?>> Send the daily report</label>
  <label><input type="checkbox" name="hourly" value="1" <?= ($cfg['freq'] ?? '') === 'hourly' ? 'checked' : '' ?>> Also send the hourly report (last 1 hour only)</label>
  <div class="row"><button name="save" value="1">Save</button><button class="alt" name="test" value="1">Send test emails</button></div>
  <p class="note">This device is now excluded from the stats. Open your private stats link once on each phone, laptop and browser you use.<br>Your location here shows as: <?= ff_esc($myPlace) ?>.</p>
</form>
</body></html>
