<p align="right">
  <a href="https://github.com/thimley"><img align="left" width="128" src="./assets/wordmark.svg" alt="Thimley"></a>
  <a href="https://blog-mesh-nu.vercel.app/">Blog</a>　·　<a href="./README.zh-CN.md">中文</a><br><br>
</p>

I build tools that control where Mac apps connect. I also write about coding agents and use code to read Chinese poetry.

<!-- rules:start -->

<a href="https://thimley.github.io/ruleset/#rules"><img align="right" width="31%" src="./assets/rules.svg" alt="76 domain, 35 non-IP and 23 IP rule sets"></a>

<!-- rules:end -->

### [RuleMesh](https://github.com/thimley/rulemesh)

<!-- catalog:start -->

I use TypeScript to publish **134 routing rule sets** for Surge, Shadowrocket, Mihomo and sing-box.

<!-- catalog:end -->

[Import](https://thimley.github.io/ruleset/#configs) · [Browse rules](https://thimley.github.io/ruleset/#rules) · [Overrides](https://github.com/thimley/rulemesh/blob/main/docs/engineering.md#维护操作)

<details>
<summary>Get a template for your client</summary>

<!-- clients:start -->

**134 rule sets** · 76 domain, 35 non-IP and 23 IP

- **Surge** · [Standard](https://thimley.github.io/ruleset/Config/surge/standard.conf) · [Ad block](https://thimley.github.io/ruleset/Config/surge/advertising.conf)
- **Shadowrocket** · [Standard](https://thimley.github.io/ruleset/Config/Shadowrocket/standard.conf) · [Ad block](https://thimley.github.io/ruleset/Config/Shadowrocket/advertising.conf)
- **Mihomo** · [Standard](https://thimley.github.io/ruleset/Config/mihomo/standard.yaml) · [Ad block](https://thimley.github.io/ruleset/Config/mihomo/advertising.yaml)
- **sing-box** · [Standard](https://thimley.github.io/ruleset/Config/singbox/standard.json) · [Ad block](https://thimley.github.io/ruleset/Config/singbox/advertising.json)

<!-- clients:end -->

Shadowrocket uses your existing nodes. Add your own nodes to the other three templates before importing them. [Setup guide](https://github.com/thimley/rulemesh#使用配置)

</details>

<!-- history:start -->

<a href="https://github.com/thimley/rookway-releases/releases"><img align="right" width="31%" src="./assets/releases.svg" alt="9 Rookway releases from 2026-12-03 to 2026-12-29"></a>

<!-- history:end -->

### [Rookway](https://github.com/thimley/rookway-releases)

Rookway uses the macOS packet filter to block direct connections to selected Anthropic and OpenAI addresses.

<!-- releases:start -->

[CLI 0.3.2](https://github.com/thimley/rookway-releases/releases/tag/v0.3.2) · [Mac 0.29.2 preview](https://github.com/thimley/rookway-releases/releases/tag/rookway-v0.29.2) · [All releases](https://github.com/thimley/rookway-releases/releases)

<!-- releases:end -->

<details>
<summary>CLI or desktop app?</summary>

- **Command line** · The standalone service runs in the background. [Installation and checks](https://github.com/thimley/rookway-releases#install-on-macos)
- **Desktop** · The preview requires an existing license and an Apple silicon Mac running macOS 13 or later. [Upgrade notes](https://github.com/thimley/rookway-releases#rookway-releases)

Both manage the same service. Use one at a time. [Coverage and limits](https://github.com/thimley/rookway-releases#status-and-uninstall)

</details>

<!-- graph:start -->

<a href="https://github.com/thimley/poems/tree/main/src/data"><img align="right" width="31%" src="./assets/poets.svg" alt="68 poets and 111 connections in the Tang and Song graphs"></a>

<!-- graph:end -->

### [诗云星图](https://github.com/thimley/poems) · Poetry Atlas

<!-- poets:start -->

I used Three.js to map **111 connections** between **68 Tang and Song poets**. Pick a poet in the map to read their verses.

<!-- poets:end -->

[Tang data](https://github.com/thimley/poems/blob/main/src/data/tang.ts) · [Song data](https://github.com/thimley/poems/blob/main/src/data/song.ts) · [3D layout](https://github.com/thimley/poems/blob/main/src/data/graph.ts)

<details>
<summary>Read two brothers’ poems · 苏辙与苏轼</summary>

[苏辙《怀渑池寄子瞻兄》](https://github.com/thimley/poems/blob/6f1434052f03ee2e6a58fa68209a3581a5a881a9/src/data/song.ts#L572-L578)

> 相携话别郑原上，共道长途怕雪泥。

[苏轼《和子由渑池怀旧》](https://github.com/thimley/poems/blob/6f1434052f03ee2e6a58fa68209a3581a5a881a9/src/data/song.ts#L7-L12)

> 人生到处知何似，应似飞鸿踏雪泥。

Su Zhe remembers worrying about the snowy road. In his reply, Su Shi imagines a wild goose leaving tracks in that same snow.

</details>

## Writing

<!-- writing:start -->

<p><code>2026-10-18</code> &nbsp; <a href="https://blog-mesh-nu.vercel.app/writing/cloud-session-boundaries/">Cloud sessions isolate work, but integration still needs proof</a><br>
<code>2026-10-18</code> &nbsp; <a href="https://blog-mesh-nu.vercel.app/writing/code-review-evidence/">Code review needs evidence and a stopping rule</a><br>
<code>2026-10-14</code> &nbsp; <a href="https://blog-mesh-nu.vercel.app/writing/a-note-is-a-question/">Keep source claims separate from recommendations</a></p>

<!-- writing:end -->

[All writing](https://blog-mesh-nu.vercel.app/) · [RSS](https://blog-mesh-nu.vercel.app/rss.xml) · [How this profile updates](./refresh.py)
