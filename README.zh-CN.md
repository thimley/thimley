<p align="right">
  <a href="https://github.com/thimley"><img align="left" width="128" src="./assets/wordmark.svg" alt="Thimley"></a>
  <a href="https://blog-mesh-nu.vercel.app/">博客</a>　·　<a href="https://github.com/thimley">English</a><br><br>
</p>

我开发 macOS 网络工具，写编程智能体的使用笔记，也用代码读唐诗宋词。

<!-- rules:start -->

<a href="https://thimley.github.io/ruleset/#rules"><img align="right" width="31%" src="./assets/rules.svg" alt="域名 76 组，非 IP 35 组，IP 23 组"></a>

<!-- rules:end -->

### [RuleMesh](https://github.com/thimley/rulemesh)

<!-- catalog:start -->

我用 TypeScript 维护 **134 组分流规则**，为 Surge、Shadowrocket、Mihomo 和 sing-box 生成配置。

<!-- catalog:end -->

[选择客户端](https://thimley.github.io/ruleset/#configs) · [浏览规则](https://thimley.github.io/ruleset/#rules) · [添加例外](https://github.com/thimley/rulemesh/blob/main/docs/engineering.md#维护操作)

<details>
<summary>按客户端获取标准版或广告拦截版</summary>

<!-- clients:start -->

**134 组规则** · 域名 76 组，非 IP 35 组，IP 23 组

- **Surge** · [标准](https://thimley.github.io/ruleset/Config/surge/standard.conf) · [广告拦截](https://thimley.github.io/ruleset/Config/surge/advertising.conf)
- **Shadowrocket** · [标准](https://thimley.github.io/ruleset/Config/Shadowrocket/standard.conf) · [广告拦截](https://thimley.github.io/ruleset/Config/Shadowrocket/advertising.conf)
- **Mihomo** · [标准](https://thimley.github.io/ruleset/Config/mihomo/standard.yaml) · [广告拦截](https://thimley.github.io/ruleset/Config/mihomo/advertising.yaml)
- **sing-box** · [标准](https://thimley.github.io/ruleset/Config/singbox/standard.json) · [广告拦截](https://thimley.github.io/ruleset/Config/singbox/advertising.json)

<!-- clients:end -->

Shadowrocket 可以沿用客户端里的节点。其他三个客户端需要先将自己的节点加入模板。[配置说明](https://github.com/thimley/rulemesh#使用配置)

</details>

<!-- history:start -->

<a href="https://github.com/thimley/rookway-releases/releases"><img align="right" width="31%" src="./assets/releases.svg" alt="2026-12-03 至 2026-12-29 期间的 9 次 Rookway 版本发布"></a>

<!-- history:end -->

### [Rookway](https://github.com/thimley/rookway-releases)

代理断开时，应用可能转为直连。Rookway 用 macOS 的 PF 防火墙阻止直连指定的 Anthropic 和 OpenAI 地址。

<!-- releases:start -->

[CLI 0.3.2](https://github.com/thimley/rookway-releases/releases/tag/v0.3.2) · [Mac 0.29.2 预览版](https://github.com/thimley/rookway-releases/releases/tag/rookway-v0.29.2) · [所有版本](https://github.com/thimley/rookway-releases/releases)

<!-- releases:end -->

<details>
<summary>桌面版和命令行版怎么选？</summary>

- **命令行版**可以独立安装后台服务。[安装与检查](https://github.com/thimley/rookway-releases#install-on-macos)
- **桌面预览版**需要已有许可证，支持运行 macOS 13 或更高版本的 Apple 芯片 Mac。[升级说明](https://github.com/thimley/rookway-releases#rookway-releases)

两个版本管理同一项服务，安装时请二选一。[拦截范围和限制](https://github.com/thimley/rookway-releases#status-and-uninstall)

</details>

<!-- graph:start -->

<a href="https://github.com/thimley/poems/tree/main/src/data"><img align="right" width="31%" src="./assets/poets.svg" alt="唐宋诗人关系图"></a>

<!-- graph:end -->

### [诗云星图](https://github.com/thimley/poems)

<!-- poets:start -->

我用 Three.js 把 **68 位唐宋诗人**之间的 **111 条关系**画成星图。点开诗人，就能读到他们写给亲友的诗。

<!-- poets:end -->

[唐代数据](https://github.com/thimley/poems/blob/main/src/data/tang.ts) · [宋代数据](https://github.com/thimley/poems/blob/main/src/data/song.ts) · [三维布局算法](https://github.com/thimley/poems/blob/main/src/data/graph.ts)

<details>
<summary>沿着一条线读诗 · 苏辙和苏轼的「雪泥」</summary>

[苏辙《怀渑池寄子瞻兄》](https://github.com/thimley/poems/blob/6f1434052f03ee2e6a58fa68209a3581a5a881a9/src/data/song.ts#L572-L578)

> 相携话别郑原上，共道长途怕雪泥。

[苏轼《和子由渑池怀旧》](https://github.com/thimley/poems/blob/6f1434052f03ee2e6a58fa68209a3581a5a881a9/src/data/song.ts#L7-L12)

> 人生到处知何似，应似飞鸿踏雪泥。

苏辙记得兄弟分别时，都怕雪后路难行。苏轼接过「雪泥」二字，写的却是鸿雁飞过后留下的爪印。

</details>

## 最近的文章

<!-- writing:start -->

<p><code>2026-10-18</code> &nbsp; <a href="https://blog-mesh-nu.vercel.app/writing/cloud-session-boundaries/">Cloud sessions isolate work, but integration still needs proof</a><br>
<code>2026-10-18</code> &nbsp; <a href="https://blog-mesh-nu.vercel.app/writing/code-review-evidence/">Code review needs evidence and a stopping rule</a><br>
<code>2026-10-14</code> &nbsp; <a href="https://blog-mesh-nu.vercel.app/writing/a-note-is-a-question/">Keep source claims separate from recommendations</a></p>

<!-- writing:end -->

[全部文章（英文）](https://blog-mesh-nu.vercel.app/) · [RSS 订阅](https://blog-mesh-nu.vercel.app/rss.xml) · [主页更新脚本](./refresh.py)
