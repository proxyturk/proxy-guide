<?php
// Get your proxy credentials at https://proxyturk.com
//
// Guzzle HTTP client proxy example - HTTP and SOCKS5 proxy usage

require_once __DIR__ . '/vendor/autoload.php';

use GuzzleHttp\Client;
use GuzzleHttp\Exception\GuzzleException;
use GuzzleHttp\Pool;
use GuzzleHttp\Psr7\Request;

$proxyHost = 'proxy.example.com';
$proxyPort = 8080;
$proxyUser = 'username';
$proxyPass = 'password';

// --- HTTP Proxy with Guzzle ---
function fetchWithGuzzleHttpProxy(string $proxyUrl): string
{
    $client = new Client([
        'proxy' => $proxyUrl,
        'timeout' => 30,
        'verify' => true,
    ]);

    try {
        $response = $client->get('https://httpbin.org/ip');
        return (string) $response->getBody();
    } catch (GuzzleException $e) {
        throw new RuntimeException('Guzzle request failed: ' . $e->getMessage());
    }
}

// --- SOCKS5 Proxy with Guzzle ---
function fetchWithGuzzleSocks5Proxy(string $proxyUrl): string
{
    $client = new Client([
        'proxy' => $proxyUrl,
        'timeout' => 30,
        'verify' => true,
    ]);

    try {
        $response = $client->get('https://httpbin.org/ip');
        return (string) $response->getBody();
    } catch (GuzzleException $e) {
        throw new RuntimeException('Guzzle request failed: ' . $e->getMessage());
    }
}

// --- Async requests with proxy ---
function fetchAsyncWithProxy(string $proxyUrl): array
{
    $client = new Client([
        'proxy' => $proxyUrl,
        'timeout' => 30,
    ]);

    $requests = [
        new Request('GET', 'https://httpbin.org/ip'),
        new Request('GET', 'https://httpbin.org/get'),
    ];

    $results = [];
    $pool = new Pool($client, $requests, [
        'fulfilled' => function ($response, $index) use (&$results) {
            $results[$index] = (string) $response->getBody();
        },
        'rejected' => function ($reason, $index) use (&$results) {
            $results[$index] = 'Error: ' . $reason->getMessage();
        },
    ]);

    $promise = $pool->promise();
    $promise->wait();

    return $results;
}

// --- Main ---
try {
    $httpProxyUrl = "http://{$proxyUser}:{$proxyPass}@{$proxyHost}:{$proxyPort}";
    $socks5ProxyUrl = "socks5://{$proxyUser}:{$proxyPass}@{$proxyHost}:1080";

    echo "Fetching via HTTP proxy (Guzzle)...\n";
    $result = fetchWithGuzzleHttpProxy($httpProxyUrl);
    echo "Response: {$result}\n\n";

    echo "Fetching via SOCKS5 proxy (Guzzle)...\n";
    $result = fetchWithGuzzleSocks5Proxy($socks5ProxyUrl);
    echo "Response: {$result}\n\n";

    echo "Async requests with proxy...\n";
    $asyncResults = fetchAsyncWithProxy($httpProxyUrl);
    foreach ($asyncResults as $i => $body) {
        echo "Request {$i}: {$body}\n";
    }
} catch (Throwable $e) {
    echo "Error: " . $e->getMessage() . "\n";
    exit(1);
}
