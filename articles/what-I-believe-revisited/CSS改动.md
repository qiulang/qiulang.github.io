# 《重審我的人生信條》CSS 改动记录

本页样式在 `style.css`。本页不引用 `../site.css`，从其他文章借来的规则写在本文件里，并注明来源。

以后改 CSS，在本文末尾按同样格式追加一条。

## 1. 样式从页面里拆出

原先样式写在 `index.html` 里。现已单独放到 `style.css`，页面用 `<link rel="stylesheet" href="style.css">` 引用。

## 2. 栏宽和正文字号

- 正文 `font-size: 1.25rem`（20px），窄屏 `1.125rem`（18px），与 `site.css` 相同。
- 行距 `line-height: 1.75`。这是正文行距，20px 字时一行 35px，不控制标题大小。
- 栏宽 `--measure: 40em`。字号 20px 时约 800px。

## 3. 标题字号只写一次

```css
h1 { font-size: 1.75rem; }
h2 { font-size: 1.5rem; }
h3 { font-size: 1.3rem; }
```

`header h1`、`section > h2`、`.article h2`、`.article h3` 只保留间距、字重、底线，不再各自写字号。

本页章节是 `section.article`，不是 `<article>`，所以选择器写 `.article h2`。

## 4. 注释和附录正文与全文同大

注释段落、列表、引文不再单独缩小。附录正文也跟 `body` 的 20px。

## 5. 表格跟正文同大

`.notes-content table` 去掉了 `font-size: 0.82rem`。表格字号继承正文。

五列表的表头第一列改成一行「英文页/中文页」。第二列表头改成「英文」。

五列表用固定列宽：

- 第一列 `7.5em`，不换行，宽度只够这一行表头。
- 第 2 列和第 4 列各 `18%`。
- 第 3 列「应远涛的翻译」加宽到 `8em`，表头保持一行。原先第 2 到第 4 列同宽，这一列因此被拆成两行。
- 剩下的宽度给最后一列「说明」。

窄屏取消这些固定宽度，第一列和第三列表头允许换行，避免表格撑出屏幕。

## 6. 脚注上方只留一条线

Markdown 脚注会自动插入 `<hr />`，意思是水平分隔线。原先 `.footnote` 还有 `border-top`，两条线叠在一起。

现在去掉 `.footnote` 的上边框，只保留 `<hr />`，并把它画成一条细线：

```css
.notes-content .footnote hr {
  margin: 0 0 1rem;
  border: 0;
  border-top: 1px solid var(--rule);
}
```

## 7. 书影

书影改用与 `site.css` 相同的 `.books` 结构。本页目前是单列。图片 `max-width: 100%`。

## 8. 回到顶部

按钮 HTML 与其他文章相同：

```html
<a class="to-top" href="#top" aria-label="回到顶部">↑</a>
```

样式抄自 `site.css` 第八节：固定在右下角，底色用 `--bg`。

## 9. 导航跟读加亮

`nav` 上设置 `scroll-target-group: auto`。读到哪一节，对应链接匹配 `:target-current`。这不需要 JS。Chrome、Edge 支持；Safari、Firefox 暂不支持时，链接仍可点，只是滚动时不加亮。

当前项用整块加亮，不用下划线：

```css
nav a:is(:hover, :target-current),
.nav-notes:has(.nav-sub a:target-current) > a {
  background: #f3e6d4;
  font-weight: 600;
}
```

`:is()` 的写法与 `site.css` 相同：浏览器不认识 `:target-current` 时，`:hover` 仍然有效。

## 10. 注释小节悬停菜单

「翻译勘误与注释」外包一层 `.nav-notes`，下面是 `.nav-sub`，四个链接分别指向 `#notes-1` 到 `#notes-4`。

- `.nav-sub` 默认 `display: none`。
- `.nav-notes:hover` 或 `:focus-within` 时改为 `display: block`。
- 菜单 `position: absolute; top: 100%`，贴在该链接下方。
- 读到某一小节时，`.nav-notes:has(.nav-sub a:target-current) > a` 让父链接保持加亮。
- `.notes-content h2 { scroll-margin-top: 3.5rem; }`，跳转后标题停在固定导航下面。

## 11. 去掉重复规则

