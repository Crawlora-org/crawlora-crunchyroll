# Crawlora Crunchyroll Go client

Go client for the Crawlora Crunchyroll API.
Current module version: `0.1.0`.

```sh
go get github.com/Crawlora-org/crawlora-crunchyroll@latest
```

```go
package main

import (
	"context"
	"fmt"

	"github.com/Crawlora-org/crawlora-crunchyroll"
)

func main() {
	client := crunchyroll.NewClient("your-crawlora-api-key")
	defer client.Close()
	result, err := client.Call(context.Background(), "crunchyroll-search", crunchyroll.Params{"q": "One Piece", "n": 3})
	if err != nil {
		panic(err)
	}
	fmt.Println(result)
}
```

The client exposes `30` Crunchyroll operation IDs through `OperationIDs` and direct methods for the selected operations. `Call` accepts a `Params` map and enforces this module's operation allowlist. Set `BaseURL`, `Timeout`, or `HTTPClient` on `Client` to customize requests. Text transcript/feed responses are returned as strings; JSON responses are decoded into Go values.

API keys can be passed to `NewClient` or supplied with `CRAWLORA_API_KEY`. The only default request destination is Crawlora's hosted API at `https://api.crawlora.net/api/v1`.

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=pkg.go.dev&utm_medium=referral&utm_campaign=platform-clients&utm_content=crunchyroll-go-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=pkg.go.dev&utm_medium=referral&utm_campaign=platform-clients&utm_content=crunchyroll-go-console) to get an API key. See the [API documentation](https://crawlora.net/docs?utm_source=pkg.go.dev&utm_medium=referral&utm_campaign=platform-clients&utm_content=crunchyroll-go-api-docs) or visit [the general Go SDK](https://github.com/Crawlora-org/crawlora-go-sdk) for shared API-key setup.
