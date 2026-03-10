<?php
// Get your proxy credentials at https://proxyturk.com
//
// PHP cURL proxy example - HTTP and SOCKS5 proxy usage

$proxyHost = 'proxy.example.com';
$proxyPort = 8080;
$proxyUser = 'username';
$proxyPass = 'password';

// --- HTTP Proxy ---
function fetchWithHttpProxy(string $url, string $proxy, string $auth): string
{
    $ch = curl_init($url);
    if ($ch === false) {
        throw new RuntimeException('cURL init failed');
    }

    curl_setopt_array($ch, [
        CURLOPT_RETURNTRANSFER => true,
        CURLOPT_FOLLOWLOCATION => true,
        CURLOPT_TIMEOUT => 30,
        // HTTP proxy settings
        CURLOPT_PROXY => $proxy,
        CURLOPT_PROXYPORT => 8080,
        CURLOPT_PROXYTYPE => CURLPROXY_HTTP,
        CURLOPT_PROXYUSERPWD => $auth,
    ]);

    $response = curl_exec($ch);

    if (curl_errno($ch)) {
        $error = curl_error($ch);
        curl_close($ch);
        throw new RuntimeException("cURL error: {$error}");
    }

    $httpCode = curl_getinfo($ch, CURLINFO_HTTP_CODE);
    curl_close($ch);

    if ($httpCode >= 400) {
        throw new RuntimeException("HTTP error: {$httpCode}");
    }

    return $response;
}

// --- SOCKS5 Proxy ---
function fetchWithSocks5Proxy(string $url, string $proxy, string $auth): string
{
    $ch = curl_init($url);
    if ($ch === false) {
        throw new RuntimeException('cURL init failed');
    }

    curl_setopt_array($ch, [
        CURLOPT_RETURNTRANSFER => true,
        CURLOPT_FOLLOWLOCATION => true,
        CURLOPT_TIMEOUT => 30,
        // SOCKS5 proxy settings
        CURLOPT_PROXY => $proxy,
        CURLOPT_PROXYPORT => 1080,
        CURLOPT_PROXYTYPE => CURLPROXY_SOCKS5,
        CURLOPT_PROXYUSERPWD => $auth,
    ]);

    $response = curl_exec($ch);

    if (curl_errno($ch)) {
        $error = curl_error($ch);
        curl_close($ch);
        throw new RuntimeException("cURL error: {$error}");
    }

    curl_close($ch);
    return $response;
}

// --- Main ---
try {
    $auth = "{$proxyUser}:{$proxyPass}";
    $httpProxy = "{$proxyHost}:{$proxyPort}";

    echo "Fetching via HTTP proxy...\n";
    $result = fetchWithHttpProxy('https://httpbin.org/ip', $proxyHost, $auth);
    echo "HTTP Proxy Response: {$result}\n\n";

    echo "Fetching via SOCKS5 proxy...\n";
    $result = fetchWithSocks5Proxy('https://httpbin.org/ip', $proxyHost, $auth);
    echo "SOCKS5 Proxy Response: {$result}\n";
} catch (Throwable $e) {
    echo "Error: " . $e->getMessage() . "\n";
    exit(1);
}
