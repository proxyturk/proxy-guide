// Get your proxy credentials at https://proxyturk.com
//
// C# HttpClient with HTTP proxy - WebProxy and HttpClientHandler usage

using System;
using System.Net;
using System.Net.Http;
using System.Threading.Tasks;

namespace ProxyTurk.Examples;

/// <summary>
/// HttpClient with proxy configuration.
/// Note: .NET's WebProxy only supports HTTP/HTTPS proxies natively.
/// For SOCKS5, consider packages like SocksSharp or System.Net.Http.Socks.
/// </summary>
public class HttpClientProxy : IDisposable
{
    private readonly HttpClient _httpClient;
    private bool _disposed;

    public HttpClientProxy(string proxyHost, int proxyPort, string? username = null, string? password = null)
    {
        // WebProxy configuration
        var proxyUri = new Uri($"http://{proxyHost}:{proxyPort}");
        var proxy = new WebProxy(proxyUri);

        if (!string.IsNullOrEmpty(username) && !string.IsNullOrEmpty(password))
        {
            proxy.Credentials = new NetworkCredential(username, password);
            // Alternative: Use default credentials for NTLM
            // proxy.UseDefaultCredentials = true;
        }

        // HttpClientHandler with Proxy property
        var handler = new HttpClientHandler
        {
            Proxy = proxy,
            UseProxy = true,
        };

        _httpClient = new HttpClient(handler)
        {
            Timeout = TimeSpan.FromSeconds(30),
        };
    }

    /// <summary>
    /// Makes an async GET request through the configured proxy.
    /// </summary>
    public async Task<string> GetAsync(string url)
    {
        var response = await _httpClient.GetAsync(url);
        response.EnsureSuccessStatusCode();
        return await response.Content.ReadAsStringAsync();
    }

    public void Dispose()
    {
        Dispose(true);
        GC.SuppressFinalize(this);
    }

    protected virtual void Dispose(bool disposing)
    {
        if (_disposed) return;

        if (disposing)
        {
            _httpClient?.Dispose();
        }

        _disposed = true;
    }
}

/// <summary>
/// Example usage.
/// </summary>
public static class Program
{
    public static async Task Main(string[] args)
    {
        const string proxyHost = "proxy.example.com";
        const int proxyPort = 8080;
        const string username = "username";
        const string password = "password";

        using var client = new HttpClientProxy(proxyHost, proxyPort, username, password);

        try
        {
            var result = await client.GetAsync("https://httpbin.org/ip");
            Console.WriteLine($"Response: {result}");
        }
        catch (HttpRequestException ex)
        {
            Console.Error.WriteLine($"Request failed: {ex.Message}");
        }
    }
}
