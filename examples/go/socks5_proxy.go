//go:build socks5_proxy
// Get your proxy credentials at https://proxyturk.com
//
// SOCKS5 proxy example using golang.org/x/net/proxy package.
package main

import (
	"context"
	"fmt"
	"io"
	"net"
	"net/http"
	"os"

	"golang.org/x/net/proxy"
)

func main() {
	// SOCKS5 proxy with authentication
	// Format: socks5://username:password@host:port
	auth := &proxy.Auth{
		User:     "username",
		Password: "password",
	}

	dialer, err := proxy.SOCKS5("tcp", "proxy.example.com:1080", auth, proxy.Direct)
	if err != nil {
		fmt.Fprintf(os.Stderr, "SOCKS5 proxy error: %v\n", err)
		os.Exit(1)
	}

	// Create HTTP transport that uses SOCKS5 dialer
	transport := &http.Transport{
		DialContext: func(ctx context.Context, network, addr string) (net.Conn, error) {
			return dialer.Dial(network, addr)
		},
	}

	client := &http.Client{
		Transport: transport,
	}

	// Make HTTP request through SOCKS5 proxy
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
