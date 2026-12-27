---
# 主题把 title 显示成页面大标题，正文里就不再写一级标题
title: "文章 Articles"
# 主题把 classes 加到 <body> 的 class 上。页头导航的"中文 / English"指向首页的两个小标题，
# 在这一页没有意义，_includes/head/custom.html 里按这个 class 把它藏掉
classes: hide-site-nav
---

- [读《通往奴役之路》的一点感受](./The-road-to-serfdom/index.html) · 中文 · 2026年10月  
  读完哈耶克《通往奴役之路》的感受：中文世界对这本书的几处常见误读，书里的 socialism 到底指什么，还有我和 Bruce Caldwell 的通信。  
  Notes on Hayek's _The Road to Serfdom_: common misreadings of the book in the Chinese-speaking world, what Hayek meant by socialism, and my emails with Bruce Caldwell (in Chinese).

- [PyTorch Crash Course (Part 1)](./pytorch-primer/index.html) · English · 2026年10月  
  市面上那些 PyTorch 书和文章绝大多数在回答**另一个问题**：怎么从零造一个模型、并把它训出来，而我这篇文章针对的是已经实际部署和使用了各种基于PyTorch的模型，但对PyTorch本身还不了解的人。  
  For people who deploy models but never learned the framework underneath because almost all of the PyTorch books and articles out there answer **a different question**: how to build a model from scratch and train it.

- [Inference Engines (Part 2)](./pytorch-primer/part-2.html) · English · 2026年10月  
  承接 Part 1，回答的是另一个问题：这个模型该跑在哪个推理引擎上、为什么、慢的时候去哪里查——vLLM、Xinference 和我自己的语音技术栈。全文只用一条判断标准：**有没有自回归解码 + 随序列增长的 KV cache**。开头有一节 Part 1 的十条要点回顾，不回头翻 Part 1 也接得上。  
  Picks up where Part 1 stops and answers "which engine should this model run on, why, and where do I look when it's slow": vLLM, Xinference and my own voice stack, judged throughout by **one criterion** — is there autoregressive decoding plus a KV cache that grows with the sequence? It opens with ten takeaways from Part 1, so you can start here without going back.

