<?php
/*
 * Raabta contact form handler (Hostinger).
 * - Sends each inquiry to info@raabtadigital.com (Reply-To = the visitor)
 * - Sends through authenticated Hostinger SMTP when raabta_smtp.php exists one folder ABOVE
 *   public_html (never in the repo), so mail passes SPF/DKIM and stays out of Spam.
 *   That file returns: ['user' => 'website@raabtadigital.com', 'pass' => '...'].
 *   Without it, falls back to PHP mail().
 * - Saves a backup copy of every inquiry in _leads/leads.csv (blocked from the web)
 * - Spam protection: hidden honeypot field, minimum fill time, 5 inquiries per hour per IP
 * Answers JSON when called with fetch(); without JavaScript it redirects back to /contact.
 */

const TO        = 'info@raabtadigital.com';
const FROM      = 'info@raabtadigital.com';
const SITE      = 'https://raabtadigital.com';
const LEADS_DIR = __DIR__ . '/_leads';
const MAX_PER_HOUR = 5;
date_default_timezone_set('Asia/Karachi');

$ajax = isset($_SERVER['HTTP_X_REQUESTED_WITH']) || (isset($_SERVER['HTTP_ACCEPT']) && strpos($_SERVER['HTTP_ACCEPT'], 'application/json') !== false);

function finish($ok, $msg, $code = 200) {
    global $ajax;
    if ($ajax) {
        http_response_code($code);
        header('Content-Type: application/json; charset=utf-8');
        echo json_encode(['ok' => $ok, 'message' => $msg]);
    } else {
        header('Location: ' . SITE . '/contact?' . ($ok ? 'sent=1' : 'error=1') . '#inquiry', true, 303);
    }
    exit;
}

function field($k, $max = 200) {
    $v = isset($_POST[$k]) ? $_POST[$k] : '';
    if (is_array($v)) $v = implode(', ', $v);
    $v = trim(str_replace(["\r", "\0"], '', (string)$v));
    return mb_substr($v, 0, $max);
}

function one_line($v) { return trim(preg_replace('/[\n\t]+/', ' ', $v)); }

if ($_SERVER['REQUEST_METHOD'] !== 'POST') finish(false, 'Method not allowed.', 405);

// spam checks: honeypot must be empty, form must have been open for at least 3 seconds
if (field('hp_website') !== '') finish(true, 'Thank you.');            // pretend success for bots
$ts = (int) field('ts', 20);
if ($ts > 0 && (time() * 1000 - $ts) < 3000) finish(true, 'Thank you.');

// simple rate limit per IP
$ip = $_SERVER['REMOTE_ADDR'] ?? 'unknown';
$rl = sys_get_temp_dir() . '/raabta_rl_' . md5($ip);
$hits = [];
if (is_file($rl)) $hits = array_filter(array_map('intval', explode(',', (string) @file_get_contents($rl))), fn($t) => $t > time() - 3600);
if (count($hits) >= MAX_PER_HOUR) finish(false, 'Too many messages from your connection. Please email us at ' . TO . '.', 429);
$hits[] = time();
@file_put_contents($rl, implode(',', $hits));

$name     = one_line(field('name', 120));
$email    = one_line(field('email', 160));
$company  = one_line(field('company', 160));
$website  = one_line(field('website', 200));
$country  = one_line(field('country', 80));
$industry = one_line(field('industry', 120));
$services = one_line(field('services', 600));
$timeline = one_line(field('timeline', 80));
$msg      = field('msg', 5000);

if ($name === '' || $msg === '' || !filter_var($email, FILTER_VALIDATE_EMAIL)) {
    finish(false, 'Please add your name, a valid work email and a short note about your project.', 422);
}

// backup copy first, so no inquiry is lost even if email fails
if (!is_dir(LEADS_DIR)) {
    @mkdir(LEADS_DIR, 0750, true);
    @file_put_contents(LEADS_DIR . '/.htaccess', "Require all denied\n");
}
$fh = @fopen(LEADS_DIR . '/leads.csv', 'a');
if ($fh) {
    if (filesize(LEADS_DIR . '/leads.csv') === 0) fputcsv($fh, ['date', 'name', 'email', 'company', 'website', 'country', 'industry', 'services', 'timeline', 'message', 'ip']);
    fputcsv($fh, [date('c'), $name, $email, $company, $website, $country, $industry, $services, $timeline, $msg, $ip]);
    fclose($fh);
}