- 五列表第一列的 `white-space: nowrap` 只留在五列表规则里。原先 `.notes-content th:first-child` 又写了一遍。
- 第 2 到第 4 列的同宽规则，`th` 和 `td` 改用 `:is(th, td)`，不再各写一遍。
- 窄屏取消列宽时，同样用 `:is(th, td)`，不再把八个选择器重写一遍。
- 引文段落的 `text-indent: 0` 删掉。`.notes-content p` 已经把注释里的段落都设成不缩进。
- 英文段落和英文标题共用同一组 `font-family`。
- 脚注选择器只留页面里实际存在的 `.footnote`。

## 12. 「应远涛的翻译」表头改回一行

五列表第 3 列不再和第 2、4 列同宽，改为 `8em`，表头 `white-space: nowrap`。第 2、4 列仍各 `18%`。窄屏仍允许这一列表头换行。

## 13. 强调（strong）加主题色

宋体／衬线中文的粗体多为浏览器合成加粗，`<strong>` 默认只加粗、笔画差别小，不明显。现给强调加主题色与足字重，与正文黑字一眼可分：

```css
strong, b { font-weight: 700; color: var(--accent); }
```

备选荧光底纹版（注释保留在 `style.css`，与上式二选一）：

```css
strong, b { font-weight: 700; background: #f3e2c2; padding: 0 .15em; border-radius: 2px; }
```

## 14. 勘误侧栏目录（滚动到勘误区才显示）

「翻译勘误与注释」加一个固定侧栏目录 `#notes-toc`，含 h2（一～四）与 h3（各小节）两级链接。h3 新增锚点 `n1-1…n1-4`、`n2-1…n2-2`、`n4-1…n4-2`。

显隐不用滚动监听，用 `IntersectionObserver` 观察 `#notes`：进入视口加 `.on`（浮现），离开（滚过或还没到）移除（隐藏）。`rootMargin: '-60px 0px 0px 0px'` 让出固定导航高度。

```css
.notes-toc { position: fixed; top: 4.5rem; right: 1rem; width: 15em; opacity: 0; visibility: hidden; transition: opacity .25s; }
.notes-toc.on { opacity: 1; visibility: visible; }
@media (max-width: 1359px) { .notes-toc { display: none; } }
```

- 仅宽屏（≥1360px）显示，避免遮住 800px 正文栏；窄屏仍用顶部导航的下拉菜单。
- 侧栏自身也设 `scroll-target-group: auto`，读到哪节对应链接加亮（`:target-current`）。
- `.notes-content h3 { scroll-margin-top: 3.5rem; }`，点目录跳转后标题停在固定导航下方。

## 15. 排查：侧栏目录在 Chrome 不显示（页面缩放所致）

现象：本地与 Edge 正常，Chrome 强制刷新仍不显示侧栏目录。线上 HTML 与 style.css 均含 `#notes-toc` 与 IntersectionObserver，排除"没传上去"。

原因：媒体查询看的是 **CSS 像素视口**＝物理窗宽÷页面缩放。Chrome 该站缩放设为 110%，如 1440px 窗口÷1.1≈1309 CSS px，低于第 14 条的 1360px 阈值，触发 `display:none`；Edge 为 100% 故正常。强制刷新不重置缩放，所以刷新无效。

排查法：console 看 `innerWidth` 是否 <1360；或 `Cmd+0` 重置缩放；或检查 devtools 是否 dock 挤窄视口。重置 100% 后目录恢复。

遗留（待定）：读者放大页面时目录会悄悄消失。备选改法：断点降到 ~1200px 并收窄侧栏；或加手动开合按钮，使任何窗宽/缩放可用。尚未实施。

## 16. 页头右上角加朗之文 logo，回站点主页

- HTML：`<header>` 内首位加 `<a class="home-logo" href="../../index.html" title="回主页"><img src="../logo-wide-song.svg" alt="朗之文" width="84" height="32" /></a>`。
- CSS：`header { position: relative; }`；`.home-logo { position: absolute; top: 1rem; right: 1.25rem; }`；`.home-logo img { display: block; }`。
- 窄屏（≤600px）`.home-logo` 改 `position: static; display: inline-block; margin-bottom: .5rem;`，堆到标题上方，避免与 h1 重叠。
- 只加定位必要规则，其余页头样式不动。