- [I Documented Claude's Every Decision. Then I Reviewed It with Claude.](./vibe-coding/index.html) · English · 2026年5月  
  我一次 vibe coding 经历的完整记录：五个会话，代码全部由 Claude 写。  
  A full record of one vibe coding project: five sessions, all code written by Claude.

- [Birth of the Monkey King](./monkey-king-story/index.html) · English · 2025年5月（2026年4月补充 Epilogue）  
  图画书《美猴王》的文字版，忠实于《西游记》原著情节。  
  The text of my picture book, faithfully following the narrative of _Journey to the West_.

- [选什么样的话题能快速识别GPT们是不是在胡说八道](./llm-hallucination-2024/index.html) · 中文 · 2024年1月  
  怎么用几道题快速鉴定大模型是不是在胡说八道。  
  How to tell quickly, with a few questions, whether an LLM is making things up (in Chinese).

- [Flying the Hump · 飞越驼峰](./flying-hump-2016/index.html) · 中英对照 · 2023年12月  
  飞虎队、驼峰航线的历史，英文原文和我的中文翻译对照。  
  The history of the Flying Tigers and the Hump, English original and my Chinese translation side by side.

- [My take on the ending of _Endurance: Shackleton's Incredible Voyage_ by Alfred Lansing](./shackleton/index.html) · English · 2022年11月  
  Lansing 的《Endurance》结尾一句"Some said that Sørlle turned away and wept"一直让我想不通。我对照沙克尔顿和沃斯利本人的记述，查这句话是从哪儿来的。  
  Lansing's _Endurance_ ends with "Some said that Sørlle turned away and wept." I checked it against what Shackleton and Worsley wrote themselves to find where the line came from.
  
- [My take on Tim Jeal’s account of the Burton–Speke Nile dispute](./Burton-Speke-Dispute/index.html) · English · 2026年10月  
  Tim Jeal 的《Explorers of the Nile》对伯顿与斯皮克之争的说法，和我读过的其他所有记载都对不上，包括 Candice Millard 的《River of the Gods》以及 Farwell、Brodie 的两本伯顿传记。我先从"伯顿到底有没有说过他要经耶路撒冷回家"这一个小问题查起。  
  Tim Jeal's _Explorers of the Nile_ contradicts every other account of the Burton–Speke dispute I have read, including Candice Millard's _River of the Gods_ and the biographies by Farwell and Brodie. I started from one narrow question — did Burton really say he would go home via Jerusalem?

- [A Sigh for Autumn Rain and Tambora Eruption](./Tambora-A-Sigh-for-Autumn-Rain/index.html) · English · 2026年11月  
  杜甫写过三首《秋雨叹》；Wood 的 _Tambora_ 里引了另一首同名的，作者是一个几乎无人知晓的云南诗人李于阳，正赶上 1816–1817 年的饥荒。我始终没找到 Wood 这段引文的中文原文，顺着查下去，查到复旦团队把 1815 年坦博拉爆发和嘉庆年间云南大饥荒联系起来的论文，也发现 Wood 把云南鸦片"突然爆发"定在 1820 年这个时间线站不住。  
  Du Fu wrote three poems titled 秋雨叹; Gillen D'Arcy Wood's _Tambora_ quotes another one under the same title, by a near-obscure Yunnan poet, Li Yuyang, writing through the 1816–1817 famine. I never found the Chinese original of Wood's quotation, but following that trail led me to the Fudan University paper linking the 1815 Tambora eruption to the Jiaqing famine in Yunnan — and to where I think Wood gets the timeline wrong on the "sudden explosion" of Yunnan opium in 1820.
  
- [What Were Lord Macartney's Original Words About the Chinese Under the Qianlong Emperor's Brutal Regime in the 18th Century?](./From-the-Macartney-Embassy-to-later-observers/index.html) · English · 2026年10月  

  满屏尽是清宫剧让我们可能都忘记满清的残忍和愚昧！马戛尔尼使团的成员在250多年前就看得一清二楚。当我整理、记录下他们文字的时候，心里充满了敬佩和羞愧的双重复杂情感。

  In my early 20s, I accepted the standard picture of the High Qing as a golden age. It took me a long time to realize how ridiculous that was. I read John Barrow’s Travels in China and Macartney’s journal with deep admiration for the writers’ perceptiveness—and utter shame for our own history.
  
- [阿克顿勋爵真的说过自由面临的四大挑战吗？](./Acton/index.html)  · 中文 · 2026年11月  

  这个话题其实是我在2021年在 history.stackexchange 和别人的讨论，今天突然有感而发把它重新记录下来。    

  This is based on an old question I posted on History Stack Exchange back in 2021. AI has basically killed Stack Exchange since then, and I feel a bit sad thinking about all the effort I put into the platform.

- [读《自私的基因》的多重感受](./selfish-gene/index.html) · 中文 · 2026年12月
  
  《自私的基因》这本书我在过去很多年里读过很多次。每次都是读完前面几章就读不下去了，中英文版本都是，我也想不出原因是什么，就是没读懂作者絮絮叨叨到底要说个什么故事。这次我买了50周年版，强迫自己完整读完；再对照中文版想复读一遍，结果有两个发现：1. 中文版的翻译简直错得离谱 2. 英文版我真的体会到道金说这本书是 young man's book.

  I have picked up _The Selfish Gene_ many times over the years and always stalled after the first few chapters—in both Chinese and English—without quite knowing why; I never felt I grasped what Dawkins was driving at. This time I bought the 50th-anniversary edition and made myself read it through, then went back to the Chinese translation for a second pass. Two takeaways: the Chinese rendering is shockingly bad. I finally see why the book is called "a young man's book".
  
- [重读”我的信仰“](./what-I-believe/index.html) · 中文 · 2026年12月

   胡适于1931年1、2月在美国《论坛》(Forum) 发表了英文 “What I Believe”，中译“我的信仰”。⽂章很多内容都与他后来的自传《四⼗⾃述》⼀脉相承，⽆异于《四⼗⾃述》的“前传”。“我的信仰” 至今只有30年代的两个中文译本，一个是向真（其人经历不可考，可能是笔名）翻译的版本，一个是流传更广的明耀五（1930 年代上海出版界一位活跃的职业译者）的版本。这两个版本有个明显的差别可以一眼辨认：向真的版本没有认出 **天生我材必有用** ，翻译成 “有人用武力，任出吾身物。” 还加了备注（Some use might yet be made of this material born in me。这一句一时也查不出原文。） 但是除了之外，两个版本都犯了很多相同的、现在看来有些不可思议的错。

  但更不可思议的是，就我目前查到的版本和资料而言，已经过去快100年了，**居然还没人对他们的翻译版本做认真的校对，并提出修改意见！**

  In January and February 1931 Hu Shi published _What I Believe_ in the American magazine _Forum_; the piece reads like a prequel to his later _Autobiography at Forty_. Nearly a century on, there are still only two Chinese translations from the 1930s—by Xiang Zhen and the better-known Ming Yaowu—and you can spot Xiang Zhen’s edition at a glance: he never recognized **天生我材必有用**, rendering it as “有人用武力，任出吾身物,” with a footnote admitting he could not identify the Chinese source. Beyond that, the two versions share many of the same astonishing mistakes. What surprises me more is that, as far as I can tell, nobody has ever seriously proofread either translation and published corrections.
  
- [重读”我的信仰“之二](./what-I-believe-revisited/index.html) · 中文 · 2026年12月  
  
  1939年胡适对自己在1931文章做了一篇简单的更新，1941年上海长风书店编印的“青年丛书”中辑有《我的信仰》一书，该书收录了胡适的这篇文章。这个翻译版本和之前翻译版本存在同样问题，有明显的错误，[而且似乎也没有人对它校对过](./what-I-believe-revisited/index.html))。


<!-- 全站访问量，数据来自 GoatCounter（需在 GoatCounter 设置里打开 "Allow adding visitor counts on your website"）。
     只放在"读书笔记"和"文章"两个目录页。数字最多有 4 小时延迟；默认不显示，在列表最下方 #site-visits-wrap 区域双击才显示 -->
<div id="site-visits-wrap" title="">
  <p id="site-visits" hidden><span>访问量 Visitors</span><strong>…</strong></p>
</div>
<script>
  (function () {
    var wrap = document.getElementById('site-visits-wrap');
    var el = document.getElementById('site-visits');
    if (!wrap || !el) return;
    var countEl = el.querySelector('strong');

    function loadCount() {
      return fetch('https://qiulang.goatcounter.com/counter/TOTAL.json')
        .then(function (r) { if (!r.ok) throw new Error(r.status); return r.json(); })
        .then(function (d) {
          countEl.textContent = d.count;
        })
        .catch(function () {
          countEl.textContent = '—';
        });
    }
    
    loadCount();
    
    wrap.addEventListener('dblclick', function () {
      el.hidden = false;
      if (countEl.textContent === '…') loadCount();
    });
  })();
</script>