$subject = 'New inquiry: ' . $name . ($company !== '' ? ' (' . $company . ')' : '');
$body  = "New project inquiry from raabtadigital.com\n\n";
$body .= "Name:      $name\nEmail:     $email\nCompany:   $company\nWebsite:   $website\nCountry:   $country\n";
$body .= "Industry:  $industry\nServices:  $services\nTimeline:  $timeline\n\nMessage:\n$msg\n\n";
$body .= "---\nSent " . date('D, j M Y H:i T') . " · reply to this email to answer $name directly.\n";

$headers  = 'From: Raabta Website <' . FROM . ">\r\n";
$headers .= 'Reply-To: ' . $name . ' <' . $email . ">\r\n";
$headers .= "MIME-Version: 1.0\r\nContent-Type: text/plain; charset=UTF-8\r\nX-Mailer: Raabta-Contact\r\n";

function smtp_send($cfg, $to, $subject, $body, $replyName, $replyEmail) {
    $host = $cfg['host'] ?? 'ssl://smtp.hostinger.com';
    $port = (int) ($cfg['port'] ?? 465);
    $user = $cfg['user'];
    $s = @stream_socket_client($host . ':' . $port, $errno, $errstr, 15);
    if (!$s) return false;
    stream_set_timeout($s, 15);
    $read = function () use ($s) {
        $data = '';
        while (($line = fgets($s, 515)) !== false) { $data .= $line; if (isset($line[3]) && $line[3] === ' ') break; }
        return (int) substr($data, 0, 3);
    };
    $cmd = function ($c, $ok) use ($s, $read) { fwrite($s, $c . "\r\n"); return in_array($read(), (array) $ok, true); };
    if ($read() !== 220) { fclose($s); return false; }
    $host_name = $_SERVER['SERVER_NAME'] ?? 'raabtadigital.com';
    $okk = $cmd('EHLO ' . $host_name, 250)
        && $cmd('AUTH LOGIN', 334)
        && $cmd(base64_encode($user), 334)
        && $cmd(base64_encode($cfg['pass']), 235)
        && $cmd('MAIL FROM:<' . $user . '>', 250)
        && $cmd('RCPT TO:<' . $to . '>', [250, 251])
        && $cmd('DATA', 354);
    if ($okk) {
        $h  = 'Date: ' . date('r') . "\r\n";
        $h .= 'Message-ID: <' . bin2hex(random_bytes(12)) . '@raabtadigital.com>' . "\r\n";
        $h .= 'From: Raabta Website <' . $user . ">\r\n";
        $h .= 'To: <' . $to . ">\r\n";
        $h .= 'Reply-To: ' . '=?UTF-8?B?' . base64_encode($replyName) . '?= <' . $replyEmail . ">\r\n";
        $h .= 'Subject: =?UTF-8?B?' . base64_encode($subject) . "?=\r\n";
        $h .= "MIME-Version: 1.0\r\nContent-Type: text/plain; charset=UTF-8\r\nContent-Transfer-Encoding: base64\r\n";
        $msg = $h . "\r\n" . rtrim(chunk_split(base64_encode($body), 76, "\r\n")) . "\r\n.";
        $okk = $cmd($msg, 250);
    }
    @fwrite($s, "QUIT\r\n");
    fclose($s);
    return $okk;
}

$sent = false;
$cfgFile = dirname(__DIR__) . '/raabta_smtp.php';
if (is_file($cfgFile)) {
    $cfg = include $cfgFile;
    if (is_array($cfg) && !empty($cfg['user']) && !empty($cfg['pass'])) {
        $sent = smtp_send($cfg, TO, $subject, $body, $name, $email);
    }
}
if (!$sent) {
    $sent = @mail(TO, '=?UTF-8?B?' . base64_encode($subject) . '?=', $body, $headers, '-f' . FROM);
}

if ($sent || $fh) {
    finish(true, "Thank you for reaching out to Raabta. We've received your inquiry and will reply within one business day.");
}
finish(false, 'Sorry, something went wrong. Please email us directly at ' . TO . '.', 500);
