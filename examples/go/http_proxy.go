//go:build http_proxy
// Get your proxy credentials at https://proxyturk.com
//
// HTTP/HTTPS proxy example using Go's net/http package.
package main

import (
	"fmt"
	"io"
	"net/http"
	"net/url"
	"os"
)

func main() {
	// Proxy URL format: http://username:password@host:port
	proxyURL, err := url.Parse("http://username:password@proxy.example.com:8080")
	if err != nil {
		fmt.Fprintf(os.Stderr, "Invalid proxy URL: %v\n", err)
		os.Exit(1)
	}

	// Create custom transport with proxy
	transport := &http.Transport{
		Proxy: http.ProxyURL(proxyURL),
	}

	// Create HTTP client with custom transport
	client := &http.Client{
		Transport: transport,
	}

	// Make request through proxy
	resp, err := client.Get("https://httpbin.org/ip")
	if err != nil {
		fmt.Fprintf(os.Stderr, "Request failed: %v\n", err)
		os.Exit(1)
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		fmt.Fprintf(os.Stderr, "Read failed: %v\n", err)
		os.Exit(1)
	}

	fmt.Printf("Status: %s\n", resp.Status)
	fmt.Printf("Response: %s\n", string(body))
}

// ExampleWithEnvProxy demonstrates using HTTP_PROXY environment variable.
func ExampleWithEnvProxy() {
	// When HTTP_PROXY or HTTPS_PROXY is set, http.DefaultTransport uses it automatically
	// export HTTP_PROXY=http://user:pass@host:port
	// export HTTPS_PROXY=http://user:pass@host:port

	client := http.DefaultClient
	resp, err := client.Get("https://httpbin.org/ip")
	if err != nil {
		fmt.Fprintf(os.Stderr, "Request failed: %v\n", err)
		return
	}
	defer resp.Body.Close()

	body, _ := io.ReadAll(resp.Body)
	fmt.Printf("Response: %s\n", string(body))
}
