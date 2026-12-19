<?php
/*
 * Raabta contact form handler (Hostinger, PHP mail()).
 * - Sends each inquiry to info@raabtadigital.com (Reply-To = the visitor)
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

$sent = @mail(TO, '=?UTF-8?B?' . base64_encode($subject) . '?=', $body, $headers, '-f' . FROM);

if ($sent || $fh) {
    finish(true, "Thank you for reaching out to Raabta. We've received your inquiry and will reply within one business day.");
}
finish(false, 'Sorry, something went wrong. Please email us directly at ' . TO . '.', 500);
